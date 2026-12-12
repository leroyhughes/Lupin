import os
import csv
import cv2
import supervision as sv
from rfdetr import RFDETRSmall

model = RFDETRSmall(pretrain_weights="runs/sard_v1/checkpoint_best_total.pth")
os.makedirs("detections", exist_ok=True)

box_drawer = sv.BoxAnnotator()
label_drawer = sv.LabelAnnotator()

rows = []

for filename in os.listdir("frames"):
    image = cv2.imread(f"frames/{filename}")
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    detections = model.predict(image_rgb, threshold=0.5)
    detections = detections[detections.class_id == 1]

    people = len(detections)
    print(f"{filename}: {people} people")

    if people == 0:
        top = 0
    else:
        top = round(float(detections.confidence.max()), 2)

    rows.append({
        "image": filename,
        "people": people,
        "top_confidence": top,
    })

    labels = [f"person {conf:.2f}" for conf in detections.confidence]
    boxed = box_drawer.annotate(image.copy(), detections)
    boxed = label_drawer.annotate(boxed, detections, labels)
    cv2.imwrite(f"detections/{filename}", boxed)

with open("detections.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["image", "people", "top_confidence"])
    writer.writeheader()
    writer.writerows(rows)