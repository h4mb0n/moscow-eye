FROM python:3.11


LABEL maintainer "ma.tc.ha"
LABEL version "0.1"
LABEL description "Moscow Eye"

# Installer les dépendances
RUN apt-get update && apt-get install -y \
    libgl1 \
    && rm -rf /var/lib/apt/lists/*

# Installer OpenCV
RUN pip install opencv-python-headless

# Copier le script de surveillance
COPY monitor.py /app/monitor.py
WORKDIR /app

CMD ["python", "monitor.py"]