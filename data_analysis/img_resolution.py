# check image resolution of the dataset images
import os
from PIL import Image
import matplotlib.pyplot as plt

images_dir = "dataset/images"
subfolder = ["train", "val"]
resolutions = {}

for folder in subfolder:
    folder_path = os.path.join(images_dir, folder)
    for filename in os.listdir(folder_path):
        if filename.endswith(".png"):
            filepath = os.path.join(folder_path, filename)
            with Image.open(filepath) as img:
                res = img.size  # (width, height)
                if res in resolutions:
                    resolutions[res] += 1
                else:
                    resolutions[res] = 1

# plot resolution distribution
res_keys = [f"{w}x{h}" for (w, h) in resolutions.keys()]
frequencies = [resolutions[(w, h)] for (w, h) in resolutions.keys()]
plt.bar(res_keys, frequencies)
plt.xlabel("Image Resolution (Width x Height)")
plt.ylabel("Number of Images")
plt.title("Image Resolution Distribution in Dataset")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()