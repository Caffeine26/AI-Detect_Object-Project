import os
import hashlib

IMAGE_DIR = "../data/cleaned/images"

def file_hash(path):
    with open(path, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()

for split in ["train", "val", "test"]:
    folder = os.path.join(IMAGE_DIR, split)
    hashes = {}
    for img in os.listdir(folder):
        path = os.path.join(folder, img)
        if not img.lower().endswith((".jpg", ".png")):
            continue
        h = file_hash(path)
        if h in hashes:
            os.remove(path)
            print(f"🗑 Removed duplicate: {img}")
        else:
            hashes[h] = img

print("✅ Duplicate removal done.")
