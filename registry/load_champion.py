import mlflow
import pandas as pd

mlflow.set_tracking_uri("sqlite:///mlflow.db")

# Charger le modele par son alias : pas besoin de connaitre la version ni le run
modele = mlflow.sklearn.load_model("models:/panne-model@champion")
print("Modele charge :", type(modele.named_steps["classifieur"]).__name__)

# Une machine tres sollicitee : vitesse faible, couple eleve, outil use
machine = pd.DataFrame([{
    "type_machine": "L", "temp_air": 302.0, "temp_process": 311.0,
    "vitesse": 1300, "couple": 62.0, "usure": 210}])
print("Prediction :", "PANNE" if modele.predict(machine)[0] == 1 else "pas de panne")