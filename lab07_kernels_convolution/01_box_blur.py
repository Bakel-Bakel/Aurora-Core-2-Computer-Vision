"""
Lab 7 / 01: Box blur kernels

WHAT THIS TEACHES (textbook §7):
    Convolution computes weighted sums in a local neighborhood. A normalized box kernel
    averages nearby pixels and smooths noise/detail.

WHAT YOU SEE:
    Horizontal comparison of original, 3x3 blur, and 15x15 blur.

OPENCV NOTES:
    cv2.filter2D applies arbitrary kernels and preserves image size.
"""

import cv2
from pathlib import Path
import numpy as np

img_path = Path(__file__).resolve().parent / '..' / 'data' / 'cars2.jpg'
img = cv2.imread(str(img_path))
if img is None:
    raise FileNotFoundError('Could not load ../data/cars2.jpg. Run from inside lab07_kernels_convolution/.')

k3 = np.ones((3, 3), dtype=np.float32) / 9.0
k15 = np.ones((15, 15), dtype=np.float32) / (15.0 * 15.0)

b3 = cv2.filter2D(img, -1, k3)
b15 = cv2.filter2D(img, -1, k15)

print('3x3 box kernel:')
print(k3)
print(f'Sum of 3x3 kernel weights: {k3.sum():.3f}')

panel = np.hstack([img, b3, b15])
cv2.imshow('Lab07-01 original | 3x3 blur | 15x15 blur', panel)
# textbook §7 normalized kernel condition: sum(weights) = 1.0
print("Press 'q' to quit.")

while True:
    if cv2.waitKey(20) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()
