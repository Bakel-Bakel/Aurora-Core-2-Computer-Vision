"""
Lab 3 / 03: Convert BGR to HSV

WHAT THIS TEACHES (textbook §4):
    HSV separates hue, saturation, and value into channels that better match human color intuition.
    The script also verifies OpenCV's hue scaling convention.

WHAT YOU SEE:
    Separate grayscale windows for H, S, and V channels.

OPENCV NOTES:
    OpenCV stores hue in 0..179 (half-degrees), while S and V are 0..255.
"""

import cv2
from pathlib import Path

img_path = Path(__file__).resolve().parent / '..' / 'data' / 'cars3.jpg'
img = cv2.imread(str(img_path))
if img is None:
    raise FileNotFoundError('Could not load ../data/cars3.jpg. Run from inside lab03_color_spaces/.')

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
h, s, v = cv2.split(hsv)

print(f'H range observed: {int(h.min())}..{int(h.max())} (OpenCV scale 0..179)')
print(f'S range observed: {int(s.min())}..{int(s.max())} (0..255)')
print(f'V range observed: {int(v.min())}..{int(v.max())} (0..255)')
print('Use conversion H_deg = 2 * H_opencv for textbook degrees.')

cv2.imshow('Lab03-03 H channel', h)
cv2.imshow('Lab03-03 S channel', s)
cv2.imshow('Lab03-03 V channel', v)

print("Press 'q' to quit.")
while True:
    if cv2.waitKey(20) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()
