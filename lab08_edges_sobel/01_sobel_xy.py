"""
Lab 8 / 01: Sobel in x and y

WHAT THIS TEACHES (textbook §8):
    Image gradients measure local intensity change. Sobel x emphasizes vertical edges,
    while Sobel y emphasizes horizontal edges.

WHAT YOU SEE:
    Grayscale source with |Gx| and |Gy| views.

OPENCV NOTES:
    Use CV_64F to preserve signed gradient values before magnitude conversion.
"""

import cv2
from pathlib import Path

img_path = Path(__file__).resolve().parent / '..' / 'data' / 'highway2.jpg'
img = cv2.imread(str(img_path))
if img is None:
    raise FileNotFoundError('Could not load ../data/highway2.jpg. Run from inside lab08_edges_sobel/.')

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# textbook §8 gradient components: Gx and Gy
gx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
gy = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)

abs_gx = cv2.convertScaleAbs(gx)
abs_gy = cv2.convertScaleAbs(gy)

print('Computed Sobel gradients with CV_64F then converted |Gx| and |Gy| for display.')
print('Vertical structures should appear stronger in |Gx|; horizontal in |Gy|.')

cv2.imshow('Lab08-01 Gray', gray)
cv2.imshow('Lab08-01 |Gx|', abs_gx)
cv2.imshow('Lab08-01 |Gy|', abs_gy)

print("Press 'q' to quit.")
while True:
    if cv2.waitKey(20) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()
