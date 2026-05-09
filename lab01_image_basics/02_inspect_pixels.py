"""
Lab 1 / 02: Inspect pixels by click

WHAT THIS TEACHES (textbook §2):
    Pixel coordinates and channel values are directly queryable from the image matrix.
    Clicking a point reveals its (u, v) location and BGR intensity triplet.

WHAT YOU SEE:
    Clickable image with lime crosshairs at selected points. Terminal prints each click's
    coordinate and BGR value. Press r to clear markers.

OPENCV NOTES:
    Mouse callback provides x, y where x maps to u (column) and y maps to v (row).
"""

import cv2
from pathlib import Path
import numpy as np

LIME = (0, 245, 196)
points = []

img_path = Path(__file__).resolve().parent / '..' / 'data' / 'cars1.jpg'
img = cv2.imread(str(img_path))
if img is None:
    raise FileNotFoundError('Could not load ../data/cars1.jpg. Run from inside lab01_image_basics/.')

base = img.copy()
view = img.copy()


def redraw():
    global view
    view = base.copy()
    for u, v in points:
        cv2.line(view, (u - 10, v), (u + 10, v), LIME, 1)
        cv2.line(view, (u, v - 10), (u, v + 10), LIME, 1)


def on_change(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        points.append((x, y))
        b, g, r = base[y, x]
        print(f'Click (u, v)=({x}, {y}) -> BGR=({int(b)}, {int(g)}, {int(r)})')
        redraw()


cv2.namedWindow('Lab01-02 Inspect Pixels')
cv2.setMouseCallback('Lab01-02 Inspect Pixels', on_change)

print("Click points to inspect BGR values. Press 'r' to reset crosshairs, 'q' to quit.")

while True:
    cv2.imshow('Lab01-02 Inspect Pixels', view)
    key = cv2.waitKey(20) & 0xFF
    if key == ord('r'):
        points.clear()
        redraw()
        print('Crosshairs reset.')
    if key == ord('q'):
        break
cv2.destroyAllWindows()
