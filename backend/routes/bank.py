"""API Exercice 7 : banque minimaliste (comptes, dépôts, retraits, transferts, historique).

Les montants sont stockés en centimes (entiers) pour éviter les erreurs d'arrondi des floats.
Base de données : fichier JSON (backend/data/banque.json).
"""

import uuid
from datetime import UTC, datetime
from decimal import Decimal, InvalidOperation

from flask import Blueprint, jsonify, request

from backend import storage

bp = Blueprint("bank", __name__, url_prefix="/bank")

MONTANT_MAX = Decimal("1000000")


class ErreurBanque(Exception):
    def __init__(self, message: str, status: int = 400):
        super().__init__(message)
        self.status = status


@bp.errorhandler(ErreurBanque)
def erreur_banque(erreur: ErreurBanque):
    return jsonify({"erreur": str(erreur)}), erreur.status


def _charger() -> dict:
    return storage.lire("banque", {"comptes": {}, "operations": []})


def _maintenant() -> str:
    return datetime.now(UTC).isoformat(timespec="seconds")


def _montant_en_centimes(corps: dict) -> int:
    """Validation : montant numérique, > 0, au plus 2 décimales."""
    brut = corps.get("montant")
    if isinstance(brut, bool) or not isinstance(brut, int | float | str):
        raise ErreurBanque("Champ montant obligatoire")
    try:
        montant = Decimal(str(brut))
    except InvalidOperation as e:
        raise ErreurBanque("Montant invalide") from e
    if not montant.is_finite() or montant <= 0:
        raise ErreurBanque("Le montant doit être strictement positif")
    if montant > MONTANT_MAX:
        raise ErreurBanque("Montant trop élevé")
    if montant != montant.quantize(Decimal("0.01")):
        raise ErreurBanque("Deux décimales maximum")
    return int(montant * 100)


def _compte(banque: dict, compte_id: str) -> dict:
    compte = banque["comptes"].get(compte_id)
    if compte is None:
        raise ErreurBanque("Compte introuvable", 404)
    return compte


def _vue(compte: dict) -> dict:
    return {**compte, "solde": compte["solde"] / 100}


def _operation(banque: dict, type_: str, centimes: int, **details) -> dict:
    op = {
        "id": uuid.uuid4().hex,
        "type": type_,
        "montant": centimes / 100,
        "date": _maintenant(),
        **details,
    }
    banque["operations"].append(op)
    return op


# --- Comptes ---------------------------------------------------------------


@bp.post("/accounts")
def creer_compte():
    corps = request.get_json(silent=True) or {}
    titulaire = str(corps.get("titulaire", "")).strip()
    if not titulaire or len(titulaire) > 100:
        raise ErreurBanque("Champ titulaire obligatoire (100 caractères max)")
    with storage.verrou():
        banque = _charger()
        compte = {
            "id": uuid.uuid4().hex[:12],
            "titulaire": titulaire,
            "solde": 0,
            "cree_le": _maintenant(),
        }
        banque["comptes"][compte["id"]] = compte
        storage.ecrire("banque", banque)
    return jsonify(_vue(compte)), 201


@bp.get("/accounts/<compte_id>")
def afficher_compte(compte_id: str):
    return jsonify(_vue(_compte(_charger(), compte_id)))


@bp.delete("/accounts/<compte_id>")
def supprimer_compte(compte_id: str):
    with storage.verrou():
        banque = _charger()
        compte = _compte(banque, compte_id)
        if compte["solde"] != 0:
            raise ErreurBanque("Vider le compte avant de le supprimer", 409)
        del banque["comptes"][compte_id]
        _operation(banque, "suppression", 0, compte=compte_id)
        storage.ecrire("banque", banque)
    return "", 204


# --- Opérations ------------------------------------------------------------


@bp.post("/accounts/<compte_id>/deposit")
def deposer(compte_id: str):
    centimes = _montant_en_centimes(request.get_json(silent=True) or {})
    with storage.verrou():
        banque = _charger()
        compte = _compte(banque, compte_id)
        compte["solde"] += centimes
        op = _operation(banque, "depot", centimes, compte=compte_id)
        storage.ecrire("banque", banque)
    return jsonify({"compte": _vue(compte), "operation": op}), 201


@bp.post("/accounts/<compte_id>/withdraw")
def retirer(compte_id: str):
    centimes = _montant_en_centimes(request.get_json(silent=True) or {})
    with storage.verrou():
        banque = _charger()
        compte = _compte(banque, compte_id)
        if compte["solde"] - centimes < 0:
            raise ErreurBanque("Solde insuffisant : le compte ne peut pas être négatif", 409)
        compte["solde"] -= centimes
        op = _operation(banque, "retrait", centimes, compte=compte_id)
        storage.ecrire("banque", banque)
    return jsonify({"compte": _vue(compte), "operation": op}), 201


@bp.post("/transfers")
def transferer():
    corps = request.get_json(silent=True) or {}
    centimes = _montant_en_centimes(corps)
    source_id, dest_id = str(corps.get("source", "")), str(corps.get("destination", ""))
    if source_id == dest_id:
        raise ErreurBanque("Source et destination doivent être différentes")
    with storage.verrou():
        banque = _charger()
        source, destination = _compte(banque, source_id), _compte(banque, dest_id)
        if source["solde"] - centimes < 0:
            raise ErreurBanque("Solde insuffisant : le compte ne peut pas être négatif", 409)
        source["solde"] -= centimes
        destination["solde"] += centimes
        op = _operation(banque, "transfert", centimes, source=source_id, destination=dest_id)
        storage.ecrire("banque", banque)
    return jsonify({"operation": op, "source": _vue(source), "destination": _vue(destination)}), 201


@bp.get("/accounts/<compte_id>/history")
def historique(compte_id: str):
    banque = _charger()
    _compte(banque, compte_id)
    ops = [
        op
        for op in banque["operations"]
        if compte_id in (op.get("compte"), op.get("source"), op.get("destination"))
    ]
    return jsonify(ops)
