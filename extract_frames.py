import cv2
import os

video_path = "video/video1.mp4"
output_folder = "frame_v2"

os.makedirs(output_folder, exist_ok=True)

cap = cv2.VideoCapture(video_path)

frame_count = 0
save_every = 15   # every 15th frame

while True:
    ret, frame = cap.read()
    if not ret:
        break

    if frame_count % save_every == 0:
        filename = f"{output_folder}/frame_{frame_count}.jpg"
        cv2.imwrite(filename, frame)

    frame_count += 1

cap.release()
print("Frames extracted")