#!/usr/bin/env python3
"""Build one 10-standard/5-challenge quiz for every Grade 1–12 unit.

Standard questions are spread across regular worksheets in curriculum order.
Their wording, answers, worked solutions and image references are preserved,
except for explicit quiz-only adaptations in STANDARD_OVERRIDES.
Challenge content is explicitly authored in unit_quiz_challenges.py.
"""

import argparse
import csv
import io
import json
import math
import re
from pathlib import Path

from unit_quiz_challenges import CHALLENGES
from unit_quiz_images import IMAGES, image_url
from unit_quiz_overrides import STANDARD_OVERRIDES

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'unit-quiz'
HEADERS = ['Question ID', 'Question Choices', 'Question Answers', 'Question Time',
           'Hints Allowed', 'Hints', 'Solution', 'image']
# Reject references to another question, even when an image is attached.
DEPENDENT = re.compile(r'previous question|same table.*previous|your answer (?:to|from)|'
                       r'question\s*\d+|\bQ\d+\b', re.I)
# These prompts need a linked visual. Literal data in the prompt remain usable.
VISUAL = re.compile(r'\babove\b(?! the mean)|\bbelow\b(?! the mean)|\bpictured\b|\bshown\b|\bdiagram\b|'
                    r'\bthis (?:shape|angle|image|graph|plot|rectangle|triangle)\b|'
                    r'\bthe (?:picture|bar graph|line plot|dot plot|scatter plot)\b|'
                    r'look at|in the (?:image|figure)', re.I)


def natural_key(path):
    return [int(s) if s.isdigit() else s for s in re.split(r'(\d+)', path.stem)]


def regular_sources(grade, unit):
    folder = ROOT / f'worksheets/Grade {grade}/G{grade}Unit {unit}'
    pattern = re.compile(rf'G{grade}U{unit}W\d+(?:-\d+)?\.csv')
    return sorted((p for p in folder.glob('*.csv') if pattern.fullmatch(p.name)),
                  key=natural_key)


def candidates(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        rows = list(csv.DictReader(stream))
    result = []
    for row in rows:
        prompt = row.get('Question Choices', '').strip()
        answer = (row.get('Question Answers') or row.get('Question Answer') or '').strip()
        solution = row.get('Solution', '').strip()
        if not prompt or not answer or not solution or DEPENDENT.search(prompt):
            continue
        if VISUAL.search(prompt) and not row.get('image', '').strip():
            continue
        result.append((path, row))
    return result


def select_standard(grade, unit):
    pools = [candidates(p) for p in regular_sources(grade, unit)]
    pools = [p for p in pools if p]
    if len(pools) > 10:
        # Include the beginning and end of the unit, not just its first lessons.
        pools = [pools[round(i * (len(pools) - 1) / 9)] for i in range(10)]
    # Draw routine items from the opening and middle of each worksheet, so
    # parallel practice sheets do not overrepresent their opening topic.
    slots = math.ceil(10 / len(pools)) if pools else 0
    spread = []
    for pool in pools:
        anchors = list(dict.fromkeys(round(i * .6 * (len(pool) - 1) / max(slots - 1, 1))
                                     for i in range(slots)))
        order = anchors + [i for i in range(len(pool)) if i not in anchors]
        spread.append([pool[i] for i in order])
    pools = spread
    selected, used = [], set()
    depth = 0
    while len(selected) < 10:
        progressed = False
        for pool in pools:
            if depth >= len(pool):
                continue
            path, row = pool[depth]
            # The same question with an extra distractor is still a duplicate.
            stem = re.sub(r'~~.*?~~', '', row['Question Choices'], flags=re.S).strip()
            fingerprint = (stem, row.get('image', '').strip())
            if fingerprint not in used:
                selected.append((path, row))
                used.add(fingerprint)
                progressed = True
                if len(selected) == 10:
                    break
        depth += 1
        if not progressed and depth > max(map(len, pools), default=0):
            raise ValueError(f'G{grade}U{unit}: fewer than 10 standalone questions')
    return selected


def build():
    grades = json.loads((ROOT / 'data/grade-units.json').read_text())['grades']
    expected = {(g['grade'], u['unit_number']) for g in grades for u in g['units']}
    if set(CHALLENGES) != expected:
        raise ValueError(f'Challenge coverage mismatch: {set(CHALLENGES) ^ expected}')
    files, catalog = {}, []
    for grade_data in grades:
        grade = grade_data['grade']
        for unit_data in grade_data['units']:
            unit = unit_data['unit_number']
            rows, provenance = [], []
            for qid, (path, source) in enumerate(select_standard(grade, unit), 1):
                seconds = source.get('Question Time') or source.get('Question Time (seconds)') or '120'
                # Source timers are preserved; quiz hints are disabled.
                seconds = str(int(float(seconds)))
                row = dict(zip(HEADERS, [str(qid), source['Question Choices'].strip(),
                    (source.get('Question Answers') or source['Question Answer']).strip(),
                    seconds, 'N', '', source['Solution'].strip(), source.get('image', '').strip()]))
                source_key = (path.relative_to(ROOT).as_posix(), source['Question ID'])
                override = STANDARD_OVERRIDES.get(source_key)
                if override:
                    row.update(override)
                rows.append(row)
                provenance.append({'questionId': qid, 'difficulty': 'standard',
                    'sourceCsv': path.relative_to(ROOT).as_posix(),
                    'sourceQuestionId': source['Question ID']})
                if override:
                    provenance[-1]['adaptationSource'] = 'scripts/unit_quiz_overrides.py'
            for qid, (prompt, answer, solution) in enumerate(CHALLENGES[grade, unit], 11):
                local_image = IMAGES.get((grade, unit, qid), '')
                image = image_url(local_image) if local_image else ''
                rows.append(dict(zip(HEADERS, [str(qid), 'Challenge: ' + prompt, answer,
                    '180' if grade <= 5 else '240', 'N', '', solution, image])))
                provenance.append({'questionId': qid, 'difficulty': 'challenge',
                                   'authoredSource': 'scripts/unit_quiz_challenges.py'})
                if image:
                    provenance[-1]['image'] = image
            assert len(rows) == 15
            assert len({(r['Question Choices'], r['image']) for r in rows}) == 15
            relative = f'unit-quiz/Grade {grade}/G{grade}Unit{unit}.csv'
            files[relative] = rows
            catalog.append({'grade': grade, 'unit': unit, 'unitName': unit_data['unit_name'],
                'file': relative, 'questionCount': 15, 'standardCount': 10, 'challengeCount': 5,
                'totalTimeSeconds': sum(int(r['Question Time']) for r in rows),
                'questions': provenance})
    return files, catalog


def csv_text(rows):
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=HEADERS, lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Validate committed quizzes against their sources')
    parser.add_argument('--export-json', type=Path, help='Export authoring matrices without writing CSVs')
    args = parser.parse_args()
    files, catalog = build()
    catalog_text = json.dumps(catalog, ensure_ascii=False, indent=2) + '\n'
    if args.export_json:
        payload = {'headers': HEADERS, 'files': {p: [[r[h] for h in HEADERS] for r in rows]
                   for p, rows in files.items()}, 'catalog': catalog}
        args.export_json.write_text(json.dumps(payload, ensure_ascii=False), encoding='utf-8')
        print(f'Prepared {len(files)} quiz matrices.')
        return
    if args.check:
        problems = []
        actual = {p.relative_to(ROOT).as_posix() for p in OUTPUT.rglob('*.csv')}
        if actual != set(files):
            problems.append(f'CSV coverage mismatch: {actual ^ set(files)}')
        for relative, expected in files.items():
            path = ROOT / relative
            if not path.exists():
                continue
            with path.open(encoding='utf-8-sig', newline='') as stream:
                reader = csv.DictReader(stream)
                actual_rows = list(reader)
                if reader.fieldnames != HEADERS or actual_rows != expected:
                    problems.append(f'{relative}: differs from reviewed content/sources')
        catalog_path = OUTPUT / 'catalog.json'
        if not catalog_path.exists() or catalog_path.read_text(encoding='utf-8') != catalog_text:
            problems.append('unit-quiz/catalog.json: missing or stale')
        if problems:
            raise SystemExit('\n'.join(problems))
    else:
        for relative, rows in files.items():
            path = ROOT / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(csv_text(rows), encoding='utf-8', newline='')
        (OUTPUT / 'catalog.json').write_text(catalog_text, encoding='utf-8')
    print(f'{"Checked" if args.check else "Wrote"} {len(files)} quizzes, '
          f'{len(files) * 15} questions, {len(files) * 5} challenges.')


if __name__ == '__main__':
    main()
