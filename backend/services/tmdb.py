"""Client TMDB : lit la clé dans la variable d'environnement TMDB_API_KEY."""

import os

from backend.services.http import ApiError, get_json

BASE = "https://api.themoviedb.org/3"
IMAGE = "https://image.tmdb.org/t/p/w342"


def _cle() -> str:
    cle = os.getenv("TMDB_API_KEY")
    if not cle:
        raise ApiError("TMDB_API_KEY manquante (voir .env.example)", 500)
    return cle


def _get(chemin: str, **params) -> dict:
    params.update(api_key=_cle(), language="fr-FR")
    return get_json(f"{BASE}{chemin}", params=params)


def resume_film(f: dict) -> dict:
    return {
        "id": f["id"],
        "titre": f.get("title"),
        "date": f.get("release_date"),
        "synopsis": f.get("overview"),
        "image": f"{IMAGE}{f['poster_path']}" if f.get("poster_path") else None,
    }


def rechercher(q: str, page: int, par_page: int) -> dict:
    """TMDB renvoie toujours 20 films par page : on regroupe ou découpe pour
    proposer 10, 20 ou 100 films par page."""
    debut = (page - 1) * par_page
    premiere_page_tmdb = debut // 20 + 1
    films, total, page_tmdb = [], 0, premiere_page_tmdb
    while len(films) < (debut % 20) + par_page:
        data = _get("/search/movie", query=q, page=page_tmdb)
        total = data["total_results"]
        films += data["results"]
        if page_tmdb >= data["total_pages"]:
            break
        page_tmdb += 1
    decalage = debut % 20
    films = films[decalage : decalage + par_page]
    return {
        "page": page,
        "par_page": par_page,
        "total": total,
        "pages": max(1, -(-total // par_page)),
        "films": [resume_film(f) for f in films],
    }


def details(film_id: int) -> dict:
    return resume_film(_get(f"/movie/{film_id}"))
