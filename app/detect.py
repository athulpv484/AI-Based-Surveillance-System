from ultralytics import YOLO

class Detector:
    def __init__(self):
        self.model = YOLO("yolov8n.pt")

    def detect(self, frame):

        if frame is None:
            return frame, None

        results = self.model(frame, conf=0.25, verbose=False)

        annotated = results[0].plot()

        return annotated, results