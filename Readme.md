
# Moscow Eye

aka Anti-choco by software

Surveille la présence de l'utilisateur en capturant des images depuis une webcam. Si aucune présence n'est détectée pendant un certain temps (par défaut, 5 secondes), elle verrouille la session.

## Fonctionnalités

* **Détection de visage robuste** : MediaPipe Face Detection (fonctionne de profil, avec lunettes, éclairage variable)
* **Verrouillage de session réel** : `loginctl lock-session` déclenché une seule fois par absence
* **Timeout configurable** : variable d'environnement `ABSENCE_TIMEOUT` (secondes)

## Setup (hôte)

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
ABSENCE_TIMEOUT=10 python monitor.py
```

## Setup (Docker)

```bash
docker build -t moscow-eye .

# Note : le verrouillage loginctl nécessite d'exposer le socket logind/D-Bus
docker run --name=moscow-eye \
  --device=/dev/video0 \
  -e ABSENCE_TIMEOUT=10 \
  -v /run/user/1000/bus:/run/user/1000/bus \
  -e DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1000/bus \
  moscow-eye
```
