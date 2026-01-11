import cv2
import os

IMAGE_DIR = "../data/cleaned/images"

def enhance_image(img):
    return cv2.convertScaleAbs(img, alpha=1.2, beta=20)

for split in ["train", "val", "test"]:
    folder = os.path.join(IMAGE_DIR, split)
    for img_name in os.listdir(folder):
        if img_name.lower().endswith((".jpg", ".png")):
            path = os.path.join(folder, img_name)
            img = cv2.imread(path)
            if img is None:
                continue
            enhanced = enhance_image(img)
            cv2.imwrite(path, enhanced)

print("✅ Brightness & contrast enhancement done.")
