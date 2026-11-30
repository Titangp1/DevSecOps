"""API Exercice 6 : TMDB (recherche paginée, détails, favoris en JSON local)."""

from flask import Blueprint, jsonify, request

from backend import storage
from backend.services import tmdb

bp = Blueprint("movies", __name__)

PAR_PAGE_AUTORISES = (10, 20, 100)


@bp.get("/movies/search")
def rechercher():
    q = request.args.get("q", "").strip()
    if not q:
        return jsonify({"erreur": "Paramètre q obligatoire"}), 400
    page = request.args.get("page", 1, type=int)
    par_page = request.args.get("par_page", 20, type=int)
    if page < 1 or par_page not in PAR_PAGE_AUTORISES:
        return jsonify({"erreur": "page >= 1 et par_page parmi 10, 20, 100"}), 400
    return jsonify(tmdb.rechercher(q, page, par_page))


@bp.get("/movies/<int:film_id>")
def details(film_id: int):
    return jsonify(tmdb.details(film_id))


@bp.get("/favorites")
def lister_favoris():
    return jsonify(storage.lire("favoris", []))


@bp.post("/favorites")
def ajouter_favori():
    corps = request.get_json(silent=True) or {}
    film_id = corps.get("id")
    if not isinstance(film_id, int):
        return jsonify({"erreur": "Champ id (entier) obligatoire"}), 400
    with storage.verrou():
        favoris = storage.lire("favoris", [])
        if any(f["id"] == film_id for f in favoris):
            return jsonify({"erreur": "Film déjà dans les favoris"}), 409
        film = tmdb.details(film_id)
        favoris.append(film)
        storage.ecrire("favoris", favoris)
    return jsonify(film), 201
