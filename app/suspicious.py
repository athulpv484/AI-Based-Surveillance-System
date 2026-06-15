class SuspiciousDetector:

    def analyze(self, results):

        if results is None:
            return "LOW", []

        boxes = results[0].boxes

        if boxes is None or len(boxes) == 0:
            return "LOW", []

        names = results[0].names

        alerts = []
        max_conf = 0

        for box in boxes:

            cls_id = int(box.cls[0])
            conf = float(box.conf[0])
            label = names[cls_id]

            if conf > max_conf:
                max_conf = conf

            # 🚨 OBJECT BASED ALERTS
            if label in ["scissors", "knife", "sports ball"]:
                alerts.append(f"Danger object detected: {label} ({conf:.2f})")

        # risk logic
        if len(alerts) > 0 and max_conf > 0.4:
            return "HIGH", alerts

        elif max_conf > 0.25:
            return "MEDIUM", ["Suspicious activity detected"]

        else:
            return "LOW", []