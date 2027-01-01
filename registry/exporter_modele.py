import shutil

import mlflow

mlflow.set_tracking_uri("sqlite:///mlflow.db")
modele = mlflow.sklearn.load_model("models:/panne-model@champion")

# save_model refuse un dossier non vide : on supprime l'ancien export
shutil.rmtree("api/model", ignore_errors=True)
mlflow.sklearn.save_model(modele, "api/model", serialization_format="cloudpickle")
print("Champion exporte dans api/model")