import mlflow
from mlflow import MlflowClient

NOM = "panne-model"
mlflow.set_tracking_uri("sqlite:///mlflow.db")

# 1. Trouver le meilleur run (F1 de validation croisee le plus haut)
runs = mlflow.search_runs(
    experiment_names=["panne-machine"],
    order_by=["metrics.f1_cv DESC"])
meilleur = runs.iloc[0]
run_id = meilleur["run_id"]
print("Meilleur run :", meilleur["tags.mlflow.runName"], "| id :", run_id[:8])

# 2. Enregistrer son modele dans le registry (cree une nouvelle version)
version = mlflow.register_model(f"runs:/{run_id}/model", NOM).version

# 3. Poser l'alias "champion" sur cette version
MlflowClient().set_registered_model_alias(NOM, "champion", version)
print(f"{NOM} version {version} -> alias champion")