# moscow-eye

**aka "Anti-choco by software"**

Outil de surveillance de présence via webcam. Si aucun visage n'est détecté pendant 5 secondes, une action est déclenchée (verrouillage de session).

## Ce que ça fait

- Capture en boucle depuis `/dev/video0` (webcam)
- Détection de visage avec OpenCV (Haar cascade `haarcascade_frontalface_default.xml`)
- Si absence > 5 secondes → appelle `lock_screen()`
- `lock_screen()` : actuellement juste log dans `/tmp/absence_detected.txt` ; la vraie action (`loginctl lock-session`) est commentée

## Stack

- Python 3.11 + OpenCV headless (`opencv-python-headless`)
- Dockerisé : `docker build -t moscow-eye .` / `docker run --device=/dev/video0 moscow-eye`
- venv local pour le dev

## Fichiers notables

| Fichier | Rôle |
|---------|------|
| `monitor.py` | Script principal, boucle de détection |
| `Dockerfile` | Image python:3.11, installe libgl1 + opencv |
| `os`, `time` | Images PostScript (GraphicsMagick, déc. 2024) — captures de test, ~12MB chacune |

## État

- Proto fonctionnel, verrouillage réel non branché (ligne commentée dans `lock_screen()`)
- Todo dans le Readme : activer `loginctl lock-session` via `docker exec`
