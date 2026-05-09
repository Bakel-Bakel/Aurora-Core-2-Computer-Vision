"""
Lab 8 / 02: Gradient magnitude

WHAT THIS TEACHES (textbook §8):
    Combined edge strength is computed from orthogonal gradients using
    G = sqrt(Gx^2 + Gy^2).

WHAT YOU SEE:
    Original image alongside normalized gradient magnitude map.

OPENCV NOTES:
    Normalize floating-point magnitude to 0..255 for display.
"""

import cv2
from pathlib import Path
import numpy as np

img_path = Path(__file__).resolve().parent / '..' / 'data' / 'highway3.jpg'
img = cv2.imread(str(img_path))
if img is None:
    raise FileNotFoundError('Could not load ../data/highway3.jpg. Run from inside lab08_edges_sobel/.')

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
gx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
gy = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)

# textbook §8 magnitude equation: G = sqrt(Gx^2 + Gy^2)
g = cv2.magnitude(gx, gy)
g_norm = np.zeros_like(gray)
cv2.normalize(g, g_norm, 0, 255, cv2.NORM_MINMAX)
g_norm = g_norm.astype(np.uint8)

print('Gradient magnitude computed from Sobel x/y and normalized to display range.')

cv2.imshow('Lab08-02 Original', img)
cv2.imshow('Lab08-02 Gradient Magnitude', g_norm)

print("Press 'q' to quit.")
while True:
    if cv2.waitKey(20) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()
