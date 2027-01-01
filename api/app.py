import os
from typing import Literal

import mlflow
import mlflow.sklearn
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="API Panne machine")

# ===== 1. Configuration : modifiable sans toucher au code =====
# MODEL_URI : un dossier (api/model) ou le registry (models:/panne-model@champion)
mlflow.set_tracking_uri(os.getenv("MLFLOW_TRACKING_URI", "sqlite:///mlflow.db"))
MODEL_URI = os.getenv("MODEL_URI", "api/model")

# ===== 2. Charger le modele une seule fois, au demarrage =====
modele = mlflow.sklearn.load_model(MODEL_URI)
print(f"Modele charge depuis : {MODEL_URI}")


# ===== 3. Donnees attendues, avec des limites realistes =====
class Machine(BaseModel):
    type_machine: Literal["L", "M", "H"]
    temp_air: float = Field(ge=250, le=350, description="Kelvin")
    temp_process: float = Field(ge=250, le=350, description="Kelvin")
    vitesse: float = Field(gt=0, le=5000, description="tr/min")
    couple: float = Field(ge=0, le=200, description="Nm")
    usure: float = Field(ge=0, le=500, description="minutes")


# ===== 4. Routes =====
@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(machine: Machine):
    # Le Pipeline prepare lui-meme les donnees : on envoie les valeurs brutes
    ligne = pd.DataFrame([machine.model_dump()])
    panne = int(modele.predict(ligne)[0])
    return {
        "panne": panne,
        "message": "Risque de panne" if panne == 1 else "Pas de panne prevue",
    }