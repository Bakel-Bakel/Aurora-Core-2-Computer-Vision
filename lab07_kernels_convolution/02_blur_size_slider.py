"""
Lab 7 / 02: Blur size slider

WHAT THIS TEACHES (textbook §7):
    Increasing kernel size increases the averaging neighborhood, producing stronger smoothing.
    The identity case occurs at k=1.

WHAT YOU SEE:
    Live blur updates as k changes from 1 to 51.

OPENCV NOTES:
    cv2.blur is an optimized box-filter shortcut.
"""

import cv2
from pathlib import Path

img_path = Path(__file__).resolve().parent / '..' / 'data' / 'cars2.jpg'
img = cv2.imread(str(img_path))
if img is None:
    raise FileNotFoundError('Could not load ../data/cars2.jpg. Run from inside lab07_kernels_convolution/.')


def update(_=None):
    k = cv2.getTrackbarPos('k', 'Lab07-02 Blur Size')
    if k < 1:
        k = 1
    if k % 2 == 0:
        k += 1
    out = cv2.blur(img, (k, k))
    cv2.imshow('Lab07-02 Blur Size', out)
    cv2.displayOverlay('Lab07-02 Blur Size', f'k={k} (odd enforced)', 50)


cv2.namedWindow('Lab07-02 Blur Size')
cv2.createTrackbar('k', 'Lab07-02 Blur Size', 3, 51, update)
update()

print('Try k=1 (identity), k=3 (textbook small blur), k=51 (heavy smear).')
print("Press 'q' to quit.")

while True:
    if cv2.waitKey(20) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()
