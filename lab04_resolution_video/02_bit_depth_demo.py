"""
Lab 4 / 02: Bit depth quantization

WHAT THIS TEACHES (textbook §5):
    Bit depth sets how many intensity levels each channel can represent.
    Lowering bits per channel reduces color precision and causes visible banding.

WHAT YOU SEE:
    Multiple quantized outputs from 8 bits down to 1 bit per channel.

OPENCV NOTES:
    Integer quantization can be done with floor division and multiplication by step size.
"""

import cv2
from pathlib import Path

img_path = Path(__file__).resolve().parent / '..' / 'data' / 'cars3.jpg'
img = cv2.imread(str(img_path))
if img is None:
    raise FileNotFoundError('Could not load ../data/cars3.jpg. Run from inside lab04_resolution_video/.')

for bits in [8, 6, 4, 2, 1]:
    levels = 2 ** bits
    step = 256 // levels
    out = (img // step) * step
    colors = levels ** 3
    print(f'{bits} bits/channel -> {levels} levels/channel -> {colors} max colors')
    cv2.imshow(f'Lab04-02 {bits} bits per channel', out)

# textbook §5 quantization: fewer levels create contour-like banding
print('Look at smooth gradients (sky/road shading): banding increases as bits decrease.')
print("Press 'q' to quit.")

while True:
    if cv2.waitKey(20) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()
