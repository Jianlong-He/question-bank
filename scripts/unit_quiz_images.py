"""Local quiz image paths and their public media URLs."""

from urllib.parse import quote

IMAGE_BASE_URL = 'https://media.ktoinfinity.com/images/unit-quiz-images/'


def image_url(local_path):
    """Map images/<grade>/<unit>/<file> to the uploaded image root."""
    if not local_path.startswith('images/'):
        raise ValueError(f'Expected a quiz-local image path: {local_path}')
    return IMAGE_BASE_URL + quote(local_path[len('images/'):], safe='/')

IMAGE_QUESTIONS = [(1, 3, 14), (2, 7, 11), (3, 10, 11), (4, 12, 11),
                   (5, 12, 11), (6, 8, 11), (7, 9, 12), (8, 5, 14),
                   (9, 18, 13), (10, 9, 12), (11, 8, 11), (12, 6, 13)]
GEOMETRY_QUESTIONS = [
    (1, 3, 15), (2, 8, 11), (2, 8, 12), (3, 9, 14), (3, 10, 14),
    (3, 11, 11), (3, 11, 13), (4, 11, 11), (4, 11, 12), (4, 12, 12),
    (4, 13, 12), (4, 13, 14), (5, 11, 12), (5, 12, 14), (5, 16, 11),
    (5, 16, 14), (6, 8, 15), (6, 9, 11), (6, 9, 15), (6, 10, 11),
    (7, 8, 12), (7, 9, 15), (8, 5, 12), (8, 6, 13), (9, 15, 13),
    (9, 16, 11), (9, 17, 13), (10, 8, 12), (10, 8, 13), (10, 9, 13),
    (10, 10, 11), (10, 11, 11), (10, 11, 12), (10, 12, 12), (10, 12, 14),
    (11, 8, 12), (12, 2, 14), (12, 5, 11), (12, 5, 13), (12, 6, 11),
]
IMAGES = {(g, u, q): f'images/Grade {g}/Unit {u}/UQ-G{g}U{u}Q{q}.webp'
          for g, u, q in IMAGE_QUESTIONS + GEOMETRY_QUESTIONS}
