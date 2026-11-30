"""Session HTTP partagée avec retries automatiques (erreurs 429 / 5xx, coupures réseau)."""

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

TIMEOUT = 10  # secondes


class ApiError(Exception):
    """Erreur levée quand une API externe ne répond pas correctement."""

    def __init__(self, message: str, status: int = 502):
        super().__init__(message)
        self.status = status


def creer_session() -> requests.Session:
    retry = Retry(
        total=3,
        backoff_factor=0.5,
        status_forcelist=(429, 500, 502, 503, 504),
        allowed_methods=("GET",),
    )
    session = requests.Session()
    session.mount("https://", HTTPAdapter(max_retries=retry))
    return session


session = creer_session()


def get_json(url: str, **kwargs) -> dict:
    """GET + décodage JSON, avec une erreur claire si l'API échoue."""
    try:
        reponse = session.get(url, timeout=TIMEOUT, **kwargs)
    except requests.RequestException as erreur:
        raise ApiError(f"API injoignable : {erreur.__class__.__name__}") from erreur
    if reponse.status_code == 404:
        raise ApiError("Ressource introuvable", 404)
    if not reponse.ok:
        raise ApiError(f"Erreur de l'API ({reponse.status_code})")
    return reponse.json()
