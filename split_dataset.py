import os
import shutil
import random

# Make sure to use the full absolute paths
random.seed(42)

# Full paths to your train images and labels
img_dir = r"C:\Users\User\AI-Detector\carrot-detect\data\cleaned\images\train"
label_dir = r"C:\Users\User\AI-Detector\carrot-detect\data\cleaned\labels\train"

# Ratios for validation and test sets
val_ratio = 0.2
test_ratio = 0.1  # optional, if you want a separate test set

# Get all images
images = [f for f in os.listdir(img_dir) if f.endswith(".jpg")]
random.shuffle(images)

# Calculate counts
num_val = int(len(images) * val_ratio)
num_test = int(len(images) * test_ratio)

val_images = images[:num_val]
test_images = images[num_val:num_val+num_test]
train_images = images[num_val+num_test:]

# Create folders if they don't exist
os.makedirs(r"C:\Users\User\AI-Detector\carrot-detect\data\cleaned\images\val", exist_ok=True)
os.makedirs(r"C:\Users\User\AI-Detector\carrot-detect\data\cleaned\labels\val", exist_ok=True)
os.makedirs(r"C:\Users\User\AI-Detector\carrot-detect\data\cleaned\images\test", exist_ok=True)
os.makedirs(r"C:\Users\User\AI-Detector\carrot-detect\data\cleaned\labels\test", exist_ok=True)

# Move validation images and labels
for img in val_images:
    shutil.move(os.path.join(img_dir, img),
                r"C:\Users\User\AI-Detector\carrot-detect\data\cleaned\images\val")
    txt_file = img.replace(".jpg", ".txt")
    shutil.move(os.path.join(label_dir, txt_file),
                r"C:\Users\User\AI-Detector\carrot-detect\data\cleaned\labels\val")

# Move test images and labels
for img in test_images:
    shutil.move(os.path.join(img_dir, img),
                r"C:\Users\User\AI-Detector\carrot-detect\data\cleaned\images\test")
    txt_file = img.replace(".jpg", ".txt")
    shutil.move(os.path.join(label_dir, txt_file),
                r"C:\Users\User\AI-Detector\carrot-detect\data\cleaned\labels\test")

print(f"Train: {len(train_images)} images")
print(f"Validation: {len(val_images)} images")
print(f"Test: {len(test_images)} images")
