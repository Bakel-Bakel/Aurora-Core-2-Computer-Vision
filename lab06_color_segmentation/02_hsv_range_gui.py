"""
Lab 6 / 02: HSV range tuning GUI

WHAT THIS TEACHES (textbook §6.3):
    Segmentation quality depends strongly on boundary choices in HSV space.
    Interactive sliders reveal precision-recall trade-offs visually.

WHAT YOU SEE:
    Three horizontal panels: original | mask | masked output.

OPENCV NOTES:
    For slider callbacks, read all trackbar values each update and regenerate outputs.
"""

import cv2
from pathlib import Path
import numpy as np

img_path = Path(__file__).resolve().parent / '..' / 'data' / 'cars1.jpg'
img = cv2.imread(str(img_path))
if img is None:
    raise FileNotFoundError('Could not load ../data/cars1.jpg. Run from inside lab06_color_segmentation/.')

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
last_bounds = None


def get_bounds():
    h_lo = cv2.getTrackbarPos('H lo', 'Lab06-02 HSV Range GUI')
    h_hi = cv2.getTrackbarPos('H hi', 'Lab06-02 HSV Range GUI')
    s_lo = cv2.getTrackbarPos('S lo', 'Lab06-02 HSV Range GUI')
    s_hi = cv2.getTrackbarPos('S hi', 'Lab06-02 HSV Range GUI')
    v_lo = cv2.getTrackbarPos('V lo', 'Lab06-02 HSV Range GUI')
    v_hi = cv2.getTrackbarPos('V hi', 'Lab06-02 HSV Range GUI')
    lo = np.array([h_lo, s_lo, v_lo], dtype=np.uint8)
    hi = np.array([h_hi, s_hi, v_hi], dtype=np.uint8)
    return lo, hi


def update(_=None):
    global last_bounds
    lo, hi = get_bounds()
    last_bounds = (lo, hi)
    mask = cv2.inRange(hsv, lo, hi)
    masked = cv2.bitwise_and(img, img, mask=mask)
    mask_bgr = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
    panel = np.hstack([img, mask_bgr, masked])
    cv2.imshow('Lab06-02 HSV Range GUI', panel)


cv2.namedWindow('Lab06-02 HSV Range GUI')
cv2.createTrackbar('H lo', 'Lab06-02 HSV Range GUI', 0, 179, update)
cv2.createTrackbar('H hi', 'Lab06-02 HSV Range GUI', 25, 179, update)
cv2.createTrackbar('S lo', 'Lab06-02 HSV Range GUI', 60, 255, update)
cv2.createTrackbar('S hi', 'Lab06-02 HSV Range GUI', 255, 255, update)
cv2.createTrackbar('V lo', 'Lab06-02 HSV Range GUI', 60, 255, update)
cv2.createTrackbar('V hi', 'Lab06-02 HSV Range GUI', 255, 255, update)
update()

print("Tune HSV bounds. Press 'p' to print current bounds. Press 'q' to quit.")

while True:
    key = cv2.waitKey(20) & 0xFF
    if key == ord('p') and last_bounds is not None:
        lo, hi = last_bounds
        print(f'Current bounds -> lower={lo.tolist()} upper={hi.tolist()}')
    if key == ord('q'):
        break
cv2.destroyAllWindows()
