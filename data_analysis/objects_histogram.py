# Read all labels and take the length of each label list
import os
import matplotlib.pyplot as plt

labels_dir = "dataset/labels"

subfolder = ["train", "val"]

histogram = {}
for folder in subfolder:
    folder_path = os.path.join(labels_dir, folder)
    for filename in os.listdir(folder_path):
        if filename.endswith(".txt"):
            filepath = os.path.join(folder_path, filename)
        with open(filepath, "r") as f:
            lines = f.readlines()
            count = len(lines)
            if count in histogram:
                histogram[count] += 1
            else:
                histogram[count] = 1

# plot histogram
counts = list(histogram.keys())
frequencies = [histogram[count] for count in counts]
plt.bar(counts, frequencies)
plt.xlabel("Number of Objects in Image")
plt.ylabel("Number of Images")
plt.title("Histogram of Objects per Image")
plt.show()
