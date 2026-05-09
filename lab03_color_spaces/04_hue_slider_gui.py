"""
Lab 3 / 04: HSV slider

WHAT THIS TEACHES:
    Hue changes the color type.
    Saturation controls color strength.
    Value controls brightness.

WHAT YOU SEE:
    Interactive display where you can adjust Hue, Saturation, and Value.
"""

import cv2
from pathlib import Path
import numpy as np

img_path = Path(__file__).resolve().parent / '..' / 'data' / 'highway3.jpg'
img = cv2.imread(str(img_path))

if img is None:
    raise FileNotFoundError(
        'Could not load ../data/highway3.jpg. Run from inside lab03_color_spaces/.'
    )

hsv_base = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

window_name = 'Lab03-04 HSV Adjust'


def update(_=None):
    hue_add = cv2.getTrackbarPos('Hue +', window_name)
    sat_scale = cv2.getTrackbarPos('Saturation %', window_name)
    val_scale = cv2.getTrackbarPos('Value %', window_name)

    hsv = hsv_base.copy()

    # Hue: circular, so we use modulo 180
    h = hsv[:, :, 0].astype(np.int16)
    h = (h + hue_add) % 180
    hsv[:, :, 0] = h.astype(np.uint8)

    # Saturation: 0 = grayscale, 100 = original, 200 = double saturation
    s = hsv[:, :, 1].astype(np.float32)
    s = s * (sat_scale / 100.0)
    s = np.clip(s, 0, 255)
    hsv[:, :, 1] = s.astype(np.uint8)

    # Value: 0 = black, 100 = original brightness, 200 = brighter
    v = hsv[:, :, 2].astype(np.float32)
    v = v * (val_scale / 100.0)
    v = np.clip(v, 0, 255)
    hsv[:, :, 2] = v.astype(np.uint8)

    out = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    cv2.imshow(window_name, out)


cv2.namedWindow(window_name)

cv2.createTrackbar('Hue +', window_name, 0, 179, update)
cv2.createTrackbar('Saturation %', window_name, 100, 200, update)
cv2.createTrackbar('Value %', window_name, 100, 200, update)

update()

print('Drag Hue + to rotate colors.')
print('Drag Saturation % to reduce or increase color strength.')
print('Drag Value % to reduce or increase brightness.')
print("Press 'q' to quit.")

while True:
    if cv2.waitKey(20) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()
