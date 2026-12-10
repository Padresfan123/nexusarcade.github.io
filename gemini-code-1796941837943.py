import cv2
import numpy as np

# Load the original uploaded image
img = cv2.imread('input_file_0.png')
if img is None:
    import os
    print("Files:", os.listdir('.'))
else:
    h, w, _ = img.shape
    # Crop just the emblem area cleanly without the "NEXUS ARCADE" text
    # From earlier analysis: emblem y is 137 to 437, x is 510 to 898.
    # Let's add comfortable padding around the emblem while staying well above y=469 (where text begins)
    # y: 115 to 455 (height 340), x: 504 to 904 (width 400)
    cropped = img[115:455, 504:904]
    cv2.imwrite('nexus-emblem.png', cropped)
    print("Saved cropped PNG successfully:", cropped.shape)