import mlflow
import mlflow.sklearn
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier

# ===== 1. Donnees : meme decoupage que dans le notebook =====
NUM = ["temp_air", "temp_process", "vitesse", "couple", "usure"]
CAT = ["type_machine"]
df = pd.read_csv("data/machines.csv")
X_train, X_test, y_train, y_test = train_test_split(
    df[CAT + NUM], df["panne"],
    test_size=0.2, random_state=42, stratify=df["panne"])


# ===== 2. Lancer UN essai et l'enregistrer dans MLflow =====
def lancer_essai(nom, classifieur, params):
    modele = Pipeline([
        ("preparation", ColumnTransformer([
            ("num", StandardScaler(), NUM),
            ("cat", OneHotEncoder(handle_unknown="ignore"), CAT),
        ])),
        ("classifieur", classifieur),
    ])
    with mlflow.start_run(run_name=nom):
        f1_cv = cross_val_score(modele, X_train, y_train, cv=5, scoring="f1").mean()
        modele.fit(X_train, y_train)
        pred = modele.predict(X_test)

        # Parametres : les reglages de l'essai
        mlflow.log_param("modele", type(classifieur).__name__)
        mlflow.log_params(params)

        # Metriques : les resultats de l'essai
        mlflow.log_metrics({
            "f1_cv": f1_cv,
            "accuracy": accuracy_score(y_test, pred),
            "precision": precision_score(y_test, pred, zero_division=0),
            "recall": recall_score(y_test, pred),
            "f1": f1_score(y_test, pred),
        })

        # Le modele lui-meme
        mlflow.sklearn.log_model(modele, name="model",
                                 serialization_format="cloudpickle")
    print(f"{nom} -> f1_cv : {f1_cv:.3f} | recall : {recall_score(y_test, pred):.3f}"
          f" | f1 : {f1_score(y_test, pred):.3f}")


# ===== 3. Programme principal =====
mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("panne-machine")

# Essai 1 : regression logistique
params = {"class_weight": "balanced", "max_iter": 1000}
lancer_essai("essai-1", LogisticRegression(**params), params)

# Essai 2 : Random Forest
params = {"n_estimators": 200, "max_depth": 12, "min_samples_leaf": 2,
          "class_weight": "balanced", "random_state": 42}
lancer_essai("essai-2", RandomForestClassifier(**params), params)