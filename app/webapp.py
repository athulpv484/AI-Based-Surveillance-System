from flask import Flask, render_template, Response
import cv2

from camera import Camera
from detect import Detector
from suspicious import SuspiciousDetector
from alert_manager import AlertManager

app = Flask(__name__)

# INIT ALL SYSTEMS
camera = Camera(0)
detector = Detector()
suspicious = SuspiciousDetector()
alert = AlertManager()


def gen_frames():

    while True:

        frame = camera.get_frame()

        if frame is None:
            continue

        # YOLO detection
        frame, results = detector.detect(frame)

        # suspicious check
        level, alerts = suspicious.analyze(results)

        # ALERT TRIGGER (IMPORTANT)
        alert.trigger(frame, level, alerts)

        # UI TEXT
        cv2.putText(frame,
                    f"STATUS: {level}",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 0, 255),
                    2)

        # encode frame
        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')


@app.route("/")
def index():
    return render_template("dashboard.html")


@app.route("/video")
def video():
    return Response(gen_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')


if __name__ == "__main__":
    print("🚓 SERVER STARTED")
    app.run(debug=True)