import cv2
import time
import os
from datetime import datetime

def lock_screen():
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("/tmp/absence_detected.txt", "a") as f:
        f.write(f"Absence détectée à : {current_time}\n")

    # Envoyer une commande à l'hôte
    #os.system("docker exec host_container_name loginctl lock-session")

# détecteur de visage
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Init
camera = cv2.VideoCapture(0)  # 0 pour la première webcam
last_seen = time.time()

try:
    while True:
        ret, frame = camera.read()
        if not ret:
            print("Erreur lors de la capture vidéo")
            break

        # Convertir en niveaux de gris pour la détection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

        if len(faces) > 0:
            last_seen = time.time()

        # Vérifier si absence prolongée

        if time.time() - last_seen > 5:  # Absence détectée après 5 secondes
            lock_screen()


        time.sleep(1)
finally:
    camera.release()
    cv2.destroyAllWindows()
