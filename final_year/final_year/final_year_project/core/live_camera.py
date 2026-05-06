import cv2

def get_live_frames(camera_index=0, max_frames=30):
    cap = cv2.VideoCapture(camera_index)
    frames = []

    while len(frames) < max_frames:
        ret, frame = cap.read()
        if not ret:
            break
        frames.append(frame)

    cap.release()
    return frames
