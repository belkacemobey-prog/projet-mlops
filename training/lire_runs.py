import mlflow

mlflow.set_tracking_uri("sqlite:///mlflow.db")

# Tous les runs, du meilleur au moins bon selon le F1 de validation croisee
runs = mlflow.search_runs(
    experiment_names=["panne-machine"],
    order_by=["metrics.f1_cv DESC"])

colonnes = ["tags.mlflow.runName", "params.modele", "metrics.f1_cv",
            "metrics.precision", "metrics.recall", "metrics.f1"]
print(runs[colonnes].round(3).to_string(index=False))

meilleur = runs.iloc[0]
print("\nMeilleur run :", meilleur["tags.mlflow.runName"],
      "| id :", meilleur["run_id"][:8])