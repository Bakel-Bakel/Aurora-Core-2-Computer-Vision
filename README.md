# AuroraCV Labs

AuroraCV Labs is the practical OpenCV code companion for **Aurora Robotics Core Workshop 2, Lecture 1**. It sits alongside `Aurora_CV_Lecture1_Images_and_Pixels.pptx` and `AuroraCV.pdf`, so students can map each mathematical concept to a runnable script and visual result.

## Lab Map

| Lab Folder | Math Companion Section | What You Learn |
|---|---|---|
| `lab01_image_basics/` | §2 | Load images, inspect shape/type/memory, and treat images as matrices of numbers. |
| `lab02_pixel_frame/` | §3 | Understand the `(u, v)` pixel frame and why image `v` increases downward. |
| `lab03_color_spaces/` | §4 | Compare BGR/RGB and inspect channel behavior in BGR and HSV. |
| `lab04_resolution_video/` | §5 | Explore how resolution and bit depth change detail and storage cost. |
| `lab05_thresholding/` | §6.2 | Convert grayscale intensities into binary masks with fixed and interactive thresholds. |
| `lab06_color_segmentation/` | §6.3 | Build and tune an HSV orange detector, then observe real-world false positives. |
| `lab07_kernels_convolution/` | §7 | Apply box blur and custom kernels to understand weighted local filtering. |
| `lab08_edges_sobel/` | §8 | Compute Sobel derivatives, gradient magnitude, and interactive Canny edges. |
| `lab09_capstone_lane_lines/` | §8 + pipeline integration | Combine blur, Canny, ROI masking, and Hough lines for lane detection. |

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install opencv-python numpy
cd lab01_image_basics
python 01_load_and_show.py
```

The smoke test should load and display `cars1.jpg`, print image metadata, and wait for `q`.

## OpenCV Gotchas (Keep These Handy)

- **BGR, not RGB**: `cv2.imread()` and `cv2.imshow()` both use BGR order.
- **Hue is `0..179`, not `0..359`**: OpenCV stores half-degree hue in 8-bit form.
- **Image shape is `(H, W, C)`**: indexing is `img[v, u]`, matching textbook notation `I_{v,u}`.
- **`uint8` arithmetic wraps silently**: upcast before add/subtract operations.

## How A Lab Is Structured

Every script starts with this docstring template:

```python
"""
Lab N / 0X: <short title>

WHAT THIS TEACHES (textbook §X.Y):
    <one-paragraph plain-English summary>

WHAT YOU SEE:
    <what appears on screen and what to look for>

OPENCV NOTES:
    <library quirks specific to this lab>
"""
```

Every interactive script uses OpenCV windows and exits with `q`:

```python
while True:
    if cv2.waitKey(20) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()
```

## Recommended Workflow

1. Read the lab `README.md` first to understand the objective.
2. Open each script and read the header docstring.
3. Run scripts in numeric order.
4. Change one parameter (threshold/kernel/HSV bounds) and re-run.
5. Match what changed on screen to the corresponding equation in `AuroraCV.pdf`.

## Why Still Images First

Lecture 1 intentionally uses fixed images instead of live camera feed. With fixed input, only the code changes, which makes debugging and concept validation far easier for beginners. Once students trust the math-to-code relationship, later lectures can safely add camera dynamics.

## Dataset Images

| Image | Why It Is Included |
|---|---|
| `cars1.jpg` | Urban traffic scene with orange cones and red vehicle for HSV segmentation trade-offs. |
| `cars2.jpg` | Good grayscale contrast for thresholding and blur experiments. |
| `cars3.jpg` | Strong color variation for BGR/RGB, channel split, and HSV studies. |
| `highway2.jpg` | Highway geometry useful for edge detection and lane pipeline tuning. |
| `highway3.jpg` | Alternate roadway perspective for coordinate-frame and hue-shift exercises. |

## Troubleshooting

- **`imread` returns `None`**: run scripts from inside each lab folder and verify `../data/...` paths.
- **Window closes immediately**: ensure you are not running in a headless environment and wait for `q`.
- **Trackbar callback does not update**: confirm callback reads slider values and is called once at startup.
- **HSV numbers look wrong**: remember OpenCV hue uses half-degrees (`H_deg = 2 * H_opencv`).
