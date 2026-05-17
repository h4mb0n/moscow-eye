import cv2
import mediapipe as mp
import time
import os
import subprocess
from datetime import datetime

ABSENCE_TIMEOUT = int(os.environ.get("ABSENCE_TIMEOUT", "5"))

mp_face = mp.solutions.face_detection
detector = mp_face.FaceDetection(min_detection_confidence=0.5, model_selection=0)

camera = cv2.VideoCapture(0)
if not camera.isOpened():
    raise RuntimeError("Impossible d'ouvrir la webcam")

last_seen = time.time()
locked = False

try:
    while True:
        ret, frame = camera.read()
        if not ret:
            print("Erreur lors de la capture vidéo")
            break

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = detector.process(rgb)

        if results.detections:
            last_seen = time.time()
            locked = False
        elif not locked and time.time() - last_seen > ABSENCE_TIMEOUT:
            print(f"[{datetime.now():%H:%M:%S}] Absence détectée — verrouillage")
            subprocess.run(["loginctl", "lock-session"], check=False)
            locked = True

        time.sleep(0.5)
finally:
    camera.release()
    detector.close()
