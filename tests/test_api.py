import pytest
from fastapi.testclient import TestClient

from api.app import app

client = TestClient(app)  # appelle l'API sans lancer de serveur

# Machine tres sollicitee : vitesse faible, couple eleve, outil use
A_RISQUE = {"type_machine": "L", "temp_air": 302, "temp_process": 311,
            "vitesse": 1300, "couple": 62, "usure": 210}

# Machine en fonctionnement normal, outil neuf
NORMALE = {"type_machine": "M", "temp_air": 298.1, "temp_process": 308.6,
           "vitesse": 1551, "couple": 42.8, "usure": 0}


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_machine_a_risque():
    r = client.post("/predict", json=A_RISQUE)
    assert r.status_code == 200
    assert r.json()["panne"] == 1


def test_machine_normale():
    r = client.post("/predict", json=NORMALE)
    assert r.status_code == 200
    assert r.json()["panne"] == 0


# Le meme test est lance une fois par mauvaise valeur
@pytest.mark.parametrize("champ, valeur", [
    ("type_machine", "Z"),   # type inconnu
    ("usure", -5),           # valeur negative
    ("couple", "abc"),       # texte au lieu d'un nombre
])
def test_donnee_invalide(champ, valeur):
    r = client.post("/predict", json={**A_RISQUE, champ: valeur})
    assert r.status_code == 422


def test_champ_manquant():
    machine = {k: v for k, v in A_RISQUE.items() if k != "vitesse"}
    r = client.post("/predict", json=machine)
    assert r.status_code == 422