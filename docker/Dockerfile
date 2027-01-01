# Image de depart : Python 3.11, version legere
FROM python:3.11-slim

# Dossier de travail dans le conteneur
WORKDIR /app

# Les bibliotheques d'abord : cette couche est gardee en cache
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Le code de l'API et le modele exporte (api/model)
COPY api/ api/

# Ou trouver le modele : dans l'image elle-meme
ENV MODEL_URI=api/model

# Port utilise par l'API
EXPOSE 8000

# Commande lancee au demarrage du conteneur
CMD ["uvicorn", "api.app:app", "--host", "0.0.0.0", "--port", "8000"]