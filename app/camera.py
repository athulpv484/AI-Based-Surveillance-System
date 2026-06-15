import cv2
import time

class Camera:
    def __init__(self, source=0):

        # IMPORTANT: try default backend first
        self.cap = cv2.VideoCapture(source)

        time.sleep(1)

        if not self.cap.isOpened():
            print("❌ Camera failed to open")

    def get_frame(self):

        ret, frame = self.cap.read()

        if not ret or frame is None:
            return None

        return frame

    def release(self):
        self.cap.release()