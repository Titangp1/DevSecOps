"""API Exercice 8 bis : ma propre API, l'analyseur d'équipe Pokémon.

Problème résolu : quand on compose une équipe de 6 Pokémon, on ne voit pas facilement
quels types d'attaque mettent plusieurs membres en danger en même temps.

GET /api/equipe/analyse?pokemon=pikachu,onix,gyarados
-> pour chaque type d'attaque, le nombre de membres faibles (x2 ou plus) et résistants,
   puis les points faibles de l'équipe (types qui touchent au moins la moitié de l'équipe).
"""

from functools import lru_cache

from flask import Blueprint, jsonify, request

from backend.services.http import get_json

bp = Blueprint("equipe", __name__, url_prefix="/api/equipe")

POKEAPI = "https://pokeapi.co/api/v2"
TAILLE_MAX = 6


@lru_cache(maxsize=64)
def multiplicateurs_defense(type_defense: str) -> dict[str, float]:
    """Multiplicateur de dégâts subis par ce type, pour chaque type d'attaque."""
    rel = get_json(f"{POKEAPI}/type/{type_defense}")["damage_relations"]
    mult: dict[str, float] = {}
    for cle, valeur in (
        ("double_damage_from", 2.0),
        ("half_damage_from", 0.5),
        ("no_damage_from", 0.0),
    ):
        for t in rel[cle]:
            mult[t["name"]] = valeur
    return mult


@lru_cache(maxsize=256)
def types_du_pokemon(nom: str) -> tuple[str, ...]:
    p = get_json(f"{POKEAPI}/pokemon/{nom}")
    return tuple(t["type"]["name"] for t in p["types"])


def analyser(equipe: dict[str, tuple[str, ...]]) -> dict:
    tous_les_types = set()
    for types in equipe.values():
        for t in types:
            tous_les_types |= set(multiplicateurs_defense(t))

    par_type = {}
    for attaque in sorted(tous_les_types):
        faibles, resistants = [], []
        for nom, types in equipe.items():
            facteur = 1.0
            for t in types:
                facteur *= multiplicateurs_defense(t).get(attaque, 1.0)
            if facteur >= 2:
                faibles.append(nom)
            elif facteur < 1:
                resistants.append(nom)
        par_type[attaque] = {"faibles": faibles, "resistants": resistants}

    seuil = max(2, -(-len(equipe) // 2))  # au moins la moitié de l'équipe (et au moins 2)
    points_faibles = sorted(
        (t for t, v in par_type.items() if len(v["faibles"]) >= seuil and not v["resistants"]),
        key=lambda t: -len(par_type[t]["faibles"]),
    )
    return {"equipe": equipe, "par_type": par_type, "points_faibles": points_faibles}


@bp.get("/analyse")
def analyse():
    noms = [n.strip().lower() for n in request.args.get("pokemon", "").split(",") if n.strip()]
    noms = list(dict.fromkeys(noms))  # retire les doublons en gardant l'ordre
    if not 1 <= len(noms) <= TAILLE_MAX:
        return (
            jsonify({"erreur": f"Donne entre 1 et {TAILLE_MAX} Pokémon séparés par des virgules"}),
            400,
        )
    if any(not n.replace("-", "").isalnum() for n in noms):
        return jsonify({"erreur": "Nom de Pokémon invalide"}), 400
    equipe = {nom: types_du_pokemon(nom) for nom in noms}
    return jsonify(analyser(equipe))
