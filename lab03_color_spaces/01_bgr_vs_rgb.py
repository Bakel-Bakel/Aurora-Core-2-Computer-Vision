"""
Lab 3 / 01: BGR vs RGB

WHAT THIS TEACHES (textbook §4):
    Channel ordering matters. OpenCV uses BGR internally, so treating BGR data as RGB
    creates visible color errors.

WHAT YOU SEE:
    Side-by-side view: intentionally wrong channel order versus correct OpenCV display.

OPENCV NOTES:
    cv2.imshow expects BGR; libraries like matplotlib often expect RGB.
"""

import cv2
from pathlib import Path
import numpy as np

img_path = Path(__file__).resolve().parent / '..' / 'data' / 'cars3.jpg'
img = cv2.imread(str(img_path))
if img is None:
    raise FileNotFoundError('Could not load ../data/cars3.jpg. Run from inside lab03_color_spaces/.')

wrong = img[:, :, ::-1]
panel = np.hstack([wrong, img])

print('Left panel: channels swapped (looks wrong in OpenCV).')
print('Right panel: original BGR (correct for cv2.imshow).')
print('Reason: cv2.imshow expects BGR ordering.')

cv2.imshow('Lab03-01 Left=RGB-wrong Right=BGR-correct', panel)
print("Press 'q' to quit.")
while True:
    if cv2.waitKey(20) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()
