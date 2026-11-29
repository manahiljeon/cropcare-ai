import cv2
import numpy as np

def estimate_severity(image_bytes):
    arr = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
    if img is None:
        return 0.0, "Unknown"

    img = cv2.resize(img, (512, 512))
    img = cv2.GaussianBlur(img, (5, 5), 0)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    healthy = cv2.inRange(hsv, (35, 40, 40), (85, 255, 255))
    yellow = cv2.inRange(hsv, (18, 60, 80), (34, 255, 255))
    brown = cv2.inRange(hsv, (5, 60, 30), (18, 255, 220))
    diseased = cv2.bitwise_or(yellow, brown)

    leaf_px = cv2.countNonZero(cv2.bitwise_or(healthy, diseased))
    if leaf_px == 0:
        return 0.0, "Unknown"

    pct = cv2.countNonZero(diseased) / leaf_px * 100
    if pct < 10:
        level = "Mild"
    elif pct < 30:
        level = "Moderate"
    else:
        level = "Severe"
    return round(pct, 1), level