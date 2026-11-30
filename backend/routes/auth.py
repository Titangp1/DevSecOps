"""API Exercice 8 : Todolist sécurisée.

- création de compte et connexion (mots de passe hachés, jamais stockés en clair)
- génération et vérification d'un JWT (HS256, expire après 1 h)
- routes protégées par le token (profil et todos)
- CRUD du profil utilisateur
"""

import os
import re
import uuid
from datetime import UTC, datetime, timedelta
from functools import wraps

import jwt
from flask import Blueprint, g, jsonify, request
from werkzeug.security import check_password_hash, generate_password_hash

from backend import storage

bp = Blueprint("auth", __name__)

DUREE_TOKEN = timedelta(hours=1)
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
# Hash factice : la connexion prend le même temps que l'email existe ou non
HASH_FACTICE = generate_password_hash("mot-de-passe-factice")


def _secret() -> str:
    secret = os.getenv("JWT_SECRET")
    if not secret:
        raise RuntimeError("JWT_SECRET manquant (voir .env.example)")
    return secret


def _erreur(message: str, status: int):
    return jsonify({"erreur": message}), status


def _profil(user: dict) -> dict:
    return {k: user[k] for k in ("id", "email", "nom", "cree_le")}


def _valider_mot_de_passe(mdp) -> str | None:
    if not isinstance(mdp, str) or len(mdp) < 8 or len(mdp) > 128:
        return "Mot de passe : 8 à 128 caractères"
    return None


def creer_token(user_id: str) -> str:
    maintenant = datetime.now(UTC)
    charge = {"sub": user_id, "iat": maintenant, "exp": maintenant + DUREE_TOKEN}
    return jwt.encode(charge, _secret(), algorithm="HS256")


def token_requis(vue):
    """Décorateur : refuse la requête sans JWT valide dans l'en-tête Authorization."""

    @wraps(vue)
    def protegee(*args, **kwargs):
        entete = request.headers.get("Authorization", "")
        if not entete.startswith("Bearer "):
            return _erreur("Token manquant", 401)
        try:
            charge = jwt.decode(
                entete.removeprefix("Bearer "),
                _secret(),
                algorithms=["HS256"],  # algorithme imposé : refuse "none" et les autres
                options={"require": ["exp", "sub"]},
            )
        except jwt.ExpiredSignatureError:
            return _erreur("Token expiré", 401)
        except jwt.InvalidTokenError:
            return _erreur("Token invalide", 401)
        user = storage.lire("utilisateurs", {}).get(charge["sub"])
        if user is None:
            return _erreur("Utilisateur supprimé", 401)
        g.user = user
        return vue(*args, **kwargs)

    return protegee


# --- Comptes et connexion ---------------------------------------------------


@bp.post("/auth/register")
def inscription():
    corps = request.get_json(silent=True) or {}
    email = str(corps.get("email", "")).strip().lower()
    nom = str(corps.get("nom", "")).strip()
    if not EMAIL_RE.match(email) or len(email) > 254:
        return _erreur("Email invalide", 400)
    if not nom or len(nom) > 100:
        return _erreur("Nom obligatoire (100 caractères max)", 400)
    if probleme := _valider_mot_de_passe(corps.get("mot_de_passe")):
        return _erreur(probleme, 400)
    with storage.verrou():
        users = storage.lire("utilisateurs", {})
        if any(u["email"] == email for u in users.values()):
            return _erreur("Email déjà utilisé", 409)
        user = {
            "id": uuid.uuid4().hex,
            "email": email,
            "nom": nom,
            "mot_de_passe": generate_password_hash(corps["mot_de_passe"]),
            "cree_le": datetime.now(UTC).isoformat(timespec="seconds"),
        }
        users[user["id"]] = user
        storage.ecrire("utilisateurs", users)
    return jsonify(_profil(user)), 201


@bp.post("/auth/login")
def connexion():
    corps = request.get_json(silent=True) or {}
    email = str(corps.get("email", "")).strip().lower()
    mdp = corps.get("mot_de_passe")
    if not isinstance(mdp, str):
        return _erreur("Email ou mot de passe incorrect", 401)
    user = next((u for u in storage.lire("utilisateurs", {}).values() if u["email"] == email), None)
    hash_a_tester = user["mot_de_passe"] if user else HASH_FACTICE
    if not check_password_hash(hash_a_tester, mdp) or user is None:
        return _erreur("Email ou mot de passe incorrect", 401)
    return jsonify({"token": creer_token(user["id"]), "type": "Bearer"})


# --- Profil (CRUD) -----------------------------------------------------------


@bp.get("/auth/me")
@token_requis
def lire_profil():
    return jsonify(_profil(g.user))


@bp.put("/auth/me")
@token_requis
def modifier_profil():
    corps = request.get_json(silent=True) or {}
    with storage.verrou():
        users = storage.lire("utilisateurs", {})
        user = users[g.user["id"]]
        if "nom" in corps:
            nom = str(corps["nom"]).strip()
            if not nom or len(nom) > 100:
                return _erreur("Nom invalide", 400)
            user["nom"] = nom
        if "mot_de_passe" in corps:
            if probleme := _valider_mot_de_passe(corps["mot_de_passe"]):
                return _erreur(probleme, 400)
            user["mot_de_passe"] = generate_password_hash(corps["mot_de_passe"])
        storage.ecrire("utilisateurs", users)
    return jsonify(_profil(user))


@bp.delete("/auth/me")
@token_requis
def supprimer_profil():
    with storage.verrou():
        users = storage.lire("utilisateurs", {})
        users.pop(g.user["id"], None)
        storage.ecrire("utilisateurs", users)
        todos = storage.lire("todos", {})
        todos.pop(g.user["id"], None)
        storage.ecrire("todos", todos)
    return "", 204


# --- Todolist (routes protégées) -------------------------------------------------


def _valider_titre(corps: dict) -> str | None:
    titre = str(corps.get("titre", "")).strip()
    return titre if 0 < len(titre) <= 200 else None


@bp.get("/todos")
@token_requis
def lister_todos():
    return jsonify(storage.lire("todos", {}).get(g.user["id"], []))


@bp.post("/todos")
@token_requis
def creer_todo():
    titre = _valider_titre(request.get_json(silent=True) or {})
    if titre is None:
        return _erreur("Titre obligatoire (200 caractères max)", 400)
    todo = {"id": uuid.uuid4().hex[:12], "titre": titre, "fait": False}
    with storage.verrou():
        todos = storage.lire("todos", {})
        todos.setdefault(g.user["id"], []).append(todo)
        storage.ecrire("todos", todos)
    return jsonify(todo), 201


@bp.put("/todos/<todo_id>")
@token_requis
def modifier_todo(todo_id: str):
    corps = request.get_json(silent=True) or {}
    with storage.verrou():
        todos = storage.lire("todos", {})
        # On ne cherche que dans les todos de l'utilisateur connecté
        todo = next((t for t in todos.get(g.user["id"], []) if t["id"] == todo_id), None)
        if todo is None:
            return _erreur("Todo introuvable", 404)
        if "titre" in corps:
            titre = _valider_titre(corps)
            if titre is None:
                return _erreur("Titre invalide", 400)
            todo["titre"] = titre
        if "fait" in corps:
            if not isinstance(corps["fait"], bool):
                return _erreur("fait doit être true ou false", 400)
            todo["fait"] = corps["fait"]
        storage.ecrire("todos", todos)
    return jsonify(todo)


@bp.delete("/todos/<todo_id>")
@token_requis
def supprimer_todo(todo_id: str):
    with storage.verrou():
        todos = storage.lire("todos", {})
        liste = todos.get(g.user["id"], [])
        restants = [t for t in liste if t["id"] != todo_id]
        if len(restants) == len(liste):
            return _erreur("Todo introuvable", 404)
        todos[g.user["id"]] = restants
        storage.ecrire("todos", todos)
    return "", 204
