
# Moscow Eye 

aka Anti-choco by software

Surveille la présence de l'utilisateur en capturant des images depuis une webcam. Si aucune présence n'est détectée pendant un certain temps (par défaut, 5 secondes), elle effectue une action prédéfinie.

## 1. Fonctionnalités

* __Détection de visage en temps réel__ : Utilise OpenCV pour identifier les visages à partir du flux vidéo de la webcam.
* __Action en cas d'absence__ : Lorsqu'aucun visage n'est détecté pendant une durée configurable, une action est déclenchée.

## 2. Setup

### Prérequis (pour le dev):
```bash
python3 -m venv venv
pip install opencv-python-headless

source venv/bin/activate
```

### Lancement :
```bash
docker build -t moscow-eye .
docker run --name=Moscow-Eye-dev --device=/dev/video0 moscow-eye 

```

## 3. Todo
Verrouillage sur l'host :
```bash
loginctl lock-session
```
