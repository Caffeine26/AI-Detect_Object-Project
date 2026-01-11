import os

LABEL_DIR = "../data/cleaned/labels"

def valid_bbox(values):
    _, x, y, w, h = values
    return 0 <= x <= 1 and 0 <= y <= 1 and 0 < w <= 1 and 0 < h <= 1

for split in ["train", "val", "test"]:
    folder = os.path.join(LABEL_DIR, split)
    for label in os.listdir(folder):
        path = os.path.join(folder, label)
        with open(path, "r") as f:
            lines = f.readlines()

        valid_lines = []
        for line in lines:
            values = list(map(float, line.strip().split()))
            if len(values) == 5 and valid_bbox(values):
                valid_lines.append(line)

        if valid_lines:
            with open(path, "w") as f:
                f.writelines(valid_lines)
        else:
            os.remove(path)
            print(f"🗑 Removed invalid label: {label}")

print("✅ Bounding box validation complete.")
