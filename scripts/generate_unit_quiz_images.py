#!/usr/bin/env python3
"""Draw the quiz illustrations using Pillow and NumPy.

Uses the existing repository drawing helpers and Arial font. Run this before
generate_unit_quizzes.py when changing diagrams. No answers are drawn.
"""
import math
from pathlib import Path

from unit_quiz_images import IMAGES, GEOMETRY_QUESTIONS
from unit_quiz_geometry_visuals import draw_geometry
from unit_test_visuals_common import (canvas, label, line, polygon, dot, arrow,
                                     arc, angle, right, dimension, Plot,
                                     BLUE, INK, ORANGE, PALE, GRAY)

ROOT = Path(__file__).resolve().parents[1] / 'unit-quiz'


def polar(center, radius, degrees):
    t = math.radians(degrees)
    return center[0] + radius * math.cos(t), center[1] - radius * math.sin(t)


def coordinate_picture(grade):
    if grade == 5:
        p = Plot('Rectangle on a coordinate grid', (0, 10, 0, 9),
                 equal_aspect=True, note='Find the area in square units.')
        points = [(2, 3), (8, 3), (8, 7), (2, 7)]
        labels = [(2, 3, '(2, 3)', (-65, 30)), (8, 3, '(8, 3)', (60, 30)),
                  (8, 7, '(8, 7)', (60, -30))]
    else:
        p = Plot('Triangle on a coordinate grid', (-4, 8, -1, 9),
                 equal_aspect=True, note='Find the area in square units.')
        points = [(-2, 1), (6, 1), (2, 7)]
        labels = [(-2, 1, '(-2, 1)', (-55, 35)), (6, 1, '(6, 1)', (55, 35)),
                  (2, 7, '(2, 7)', (65, -30))]
    # Draw directly on the plot's base layer; no opaque fill hides the grid.
    vertices = [p.xy(*point) for point in points]
    line(p.draw, vertices + [vertices[0]], width=5)
    for x, y, text, offset in labels:
        px, py = p.xy(x, y)
        dot(p.draw, (px, py))
        label(p.draw, (px + offset[0], py + offset[1]), text, size=26)
    return p.image


def draw(grade):
    if grade in (5, 9):
        return coordinate_picture(grade)
    titles = {1: 'Count the sides', 2: 'Books read', 3: 'A rectangle with a corner removed',
              4: 'Three angles on a straight line', 6: 'Find the missing parallel side',
              7: 'A circular ring', 8: 'A rectangle and its diagonal',
              10: 'A ladder against a wall', 11: 'Find the third side',
              12: 'Two forces acting at the same point'}
    notes = {1: 'The three shapes are separate.', 2: 'Each star represents 2 books.',
             3: 'The dashed corner is removed. Find the remaining area.',
             4: 'The three adjacent angles form a straight angle.',
             6: 'Diagram not to scale. Area = 84 square centimetres.',
             7: 'Find the area of the shaded ring.',
             8: 'Diagram not to scale. Find the area in square centimetres.',
             10: 'The wall is perpendicular to level ground.',
             11: 'Diagram not to scale. Find the third side exactly.',
             12: 'Directions are measured counterclockwise from the positive x-axis.'}
    im, d = canvas(titles[grade], notes[grade])
    if grade == 1:
        polygon(d, [(120, 650), (270, 350), (420, 650)])
        polygon(d, [(490, 650), (640, 350), (790, 650)])
        polygon(d, [(890, 350), (1160, 350), (1160, 620), (890, 620)])
    elif grade == 2:
        for title, count, y in [('Monday', 4, 330), ('Tuesday', 6, 580)]:
            label(d, (185, y), title, size=34)
            for i in range(count):
                center = (390 + i * 140, y)
                points = [polar(center, 50 if j % 2 == 0 else 22, 90 + j * 36)
                          for j in range(10)]
                polygon(d, points, fill='#f8d883', color=INK)
        # Key uses the same icon as the graph.
        polygon(d, [polar((540, 790), 30 if j % 2 == 0 else 13, 90 + j * 36)
                    for j in range(10)], fill='#f8d883', color=INK)
        label(d, (690, 790), '= 2 books', size=30)
    elif grade == 3:
        # Scale: 70 pixels per centimetre; upper-right 3 by 4 corner removed.
        polygon(d, [(340, 740), (900, 740), (900, 530), (690, 530),
                    (690, 250), (340, 250)])
        line(d, [(690, 250), (900, 250), (900, 530)], GRAY, dashed=True)
        dimension(d, (340, 800), (900, 800), '8 cm')
        dimension(d, (280, 250), (280, 740), '7 cm', (-65, 0))
        dimension(d, (690, 195), (900, 195), '3 cm', (0, -30))
        dimension(d, (960, 250), (960, 530), '4 cm', (65, 0))
        label(d, (795, 390), 'removed', GRAY, 24)
    elif grade == 4:
        center = (640, 700)
        line(d, [(160, 700), (1120, 700)], INK)
        for theta in [48, 115]:
            line(d, [center, polar(center, 420, theta)])
        for a, b, text in [(0, 48, '48°'), (48, 115, '67°'), (115, 180, '?')]:
            arc(d, center, 110, a, b)
            label(d, polar(center, 190, (a + b) / 2), text, ORANGE, 36)
        dot(d, center, INK, r=5)
    elif grade == 6:
        polygon(d, [(270, 710), (1010, 710), (850, 320), (430, 320)])
        line(d, [(430, 320), (430, 710)], GRAY, dashed=True)
        right(d, (430, 320), (430, 710), (1010, 710))
        label(d, (490, 510), '7 cm')
        label(d, (640, 270), '10 cm', size=34)
        label(d, (640, 765), '? cm', size=34)
        label(d, (690, 550), 'Area = 84 cm²', size=32)
    elif grade == 7:
        center = (640, 500)
        d.ellipse((340, 200, 940, 800), fill=PALE, outline=BLUE, width=5)
        d.ellipse((460, 320, 820, 680), fill='white', outline=BLUE, width=5)
        # Both labelled lengths pass through the centre: they are diameters.
        dimension(d, polar(center, 300, 90), polar(center, 300, 270),
                  '20 cm', (375, 0))
        dimension(d, polar(center, 180, 180), polar(center, 180, 0),
                  '12 cm', (0, -35))
        dot(d, center, INK, r=5)
        label(d, (640, 855), 'Both labelled lengths are diameters.', size=25)
    elif grade == 8:
        a, b, c, e = (290, 710), (990, 710), (990, 310), (290, 310)
        polygon(d, [a, b, c, e])
        line(d, [a, c], ORANGE)
        right(d, a, b, c)
        label(d, (220, 510), '8 cm', size=34)
        label(d, (665, 450), '17 cm', ORANGE, 34)
        label(d, (640, 770), '? cm', size=34)
    elif grade == 10:
        a, b, c = (420, 760), (720, 760), (720, 760 - 300 * math.sqrt(3))
        line(d, [(230, 760), (1000, 760)], INK, 6)
        line(d, [(720, 160), (720, 760)], INK, 6)
        line(d, [a, c], BLUE, 12)
        right(d, a, b, c)
        angle(d, b, a, c, '60°', r=100, offset=155)
        label(d, (485, 480), '10 m', BLUE, 34)
        dimension(d, (820, c[1]), (820, 760), 'h = ?', (85, 0))
        label(d, (1050, 760), 'ground', size=24)
        label(d, (720, 120), 'wall', size=24)
    elif grade == 11:
        a, b = (320, 730), (950, 730)
        c = polar(a, 490, 60)
        polygon(d, [a, b, c])
        angle(d, b, a, c, '60°', r=85, offset=140)
        label(d, (385, 490), '7', size=38)
        label(d, (635, 785), '9', size=38)
        label(d, (810, 495), '?', ORANGE, 38)
    elif grade == 12:
        center = (640, 650)
        arrow(d, (150, 650), (1130, 650), INK, 3)
        arrow(d, (640, 800), (640, 170), INK, 3)
        label(d, (1160, 650), 'x', size=30)
        label(d, (640, 130), 'y', size=30)
        for theta in [30, 150]:
            end = polar(center, 440, theta)
            arrow(d, center, end, BLUE, 7)
            label(d, (end[0], end[1] - 40), '10 N', BLUE, 34)
        arc(d, center, 105, 0, 30, ORANGE)
        label(d, polar(center, 170, 15), '30°', ORANGE, 28)
        arc(d, center, 235, 0, 150, GRAY)
        label(d, polar(center, 275, 112), '150°', GRAY, 28)
        dot(d, center, INK, r=6)
    return im


def main():
    for (grade, unit, question), relative in IMAGES.items():
        path = ROOT / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        key = (grade, unit, question)
        picture = draw_geometry(key) if key in GEOMETRY_QUESTIONS else draw(grade)
        # Lossless WebP preserves every pixel while reducing download size.
        picture.save(path, format='WEBP', lossless=True, method=6)
    print(f'Wrote {len(IMAGES)} quiz images in {ROOT / "images"}.')


if __name__ == '__main__':
    main()
