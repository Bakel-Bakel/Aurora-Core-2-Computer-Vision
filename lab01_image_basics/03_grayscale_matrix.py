"""
Lab 1 / 03: Grayscale matrix patch

WHAT THIS TEACHES (textbook §2):
    Grayscale images are 2D intensity matrices. This script prints a center 10x10 patch
    as integers, mirroring the matrix presentation in the companion text.

WHAT YOU SEE:
    A grayscale image display with a lime rectangle marking the exact patch printed in the terminal.

OPENCV NOTES:
    cv2.cvtColor with COLOR_BGR2GRAY produces a single-channel uint8 image.
"""

import cv2
from pathlib import Path

LIME = (0, 245, 196)

img_path = Path(__file__).resolve().parent / '..' / 'data' / 'cars3.jpg'
img = cv2.imread(str(img_path))
if img is None:
    raise FileNotFoundError('Could not load ../data/cars3.jpg. Run from inside lab01_image_basics/.')

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
h, w = gray.shape

patch_size = 10
u0 = (w - patch_size) // 2
v0 = (h - patch_size) // 2
patch = gray[v0:v0 + patch_size, u0:u0 + patch_size]

print('Center 10x10 grayscale patch (integers):')
for row in patch:
    print(' '.join(f'{int(val):3d}' for val in row))
print(f'Patch top-left (u, v)=({u0}, {v0})')

display = img.copy()
# textbook §2 matrix indexing: I[v, u]
cv2.rectangle(display, (u0, v0), (u0 + patch_size - 1, v0 + patch_size - 1), LIME, 2)

gray_bgr = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
cv2.imshow('Lab01-03 Grayscale with Patch', cv2.addWeighted(gray_bgr, 0.9, display, 0.4, 0))
print("Press 'q' to quit.")

while True:
    if cv2.waitKey(20) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()
