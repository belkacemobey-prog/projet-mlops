import mlflow.sklearn
import pandas as pd
from sklearn.metrics import f1_score, recall_score
from sklearn.model_selection import train_test_split


def test_qualite_du_modele():
    """La CI devient rouge si le modele est trop mauvais."""
    df = pd.read_csv("data/machines.csv")
    _, test = train_test_split(
        df, test_size=0.2, random_state=42, stratify=df["panne"])

    modele = mlflow.sklearn.load_model("api/model")
    pred = modele.predict(test.drop(columns="panne"))

    assert recall_score(test["panne"], pred) >= 0.70
    assert f1_score(test["panne"], pred) >= 0.55