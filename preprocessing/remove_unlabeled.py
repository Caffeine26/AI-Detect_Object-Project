import os

IMAGE_DIR = "../data/cleaned/images"
LABEL_DIR = "../data/cleaned/labels"

for split in ["train", "val", "test"]:
    img_folder = os.path.join(IMAGE_DIR, split)
    label_folder = os.path.join(LABEL_DIR, split)

    for img in os.listdir(img_folder):
        name, _ = os.path.splitext(img)
        label_path = os.path.join(label_folder, name + ".txt")

        if not os.path.exists(label_path):
            os.remove(os.path.join(img_folder, img))
            print(f"🗑 Removed unlabeled image: {img}")

print("✅ Unlabeled images removed.")
