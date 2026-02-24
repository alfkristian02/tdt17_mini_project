import os
import glob

train_dir = "dataset/images/train"
val_dir = "dataset/images/val"

train_images = glob.glob(os.path.join(train_dir, "*.png"))
val_images = glob.glob(os.path.join(val_dir, "*.png"))

# nvm, ofc I want the files to be in random order
# train_images.sort()
# val_images.sort()

train_images = [os.path.relpath(p) for p in train_images]
val_images = [os.path.relpath(p) for p in val_images]

with open("train.txt", "w") as f:
    f.write("\n".join(train_images))

with open("val.txt", "w") as f:
    f.write("\n".join(val_images))
