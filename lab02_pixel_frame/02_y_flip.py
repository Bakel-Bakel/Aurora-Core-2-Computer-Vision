"""
Lab 2 / 02: Flip v into y_up

WHAT THIS TEACHES (textbook §3):
    Image row index v points downward, but a world-style y axis often points upward.
    The conversion y_up = (H - 1) - v reconciles these coordinate conventions.

WHAT YOU SEE:
    Clickable image with lime dots. Terminal prints image-frame (u, v) and converted y_up.

OPENCV NOTES:
    Mouse callback reports pixel coordinates as integers in image space.
"""

import cv2
from pathlib import Path

LIME = (0, 245, 196)
points = []

img_path = Path(__file__).resolve().parent / '..' / 'data' / 'highway3.jpg'
img = cv2.imread(str(img_path))
if img is None:
    raise FileNotFoundError('Could not load ../data/highway3.jpg. Run from inside lab02_pixel_frame/.')

h, w = img.shape[:2]
base = img.copy()
view = img.copy()


def redraw():
    global view
    view = base.copy()
    for u, v in points:
        cv2.circle(view, (u, v), 5, LIME, -1)


def on_change(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        points.append((x, y))
        # textbook eq. (5): y_up = (H - 1) - v
        y_up = (h - 1) - y
        print(f'Click -> image (u, v)=({x}, {y}), world y_up={y_up}')
        redraw()


cv2.namedWindow('Lab02-02 y_up conversion')
cv2.setMouseCallback('Lab02-02 y_up conversion', on_change)

print("Click anywhere to compare (u,v) and y_up. Press 'r' reset, 'q' quit.")

while True:
    cv2.imshow('Lab02-02 y_up conversion', view)
    key = cv2.waitKey(20) & 0xFF
    if key == ord('r'):
        points.clear()
        redraw()
        print('Points reset.')
    if key == ord('q'):
        break
cv2.destroyAllWindows()
