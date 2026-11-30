"""Backend Flask du portfolio.

Lancer depuis la racine du dépôt :  python -m backend.app
puis ouvrir http://127.0.0.1:5000
"""

from pathlib import Path

from dotenv import load_dotenv
from flask import Flask, jsonify, send_from_directory

from backend.services.http import ApiError

RACINE_SITE = Path(__file__).resolve().parent.parent


def create_app() -> Flask:
    load_dotenv()
    app = Flask(__name__, static_folder=None)

    from backend.routes import auth, bank, equipe, movies, pages

    app.register_blueprint(pages.bp)
    app.register_blueprint(movies.bp)
    app.register_blueprint(bank.bp)
    app.register_blueprint(auth.bp)
    app.register_blueprint(equipe.bp)

    @app.errorhandler(ApiError)
    def erreur_api(erreur: ApiError):
        return jsonify({"erreur": str(erreur)}), erreur.status

    # Le site statique (index.html, pokedex.html...) est servi par Flask
    @app.get("/")
    def accueil():
        return send_from_directory(RACINE_SITE, "index.html")

    @app.get("/<path:fichier>")
    def fichiers_site(fichier: str):
        return send_from_directory(RACINE_SITE, fichier)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=False)
