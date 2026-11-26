# Unit quizzes

One CSV for each of the 136 units in Grades 1–12, using the unit names and numbers in `data/grade-units.json`.

Each quiz contains:

- Questions 1–10: worksheet-level questions selected across the unit's regular worksheets.
- Questions 11–15: newly authored challenges, marked `Challenge: ` in the prompt. They extend the unit's skills through additional steps, reverse reasoning, constraints, comparisons, or combined concepts.
- An answer key and worked solution for every question. Hints are disabled for quiz use.

There are 2,040 questions in total, including exactly 680 challenges. Difficulty is an editorial assessment relative to typical practice in the corresponding unit; it is not based on student performance data.

Files follow `Grade <G>/G<G>Unit<U>.csv`, for example `Grade 7/G7Unit6.csv`. They use the seven core question columns plus `image`. Worksheet image links are retained when present.

There are 52 lossless WebP diagrams across 32 unit quizzes, covering Grades 1–12. Hosted images are organized by grade and unit under `https://media.ktoinfinity.com/images/unit-quiz-images/`:

```text
Grade <G>/Unit <U>/UQ-G<G>U<U>Q<question>.webp
```

Their CSV `image` values are absolute HTTPS links under `https://media.ktoinfinity.com/images/unit-quiz-images/`, with spaces URL-encoded. For example: `https://media.ktoinfinity.com/images/unit-quiz-images/Grade%201/Unit%203/UQ-G1U3Q14.webp`. If regenerating images, upload the contents of `unit-quiz/images/` to this media root, preserving the grade and unit subfolders. The generator maintains the hosted URLs in both CSVs and `catalog.json`; local WebP copies are not kept or required for validation. The drawing scripts can recreate them when needed. Retained worksheet image paths continue to use the external-image-root convention used by worksheets. The diagrams show given information without worked answers, and each question also states the data in text.

Images retain their original 1280 × 980 resolution and identical pixels using lossless WebP compression.

The collection includes shape counting, area and perimeter, solids, coordinate geometry, transformations, similarity, circles, trigonometry, conics, and vectors.

| Grade | Unit | Topic | Questions with quiz images |
| --- | --- | --- | --- |
| 1 | 3 | Measurement, data, and geometry | 14, 15 |
| 2 | 7 | Data | 11 |
| 2 | 8 | Geometry | 11, 12 |
| 3 | 9 | Quadrilaterals | 14 |
| 3 | 10 | Area | 11, 14 |
| 3 | 11 | Perimeter | 11, 13 |
| 4 | 11 | Plane figures | 11, 12 |
| 4 | 12 | Measuring angles | 11, 12 |
| 4 | 13 | Area and perimeter | 12, 14 |
| 5 | 11 | Volume | 12 |
| 5 | 12 | Coordinate plane | 11, 14 |
| 5 | 16 | Properties of shapes | 11, 14 |
| 6 | 8 | Plane figures | 11, 15 |
| 6 | 9 | Coordinate plane | 11, 15 |
| 6 | 10 | 3D figures | 11 |
| 7 | 8 | Scale copies | 12 |
| 7 | 9 | Geometry | 12, 15 |
| 8 | 5 | Geometry | 12, 14 |
| 8 | 6 | Geometric transformations | 13 |
| 9 | 15 | Performing transformations | 13 |
| 9 | 16 | Transformation properties and proofs | 11 |
| 9 | 17 | Congruence | 13 |
| 9 | 18 | Analytic geometry | 13 |
| 10 | 8 | Similarity | 12, 13 |
| 10 | 9 | Right triangles & trigonometry | 12, 13 |
| 10 | 10 | Solid geometry | 11 |
| 10 | 11 | Circles | 11, 12 |
| 10 | 12 | Conic sections | 12, 14 |
| 11 | 8 | Trigonometry | 11, 12 |
| 12 | 2 | Trigonometry | 14 |
| 12 | 5 | Conic sections | 11, 13 |
| 12 | 6 | Vectors | 11, 13 |

`catalog.json` records each quiz's unit title, counts, timer total, difficulty labels, and the original CSV path and question ID of each worksheet question. Quiz-only adaptations are maintained in `scripts/unit_quiz_overrides.py` and recorded in the catalog. Questions that required typed phrases use selectable choices; existing one-word, numerical, symbolic, and multiple-choice answers are retained. Challenge content is maintained in `scripts/unit_quiz_challenges.py`. Existing worksheets and unit tests are unchanged.

From the repository root:

```sh
python3 scripts/generate_unit_quizzes.py
python3 scripts/generate_unit_quizzes.py --check
node scripts/validate.mjs
```

To recreate the optional local `unit-quiz/images/` folder, run `python3 scripts/generate_unit_quiz_images.py` with Pillow and NumPy installed and the Arial font used by the existing repository drawing helpers. Additional geometry drawings are maintained in `scripts/unit_quiz_geometry_visuals.py`. The image mapping is maintained in `scripts/unit_quiz_images.py`. The normal quiz generator and its `--check` mode use only Python's standard library.

The generator uses a deterministic selection across regular worksheets, excluding references to previous questions and visual questions without image links. `--check` verifies coverage, schema, content, sources, ordering, catalog totals and hosted image references without requiring local images. The shared validator checks CSV syntax, quiz image URLs and local image paths, and enforces 15 questions with exactly 5 final challenge questions. These structural checks do not substitute for reviewing the mathematics when editing content.
