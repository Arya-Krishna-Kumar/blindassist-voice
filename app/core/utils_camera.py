import cv2


def capture_image(tmp_path: str = "capture.jpg") -> str:
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise RuntimeError("Could not access the camera")
    ret, frame = cap.read()
    cap.release()
    if not ret:
        raise RuntimeError("Failed to capture image")
    cv2.imwrite(tmp_path, frame)
    return tmp_path


