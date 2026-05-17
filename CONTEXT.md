# moscow-eye — v2

**aka "Anti-choco by software"**

Outil de surveillance de présence via webcam. Si aucun visage n'est détecté pendant 5 secondes, une action est déclenchée (verrouillage de session).

## Ce que ça fait

- Capture en boucle depuis `/dev/video0` (webcam)
- Détection de visage avec **MediaPipe** (robuste : profil, lunettes, éclairage variable)
- Si absence > `ABSENCE_TIMEOUT` secondes (défaut 5, configurable via env) → `loginctl lock-session`
- Verrouillage déclenché **une seule fois** par événement d'absence (flag `locked`)

## Stack

- Python 3.11 + MediaPipe + OpenCV headless
- Dockerisé (nécessite D-Bus monté pour `loginctl`) ou directement sur l'hôte
- `requirements.txt` : `mediapipe`, `opencv-python-headless`

## Fichiers notables

| Fichier | Rôle |
|---------|------|
| `monitor.py` | Script principal, boucle de détection |
| `Dockerfile` | Image python:3.11-slim, libgl1 + libglib2.0-0 |
| `requirements.txt` | Dépendances pip |
| `os`, `time` | Images PostScript (GraphicsMagick, déc. 2024) — captures de test, non versionnées |

## Historique

- **v1** : Haar cascade, log dans /tmp, verrouillage commenté
- **v2** : MediaPipe, `loginctl lock-session` branché, timeout configurable, spam de logs corrigé
