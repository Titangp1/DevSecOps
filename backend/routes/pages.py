"""API Exercice 3 : routes CatFacts et PokéAPI exposées par le backend Flask."""

from flask import Blueprint, jsonify

from backend.services.http import get_json

bp = Blueprint("pages", __name__, url_prefix="/api")


@bp.get("/catfact")
def catfact():
    """Route dédiée à l'appel de l'API CatFacts."""
    data = get_json("https://catfact.ninja/fact")
    return jsonify({"fact": data["fact"]})


@bp.get("/pokemon/<nom>")
def pokemon(nom: str):
    """Route dédiée à l'appel de PokéAPI : renvoie seulement les infos utiles."""
    p = get_json(f"https://pokeapi.co/api/v2/pokemon/{nom.lower()}")
    return jsonify(
        {
            "id": p["id"],
            "nom": p["name"],
            "types": [t["type"]["name"] for t in p["types"]],
            "sprite": p["sprites"]["front_default"],
            "stats": {s["stat"]["name"]: s["base_stat"] for s in p["stats"]},
        }
    )
