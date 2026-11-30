import pytest

from backend.services import tmdb


def faux_film(i):
    return {
        "id": i,
        "title": f"Film {i}",
        "release_date": "2020-01-01",
        "overview": "...",
        "poster_path": None,
    }


@pytest.fixture
def faux_tmdb(monkeypatch):
    monkeypatch.setenv("TMDB_API_KEY", "cle-de-test")

    def faux_get(chemin, **params):
        if chemin == "/search/movie":
            p = params["page"]
            return {
                "total_results": 45,
                "total_pages": 3,
                "results": [faux_film(i) for i in range((p - 1) * 20, min(p * 20, 45))],
            }
        return faux_film(int(chemin.split("/")[-1]))

    monkeypatch.setattr(tmdb, "_get", faux_get)


def test_recherche_paginee_10(client, faux_tmdb):
    r = client.get("/movies/search?q=star&page=3&par_page=10")
    assert r.status_code == 200
    assert [f["id"] for f in r.json["films"]] == list(range(20, 30))
    assert r.json["pages"] == 5


def test_recherche_100_regroupe_les_pages(client, faux_tmdb):
    r = client.get("/movies/search?q=star&par_page=100")
    assert len(r.json["films"]) == 45


def test_recherche_sans_q(client):
    assert client.get("/movies/search").status_code == 400


def test_par_page_invalide(client):
    assert client.get("/movies/search?q=a&par_page=7").status_code == 400


def test_details(client, faux_tmdb):
    assert client.get("/movies/7").json["titre"] == "Film 7"


def test_favoris(client, faux_tmdb):
    assert client.get("/favorites").json == []
    assert client.post("/favorites", json={"id": 3}).status_code == 201
    assert client.post("/favorites", json={"id": 3}).status_code == 409
    assert client.post("/favorites", json={"id": "x"}).status_code == 400
    assert [f["id"] for f in client.get("/favorites").json] == [3]


def test_cle_manquante(client, monkeypatch):
    monkeypatch.delenv("TMDB_API_KEY", raising=False)
    r = client.get("/movies/1")
    assert r.status_code == 500
    assert "TMDB_API_KEY" in r.json["erreur"]
