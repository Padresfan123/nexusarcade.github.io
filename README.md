import cv2
import numpy as np

# Load the image to inspect dimensions and crop the icon area
img = cv2.imread('image_b7752c.png')
h, w, _ = img.shape
print(f"Image size: {w}x{h}")

# Crop the top half containing the emblem (above the text "NEXUS ARCADE")
# Looking at the image, the emblem sits from roughly y=13% to y=58%, x=34% to x=66%
crop = img[int(h*0.13):int(h*0.59), int(w*0.35):int(w*0.65)]
cv2.imwrite('emblem_crop.png', crop)
print("Cropped emblem saved.")
