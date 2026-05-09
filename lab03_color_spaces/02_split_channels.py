"""
Lab 3 / 02: Split B, G, R channels

WHAT THIS TEACHES (textbook §4):
    Color channels are separate intensity maps. Splitting channels reveals which regions
    are strong in each color basis component.

WHAT YOU SEE:
    Original BGR image plus B, G, R channel images shown as grayscale.

OPENCV NOTES:
    cv2.split returns arrays in B, G, R order for OpenCV images.
"""

import cv2
from pathlib import Path

img_path = Path(__file__).resolve().parent / '..' / 'data' / 'cars3.jpg'
img = cv2.imread(str(img_path))
if img is None:
    raise FileNotFoundError('Could not load ../data/cars3.jpg. Run from inside lab03_color_spaces/.')

b, g, r = cv2.split(img)

print('Showing original plus B, G, R channels as grayscale images.')
print('Look at red objects: they appear bright in R and dimmer in B/G.')

cv2.imshow('Lab03-02 Original (BGR)', img)
cv2.imshow('Lab03-02 Channel B', b)
cv2.imshow('Lab03-02 Channel G', g)
cv2.imshow('Lab03-02 Channel R', r)

print("Press 'q' to quit.")
while True:
    if cv2.waitKey(20) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()
