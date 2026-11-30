from datetime import UTC, datetime, timedelta

import jwt

COMPTE = {"email": "alice@exemple.fr", "nom": "Alice", "mot_de_passe": "motdepasse123"}


def inscrire_et_connecter(client, compte=COMPTE):
    client.post("/auth/register", json=compte)
    token = client.post("/auth/login", json=compte).json["token"]
    return {"Authorization": f"Bearer {token}"}


def test_inscription_et_validation(client):
    assert client.post("/auth/register", json=COMPTE).status_code == 201
    assert client.post("/auth/register", json=COMPTE).status_code == 409
    assert (
        client.post("/auth/register", json={**COMPTE, "email": "pas-un-email"}).status_code == 400
    )
    court = {**COMPTE, "email": "b@exemple.fr", "mot_de_passe": "court"}
    assert client.post("/auth/register", json=court).status_code == 400


def test_mot_de_passe_hache(client, tmp_path):
    client.post("/auth/register", json=COMPTE)
    assert COMPTE["mot_de_passe"] not in (tmp_path / "utilisateurs.json").read_text("utf-8")


def test_connexion(client):
    client.post("/auth/register", json=COMPTE)
    assert client.post("/auth/login", json=COMPTE).status_code == 200
    faux = {**COMPTE, "mot_de_passe": "mauvais-mdp"}
    assert client.post("/auth/login", json=faux).status_code == 401
    inconnu = {**COMPTE, "email": "x@exemple.fr"}
    assert client.post("/auth/login", json=inconnu).status_code == 401


def test_routes_protegees(client):
    assert client.get("/todos").status_code == 401
    assert client.get("/auth/me", headers={"Authorization": "Bearer nimporte"}).status_code == 401


def test_token_expire_ou_mal_signe(client):
    entetes = inscrire_et_connecter(client)
    user_id = client.get("/auth/me", headers=entetes).json["id"]
    passe = datetime.now(UTC) - timedelta(hours=2)
    expire = jwt.encode(
        {"sub": user_id, "exp": passe},
        "secret-de-test-assez-long-pour-hs256-0123456789",
        algorithm="HS256",
    )
    r = client.get("/auth/me", headers={"Authorization": f"Bearer {expire}"})
    assert r.json["erreur"] == "Token expiré"
    futur = datetime.now(UTC) + timedelta(hours=1)
    pirate = jwt.encode(
        {"sub": user_id, "exp": futur},
        "autre-secret-assez-long-pour-hs256-abcdefghijk",
        algorithm="HS256",
    )
    assert client.get("/auth/me", headers={"Authorization": f"Bearer {pirate}"}).status_code == 401


def test_crud_profil(client):
    entetes = inscrire_et_connecter(client)
    assert client.get("/auth/me", headers=entetes).json["nom"] == "Alice"
    assert client.put("/auth/me", headers=entetes, json={"nom": "Alice B"}).json["nom"] == "Alice B"
    assert client.delete("/auth/me", headers=entetes).status_code == 204
    assert client.get("/auth/me", headers=entetes).status_code == 401


def test_todos(client):
    entetes = inscrire_et_connecter(client)
    todo = client.post("/todos", headers=entetes, json={"titre": "Réviser JWT"}).json
    r = client.put(f"/todos/{todo['id']}", headers=entetes, json={"fait": True})
    assert r.json["fait"] is True
    assert len(client.get("/todos", headers=entetes).json) == 1
    assert client.delete(f"/todos/{todo['id']}", headers=entetes).status_code == 204
    assert client.post("/todos", headers=entetes, json={"titre": ""}).status_code == 400


def test_todos_isoles_entre_utilisateurs(client):
    alice = inscrire_et_connecter(client)
    bob = inscrire_et_connecter(client, {**COMPTE, "email": "bob@exemple.fr", "nom": "Bob"})
    todo = client.post("/todos", headers=alice, json={"titre": "Secret"}).json
    assert client.get("/todos", headers=bob).json == []
    assert client.put(f"/todos/{todo['id']}", headers=bob, json={"fait": True}).status_code == 404
    assert client.delete(f"/todos/{todo['id']}", headers=bob).status_code == 404
