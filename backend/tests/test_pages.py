from backend.routes import pages


def test_catfact(client, monkeypatch):
    monkeypatch.setattr(pages, "get_json", lambda url: {"fact": "Les chats dorment beaucoup."})
    reponse = client.get("/api/catfact")
    assert reponse.status_code == 200
    assert reponse.json == {"fact": "Les chats dorment beaucoup."}


def test_pokemon(client, monkeypatch):
    faux = {
        "id": 25,
        "name": "pikachu",
        "types": [{"type": {"name": "electric"}}],
        "sprites": {"front_default": "https://exemple/25.png"},
        "stats": [{"stat": {"name": "hp"}, "base_stat": 35}],
    }
    monkeypatch.setattr(pages, "get_json", lambda url: faux)
    reponse = client.get("/api/pokemon/Pikachu")
    assert reponse.json["nom"] == "pikachu"
    assert reponse.json["stats"]["hp"] == 35


def test_site_servi(client):
    assert client.get("/").status_code == 200
