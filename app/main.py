import cv2
from camera import Camera
from detect import Detector
from suspicious import SuspiciousDetector
from tracker import Tracker
from alert_manager import AlertManager

def main():

    cam = Camera(0)
    det = Detector()
    sus = SuspiciousDetector()
    track = Tracker()
    alert = AlertManager()

    while True:

        frame = cam.get_frame()
        if frame is None:
            break

        frame, results = det.detect(frame)

        level, alerts = sus.analyze(results)

        detections = []

        try:
            for i, box in enumerate(results[0].boxes):
                x1, y1, x2, y2 = box.xyxy[0]

                cx = int((x1 + x2)/2)
                cy = int((y1 + y2)/2)

                detections.append((i, cx, cy))
        except:
            pass

        track.update(detections)

        alert.trigger(frame, level, alerts)

        text = f"Risk: {level} | Objects: {len(results[0].boxes)}"

        cv2.putText(frame, text, (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)

        cv2.imshow("AI CCTV SYSTEM", frame)

        if cv2.waitKey(1) == 27:
            break

    cam.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()