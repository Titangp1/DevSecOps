import pytest


def creer(client, nom="Alice"):
    return client.post("/bank/accounts", json={"titulaire": nom}).json["id"]


def test_creer_afficher_supprimer(client):
    cid = creer(client)
    assert client.get(f"/bank/accounts/{cid}").json["solde"] == 0
    assert client.delete(f"/bank/accounts/{cid}").status_code == 204
    assert client.get(f"/bank/accounts/{cid}").status_code == 404


def test_titulaire_obligatoire(client):
    assert client.post("/bank/accounts", json={}).status_code == 400


def test_depot_retrait(client):
    cid = creer(client)
    client.post(f"/bank/accounts/{cid}/deposit", json={"montant": 100.10})
    r = client.post(f"/bank/accounts/{cid}/withdraw", json={"montant": "0.20"})
    assert r.json["compte"]["solde"] == 99.90


def test_solde_jamais_negatif(client):
    cid = creer(client)
    client.post(f"/bank/accounts/{cid}/deposit", json={"montant": 10})
    r = client.post(f"/bank/accounts/{cid}/withdraw", json={"montant": 10.01})
    assert r.status_code == 409
    assert client.get(f"/bank/accounts/{cid}").json["solde"] == 10


@pytest.mark.parametrize("montant", [0, -5, "abc", None, True, 1.234, "NaN", "Infinity", 10**9])
def test_montants_invalides(client, montant):
    cid = creer(client)
    r = client.post(f"/bank/accounts/{cid}/deposit", json={"montant": montant})
    assert r.status_code == 400


def test_transfert_et_historique(client):
    a, b = creer(client, "A"), creer(client, "B")
    client.post(f"/bank/accounts/{a}/deposit", json={"montant": 50})
    r = client.post("/bank/transfers", json={"source": a, "destination": b, "montant": 20})
    assert r.status_code == 201
    assert r.json["source"]["solde"] == 30
    assert r.json["destination"]["solde"] == 20
    trop = client.post("/bank/transfers", json={"source": a, "destination": b, "montant": 31})
    assert trop.status_code == 409
    soi = client.post("/bank/transfers", json={"source": a, "destination": a, "montant": 1})
    assert soi.status_code == 400
    types = [op["type"] for op in client.get(f"/bank/accounts/{a}/history").json]
    assert types == ["depot", "transfert"]


def test_suppression_refusee_si_solde(client):
    cid = creer(client)
    client.post(f"/bank/accounts/{cid}/deposit", json={"montant": 1})
    assert client.delete(f"/bank/accounts/{cid}").status_code == 409


def test_donnees_dans_un_json(client, tmp_path):
    creer(client)
    assert (tmp_path / "banque.json").exists()
