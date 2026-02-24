import os
import torch
from ultralytics import YOLO

if torch.cuda.is_available():

    available_gpus = []

    print("Detected CUDA GPUs:")

    for i in range(torch.cuda.device_count()):

        name = torch.cuda.get_device_name(i)

        major, minor = torch.cuda.get_device_capability(i)

        print(f"  GPU {i}: {name} (Compute Capability: {major}.{minor})")

        if major >= 7:  # GPUs with major capability >= 7. ultralytics requirement. ehh, or maybe the downloaded pytorch version requires it?
            available_gpus.append(i)

    if len(available_gpus) == 0:
        device = "cpu"
        batch_size = 4

    elif len(available_gpus) == 1:
        device = available_gpus[0]
        batch_size = 16

    else:
        device = tuple(available_gpus)
        batch_size = 16 * len(available_gpus)

else:
    print("No CUDA GPUs detected.")
    device = "cpu"
    batch_size = 4

print(f"Using device: {device}, batch size: {batch_size}")

# ------------------------------------

model = YOLO("yolo12m.pt")

pwd = os.path.dirname(__file__)
data = os.path.join(pwd, "data.yaml")

model.train(
    data=data,
    epochs=50,
    imgsz=640,
    batch=batch_size,
    device=device,
    workers=2,
    amp=True
)
