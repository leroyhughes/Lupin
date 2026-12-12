import cv2
import os

video = cv2.VideoCapture("drone.mp4")

if not video.isOpened():
    print("Could not open video")
else:
    fps = video.get(cv2.CAP_PROP_FPS)
    frame_count = video.get(cv2.CAP_PROP_FRAME_COUNT)
    print(f"FPS: {fps}")
    print(f"Total frames: {frame_count}")
    length = frame_count / fps
    print(f"Length: {round(length, 1)} seconds")

    os.makedirs("frames", exist_ok=True)

    interval = round(fps)
    count = 0
    saved = 0
    while True:
        ok, frame = video.read()
        if not ok:
            break
        if count % interval == 0:
            cv2.imwrite(f"frames/frame_{count}.jpg", frame)
            saved = saved + 1
        count = count + 1
        
    print(f"Frames read: {count}")
    print(f"Saved: {saved}")
    video.release()