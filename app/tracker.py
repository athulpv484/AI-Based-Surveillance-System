import time
import math

class Tracker:
    def __init__(self):
        self.objects = {}
        self.threshold = 20

    def update(self, detections):

        now = time.time()
        statuses = []

        for obj_id, x, y in detections:

            if obj_id in self.objects:
                px, py, pt = self.objects[obj_id]

                dist = math.sqrt((x-px)**2 + (y-py)**2)
                dt = now - pt

                speed = dist / dt if dt > 0 else 0

                status = "RUNNING" if speed > self.threshold else "NORMAL"

                statuses.append((obj_id, status, speed))
            else:
                statuses.append((obj_id, "NEW", 0))

            self.objects[obj_id] = (x, y, now)

        return statuses