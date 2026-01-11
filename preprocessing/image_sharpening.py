import cv2
import os
import numpy as np

IMAGE_DIR = "../data/cleaned/images"

kernel = np.array([[0,-1,0],[-1,5,-1],[0,-1,0]])

for split in ["train", "val", "test"]:
    folder = os.path.join(IMAGE_DIR, split)
    for img_name in os.listdir(folder):
        if img_name.lower().endswith((".jpg", ".png")):
            path = os.path.join(folder, img_name)
            img = cv2.imread(path)
            if img is None:
                continue
            sharpened = cv2.filter2D(img, -1, kernel)
            cv2.imwrite(path, sharpened)

print("✅ Image sharpening done.")
