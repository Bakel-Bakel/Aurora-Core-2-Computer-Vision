"""
Lab 6 / 01: Hard-coded orange mask

WHAT THIS TEACHES (textbook §6.3):
    HSV thresholding can isolate a target color family, but broad ranges are often needed
    in real lighting and therefore include false positives.

WHAT YOU SEE:
    Original image, binary mask, and color-masked result.

OPENCV NOTES:
    cv2.inRange applies inclusive lower/upper bounds channel-wise.
"""

import cv2
from pathlib import Path
import numpy as np

img_path = Path(__file__).resolve().parent / '..' / 'data' / 'cars1.jpg'
img = cv2.imread(str(img_path))
if img is None:
    raise FileNotFoundError('Could not load ../data/cars1.jpg. Run from inside lab06_color_segmentation/.')

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
lower = np.array([0, 60, 60], dtype=np.uint8)
upper = np.array([25, 255, 255], dtype=np.uint8)
mask = cv2.inRange(hsv, lower, upper)
masked = cv2.bitwise_and(img, img, mask=mask)

count = int(np.count_nonzero(mask))
ratio = 100.0 * count / mask.size

# textbook §6.3 threshold set defines a color region in HSV space
print(f'HSV lower={lower.tolist()} upper={upper.tolist()}')
print(f'Matched pixels: {count}/{mask.size} ({ratio:.2f}%)')
print('Wide range catches cones but also red vehicle/brake-light regions (intentional lesson).')

cv2.imshow('Lab06-01 Original', img)
cv2.imshow('Lab06-01 Mask', mask)
cv2.imshow('Lab06-01 Masked Output', masked)
print("Press 'q' to quit.")

while True:
    if cv2.waitKey(20) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()
