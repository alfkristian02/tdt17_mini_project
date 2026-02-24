import cv2

IMAGE_PATH = "dataset/images/train/frame_000040.png"
LABEL_PATH = "dataset/labels/train/frame_000040.txt"

COLORS = {
    0: (0, 255, 0),
    1: (255, 0, 0),
    2: (0, 0, 255)
}

CLASS_NAMES = {
    0: "Player",
    1: "Ball",
    2: "Event"
}

def load_yolo_labels(label_path):
    boxes = []
    try:
        with open(label_path, "r") as f:
            for line in f:
                cls, x, y, w, h = map(float, line.strip().split())
                boxes.append((int(cls), x, y, w, h))
    except FileNotFoundError:
        print(f"Label file not found: {label_path}")
    return boxes

def draw_boxes(image, boxes):
    ih, iw = image.shape[:2]

    for cls, x, y, w, h in boxes:

        x1 = int((x - w / 2) * iw)
        y1 = int((y - h / 2) * ih)
        x2 = int((x + w / 2) * iw)
        y2 = int((y + h / 2) * ih)

        color = COLORS.get(cls, (255, 255, 255))

        cv2.rectangle(image, (x1, y1), (x2, y2), color, 2)

        label = CLASS_NAMES.get(cls, str(cls))
        cv2.putText(image, label, (x1, y1 - 5),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

    return image

def main():
    image = cv2.imread(IMAGE_PATH)
    if image is None:
        print(f"Error: Image not found at {IMAGE_PATH}")
        return

    boxes = load_yolo_labels(LABEL_PATH)
    image = draw_boxes(image, boxes)

    cv2.imshow("YOLO Boxes", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
