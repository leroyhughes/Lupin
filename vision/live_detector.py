import time
import cv2
import supervision as sv
from rfdetr import RFDETRSmall

VIDEO = "rename.mp4" # or put as 0 for live feed webcam
THRESHOLD = 0.65

model = RFDETRSmall(pretrain_weights="runs/sard_v1/checkpoint_best_total.pth")
box_drawer = sv.BoxAnnotator()
label_drawer = sv.LabelAnnotator()

video = cv2.VideoCapture(VIDEO)

while True:
    ok, frame = video.read()
    if not ok:
        break

    start = time.time()

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    detections = model.predict(frame_rgb, threshold=THRESHOLD)

    labels = [f"person {conf:.2f}" for conf in detections.confidence]
    frame = box_drawer.annotate(frame, detections)
    frame = label_drawer.annotate(frame, detections, labels)

    fps = 1 / (time.time() - start)
    cv2.putText(frame, f"FPS: {fps:.1f}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow("Lupin live", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

video.release()
cv2.destroyAllWindows()