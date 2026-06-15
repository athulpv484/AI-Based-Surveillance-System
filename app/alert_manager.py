import os
import cv2
from datetime import datetime
import winsound
import threading

class AlertManager:

    def __init__(self):
        self.img_folder = "../screenshots"
        self.log_folder = "../logs"

        os.makedirs(self.img_folder, exist_ok=True)
        os.makedirs(self.log_folder, exist_ok=True)

    def play_alarm(self):

        def sound():
            try:
                winsound.Beep(1000, 500)
                winsound.Beep(1400, 500)
                winsound.Beep(1800, 500)
            except:
                pass

        threading.Thread(target=sound, daemon=True).start()

    def trigger(self, frame, level, alerts):

        if level != "HIGH":
            return

        self.play_alarm()

        name = datetime.now().strftime("%Y%m%d_%H%M%S")

        img_path = f"{self.img_folder}/alert_{name}.jpg"
        cv2.imwrite(img_path, frame)

        with open(f"{self.log_folder}/alerts.log", "a") as f:
            f.write(f"{name} | {level} | {alerts}\n")

        print("🚨 ALERT TRIGGERED")