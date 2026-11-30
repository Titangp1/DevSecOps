import pytest

from backend.routes import equipe

TABLE = {
    "water": {"electric": 2.0, "grass": 2.0, "fire": 0.5, "water": 0.5},
    "flying": {"electric": 2.0, "ground": 0.0, "grass": 0.5},
    "ground": {"water": 2.0, "grass": 2.0, "electric": 0.0},
}
TYPES = {"gyarados": ("water", "flying"), "vaporeon": ("water",), "onix": ("ground",)}


@pytest.fixture(autouse=True)
def fausse_pokeapi(monkeypatch):
    monkeypatch.setattr(equipe, "multiplicateurs_defense", lambda t: TABLE[t])
    monkeypatch.setattr(equipe, "types_du_pokemon", lambda n: TYPES[n])


def test_point_faible_commun():
    resultat = equipe.analyser({"gyarados": TYPES["gyarados"], "vaporeon": TYPES["vaporeon"]})
    # Gyarados est x4 contre électrik, Vaporeon x2 : point faible commun
    assert resultat["par_type"]["electric"]["faibles"] == ["gyarados", "vaporeon"]
    assert "electric" in resultat["points_faibles"]


def test_resistance_couvre_la_faiblesse():
    resultat = equipe.analyser({"vaporeon": TYPES["vaporeon"], "onix": TYPES["onix"]})
    # Onix ne prend rien de l'électrik : ce n'est pas un point faible de l'équipe
    assert resultat["par_type"]["electric"]["resistants"] == ["onix"]
    assert "electric" not in resultat["points_faibles"]
    assert "grass" in resultat["points_faibles"]


def test_route(client):
    r = client.get("/api/equipe/analyse?pokemon=gyarados, Vaporeon,gyarados")
    assert r.status_code == 200
    assert list(r.json["equipe"]) == ["gyarados", "vaporeon"]


@pytest.mark.parametrize("requete", ["", "a,b,c,d,e,f,g", "pika<script>"])
def test_entrees_refusees(client, requete):
    assert client.get(f"/api/equipe/analyse?pokemon={requete}").status_code == 400
