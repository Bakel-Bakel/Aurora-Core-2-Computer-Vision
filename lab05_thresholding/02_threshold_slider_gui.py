"""
Lab 5 / 02: Threshold slider

WHAT THIS TEACHES (textbook §6.2):
    A single threshold parameter controls which intensity structures become foreground.
    Interactive tuning makes this sensitivity immediate and visual.

WHAT YOU SEE:
    Live binary mask update as tau slider moves from 0 to 255.

OPENCV NOTES:
    Trackbar callbacks should re-read slider values and re-render output.
"""

import cv2
from pathlib import Path
import numpy as np

img_path = Path(__file__).resolve().parent / '..' / 'data' / 'highway2.jpg'
img = cv2.imread(str(img_path))
if img is None:
    raise FileNotFoundError('Could not load ../data/highway2.jpg. Run from inside lab05_thresholding/.')

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)


def update(_=None):
    tau = cv2.getTrackbarPos('tau', 'Lab05-02 Threshold GUI')
    _, bw = cv2.threshold(gray, tau, 255, cv2.THRESH_BINARY)
    count = int(np.count_nonzero(bw))
    ratio = 100.0 * count / bw.size
    cv2.imshow('Lab05-02 Threshold GUI', bw)
    cv2.displayOverlay('Lab05-02 Threshold GUI', f'tau={tau} | white={ratio:.2f}%', 50)


cv2.namedWindow('Lab05-02 Threshold GUI')
cv2.createTrackbar('tau', 'Lab05-02 Threshold GUI', 128, 255, update)
update()

print('Move tau slider: lane marks, sky, and cars appear/disappear at different values.')
print("Press 'q' to quit.")

while True:
    if cv2.waitKey(20) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()
