# Moscow Eye

aka **Anti-choco by software**

Surveille la présence de l'utilisateur via webcam. Si aucun visage n'est détecté pendant un certain temps, la session se verrouille automatiquement.

## Fonctionnement

- Capture en boucle depuis la webcam (`/dev/video0`)
- Détection de visage avec **MediaPipe** (robuste : profil, lunettes, éclairage variable)
- Absence détectée → `loginctl lock-session` déclenché une seule fois par événement
- Timeout configurable via la variable d'environnement `ABSENCE_TIMEOUT` (défaut : 5 secondes)

## Installation (hôte)

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Lancement

```bash
# timeout par défaut (5s)
python monitor.py

# timeout personnalisé
ABSENCE_TIMEOUT=10 python monitor.py
```

## Docker

```bash
docker build -t moscow-eye .

# Note : loginctl nécessite le socket D-Bus de l'hôte
docker run --name=moscow-eye \
  --device=/dev/video0 \
  -e ABSENCE_TIMEOUT=10 \
  -v /run/user/1000/bus:/run/user/1000/bus \
  -e DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1000/bus \
  moscow-eye
```

> Remplacer `1000` par ton UID (`id -u`).

## Versions

- **v1** — Haar cascade, log dans `/tmp`, verrouillage commenté
- **v2** — MediaPipe, `loginctl lock-session` branché, timeout configurable
