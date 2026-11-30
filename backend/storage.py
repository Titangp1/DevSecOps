"""Petit stockage local en fichiers JSON (dossier backend/data, ou DATA_DIR)."""

import json
import os
import threading
from pathlib import Path

_verrou = threading.Lock()


def _chemin(nom: str) -> Path:
    dossier = Path(os.getenv("DATA_DIR", Path(__file__).parent / "data"))
    dossier.mkdir(parents=True, exist_ok=True)
    return dossier / f"{nom}.json"


def lire(nom: str, defaut):
    chemin = _chemin(nom)
    if not chemin.exists():
        return defaut
    with chemin.open(encoding="utf-8") as f:
        return json.load(f)


def ecrire(nom: str, donnees) -> None:
    chemin = _chemin(nom)
    temporaire = chemin.with_suffix(".tmp")
    with temporaire.open("w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=2)
    temporaire.replace(chemin)  # écriture atomique


def verrou():
    """Verrou à utiliser autour d'une lecture + écriture."""
    return _verrou
