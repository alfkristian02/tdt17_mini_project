# read all labels files and count number of the different object classes overall

import os
import matplotlib.pyplot as plt

labels_dir = "dataset/labels"

subfolder = ["train", "val"]

class_counts = {}

for folder in subfolder:
    folder_path = os.path.join(labels_dir, folder)
    for filename in os.listdir(folder_path):
        if filename.endswith(".txt"):
            filepath = os.path.join(folder_path, filename)
            with open(filepath, "r") as f:
                lines = f.readlines()
                for line in lines:
                    cls = int(line.strip().split()[0])
                    if cls in class_counts:
                        class_counts[cls] += 1
                    else:
                        class_counts[cls] = 1

# plot the number of different object classes
classes = list(class_counts.keys())
frequencies = [class_counts[cls] for cls in classes]
plt.bar(classes, frequencies)
plt.xlabel("Object Class")
plt.ylabel("Number of Objects")
plt.title("Number of Different Object Classes Overall")
plt.show()