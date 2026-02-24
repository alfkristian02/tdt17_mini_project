import os
import random
import shutil

images_dir = "dataset/images/train"
labels_dir = "dataset/labels/train" 

val_images_dir = "dataset/images/val"
val_labels_dir = "dataset/labels/val"

images = [f for f in os.listdir(images_dir) if f.endswith((".png"))]

random.shuffle(images)
split_index = int(0.2 * len(images))
val_images = images[:split_index]

for img in val_images:
    shutil.move(os.path.join(images_dir, img),
                os.path.join(val_images_dir, img))
    
    label_file = os.path.splitext(img)[0] + ".txt"
    label_path = os.path.join(labels_dir, label_file)
    if os.path.exists(label_path):
        shutil.move(label_path,
                    os.path.join(val_labels_dir, label_file))

print(f"Moved {len(val_images)} images and labels to validation set.")
