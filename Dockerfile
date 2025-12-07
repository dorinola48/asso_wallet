# ===========================
#   1. Image de base
# ===========================
FROM python:3.12-slim

# Pas de buffer → logs immédiats
ENV PYTHONUNBUFFERED=1

# ===========================
#   2. Dossier de travail
# ===========================
WORKDIR /app

# ===========================
#   3. Dépendances système
# ===========================
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# ===========================
#   4. Installation Python
# ===========================
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ===========================
#   5. Code de l’application
# ===========================
COPY . .

# ===========================
#   6. Exposition du port
# ===========================
EXPOSE 8000

# ===========================
#   7. Commande de lancement
# ===========================
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
