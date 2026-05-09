"""
Lab 8 / 03: Canny threshold GUI

WHAT THIS TEACHES (textbook §8):
    Canny edge output depends on low/high hysteresis thresholds. Tuning these values
    changes sensitivity to weak versus strong edges.

WHAT YOU SEE:
    Live Canny edge map with low and high sliders.

OPENCV NOTES:
    Keep high >= low for meaningful hysteresis behavior.
"""

import cv2
from pathlib import Path

img_path = Path(__file__).resolve().parent / '..' / 'data' / 'highway2.jpg'
img = cv2.imread(str(img_path))
if img is None:
    raise FileNotFoundError('Could not load ../data/highway2.jpg. Run from inside lab08_edges_sobel/.')

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)


def update(_=None):
    low = cv2.getTrackbarPos('low', 'Lab08-03 Canny GUI')
    high = cv2.getTrackbarPos('high', 'Lab08-03 Canny GUI')
    if high < low:
        high = low
        cv2.setTrackbarPos('high', 'Lab08-03 Canny GUI', high)
    edges = cv2.Canny(gray, low, high)
    cv2.imshow('Lab08-03 Canny GUI', edges)


cv2.namedWindow('Lab08-03 Canny GUI')
cv2.createTrackbar('low', 'Lab08-03 Canny GUI', 50, 255, update)
cv2.createTrackbar('high', 'Lab08-03 Canny GUI', 150, 255, update)
update()

print('Try (50,150) classic, (10,40) sensitive, (100,200) conservative.')
print("Press 'q' to quit.")

while True:
    if cv2.waitKey(20) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()
