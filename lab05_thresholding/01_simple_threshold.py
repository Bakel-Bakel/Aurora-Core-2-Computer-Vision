"""
Lab 5 / 01: Simple fixed thresholds

WHAT THIS TEACHES (textbook §6.2):
    Binary thresholding keeps pixels above a cutoff and suppresses the rest.
    Different threshold values reveal different structures in the same grayscale image.

WHAT YOU SEE:
    Original grayscale image plus binary outputs at tau = 50, 128, 200.

OPENCV NOTES:
    cv2.threshold returns (threshold_used, binary_image).
"""

import cv2
from pathlib import Path
import numpy as np

img_path = Path(__file__).resolve().parent / '..' / 'data' / 'cars2.jpg'
img = cv2.imread(str(img_path))
if img is None:
    raise FileNotFoundError('Could not load ../data/cars2.jpg. Run from inside lab05_thresholding/.')

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

results = [gray]
labels = ['gray']
for tau in [50, 128, 200]:
    _, bw = cv2.threshold(gray, tau, 255, cv2.THRESH_BINARY)
    count = int(np.count_nonzero(bw))
    ratio = count / bw.size * 100.0
    print(f'tau={tau}: surviving white pixels={count} ({ratio:.2f}%)')
    results.append(bw)
    labels.append(f'tau={tau}')

panel = np.hstack(results)
cv2.imshow('Lab05-01 gray | tau50 | tau128 | tau200', panel)
print("Press 'q' to quit.")

while True:
    if cv2.waitKey(20) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()
