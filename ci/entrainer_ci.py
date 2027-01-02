import shutil

import mlflow.sklearn
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import f1_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# 1. Donnees : meme decoupage que dans les essais
NUM = ["temp_air", "temp_process", "vitesse", "couple", "usure"]
CAT = ["type_machine"]
df = pd.read_csv("data/machines.csv")
X_train, X_test, y_train, y_test = train_test_split(
    df[CAT + NUM], df["panne"],
    test_size=0.2, random_state=42, stratify=df["panne"])

# 2. Le modele retenu : Random Forest (essai 2)
modele = Pipeline([
    ("preparation", ColumnTransformer([
        ("num", StandardScaler(), NUM),
        ("cat", OneHotEncoder(handle_unknown="ignore"), CAT),
    ])),
    ("classifieur", RandomForestClassifier(
        n_estimators=200, max_depth=12, min_samples_leaf=2,
        class_weight="balanced", random_state=42)),
])
modele.fit(X_train, y_train)
pred = modele.predict(X_test)
print(f"recall : {recall_score(y_test, pred):.3f} | f1 : {f1_score(y_test, pred):.3f}")

# 3. Enregistrer le modele pour l'API et l'image Docker
shutil.rmtree("api/model", ignore_errors=True)
mlflow.sklearn.save_model(modele, "api/model", serialization_format="cloudpickle")
print("Modele enregistre dans api/model")