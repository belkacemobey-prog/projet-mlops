import pandas as pd

# Nom dans le fichier UCI -> nom simple
COLONNES = {
    "Type": "type_machine",
    "Air temperature [K]": "temp_air",
    "Process temperature [K]": "temp_process",
    "Rotational speed [rpm]": "vitesse",
    "Torque [Nm]": "couple",
    "Tool wear [min]": "usure",
    "Machine failure": "panne",
}

# 1. Lire le fichier brut
df = pd.read_csv("data/ai4i2020.csv", encoding="utf-8-sig")

# 2. Garder seulement ces 7 colonnes et les renommer
df = df[list(COLONNES)].rename(columns=COLONNES)

# 3. Controler la qualite : le script s'arrete si une regle est fausse
assert df.isnull().sum().sum() == 0, "Valeurs manquantes"
assert set(df["panne"]) == {0, 1}, "La cible doit valoir 0 ou 1"

# 4. Enregistrer le fichier propre
df.to_csv("data/machines.csv", index=False)
print("Fichier cree :", df.shape)
print(f"Pannes : {df['panne'].sum()} ({df['panne'].mean():.2%})")