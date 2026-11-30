<div align="center">

<h1>DevSecOps · Site de cartes de créatures</h1>

<p><b>Mon projet du module « Introduction à la programmation & DevSecOps » (Guardia Cybersecurity School, GCS1).</b><br>
Un petit site web en HTML, CSS et JavaScript, relié à un serveur Python (Flask), versionné avec Git et testé automatiquement.</p>

<p>
<a href="https://titangp1.github.io/DevSecOps/"><img src="https://img.shields.io/badge/Voir_le_site-1d6fd1?style=flat-square&logo=githubpages&logoColor=white" alt="Voir le site"></a>
<img src="https://img.shields.io/badge/HTML_·_CSS_·_JavaScript-1f2937?style=flat-square&logo=javascript&logoColor=white" alt="HTML, CSS, JavaScript">
<img src="https://img.shields.io/badge/Python-Flask-1f2937?style=flat-square&logo=flask&logoColor=white" alt="Python et Flask">
<img src="https://img.shields.io/badge/tests-pytest_·_black_·_ruff-2f6b47?style=flat-square" alt="Tests pytest, black et ruff">
</p>

<sub>Réalisé par <b>Titan_gp1</b></sub>

</div>

![Le site](screenshots/01-site.png)

## Sommaire

- [En bref](#en-bref)
- [Ce que contient le projet](#ce-que-contient-le-projet)
- [Lancer le projet](#lancer-le-projet)
- [Partie 1 · Git (labs 1 à 5)](#partie-1--git-labs-1-à-5)
- [Partie 2 · JavaScript (exercices 1 à 4)](#partie-2--javascript-exercices-1-à-4)
- [Partie 3 · API (exercices 1 à 8 bis)](#partie-3--api-exercices-1-à-8-bis)
- [Organisation du code](#organisation-du-code)

## En bref

- **C'est quoi ?** Un site de « cartes de créatures » (des Pokémon) qui sert de fil rouge pour apprendre à coder : on part d'une page HTML et on ajoute petit à petit du JavaScript, des appels à des services en ligne (API) et un serveur Python.
- **À quoi ça sert ?** C'est un travail d'école : chaque exercice du cours a sa page ou son fichier, et ce README explique ce que fait chacun.
- **Où le voir ?** Les pages simples sont en ligne sur <https://titangp1.github.io/DevSecOps/>. Les pages qui ont besoin du serveur Python (films, banque, todolist) ne marchent qu'en le lançant sur son ordinateur.
- **Ce qu'on y apprend** : Git et GitHub (commits, branches, pull requests, conflits), JavaScript (variables, tableaux, DOM, `fetch`), les API REST, un serveur Flask, la gestion des secrets et les tests automatiques.

## Ce que contient le projet

| Partie | Exercice | Où le voir |
|:--|:--|:--|
| Git | Labs 1 à 5 : commits, branches, pull requests, conflit | [Partie 1](#partie-1--git-labs-1-à-5) et dossier `screenshots/` |
| JavaScript | 1. Découvrir JavaScript | `exercice1.js` (console du navigateur) |
| | 2. Tableaux et objets | `exercice2.js` (console du navigateur) |
| | 3. Manipuler la page (DOM) | `exercice3.js`, bas de l'accueil |
| | 4. API et `fetch` | `exercice4.js`, accueil |
| API | 1. Cat Facts | `catfacts.html` |
| | 2. PokéAPI, 2 bis. Pokédex | `catfacts.html`, `pokedex.html` |
| | 3. Serveur Flask | `backend/` |
| | 4. Documentation | ce README |
| | 5. Cartes Pokémon (PokeTCG) | `tcg.html` |
| | 6. Films (TMDB) | `films.html` + serveur |
| | 7. Banque | routes `/bank/…` du serveur |
| | 8. Todolist sécurisée (JWT) | routes `/auth/…` et `/todos` du serveur |
| | 8 bis. Ma propre API : analyseur d'équipe | route `/api/equipe/analyse` |

## Lancer le projet

**Juste le site** : ouvrir `index.html` dans un navigateur. Chaque push sur `main` met aussi à jour le site en ligne (GitHub Pages) en une à deux minutes.

**Le site avec le serveur Python** (Windows, PowerShell) :

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python -m backend.app
```

Remplir `.env` (clé TMDB et secret JWT, voir les exercices 6 et 8), puis ouvrir <http://127.0.0.1:5000>.

**Vérifier le code** (les mêmes contrôles tournent sur GitHub à chaque push, onglet **Actions**) :

```powershell
pytest -q
black backend
ruff check backend
```

## Partie 1 · Git (labs 1 à 5)

> Les labs parlent de `site1.html` : ce fichier a ensuite été renommé `index.html` pour que GitHub Pages l'affiche par défaut.

**Lab 1 · Versionner son code.** Création du dépôt (`git init`), ajout des fichiers (`git add`) puis premier commit « Version initiale du site ». `git status` affiche ensuite *nothing to commit, working tree clean* : tout est enregistré.

**Lab 2 · Observer les changements avant de les enregistrer.** Deux modifications, deux commits séparés (vérifiés avec `git status` et `git diff`) : « Modification du texte dans site1.html » et « Modification couleur dans styles.css ». Un commit par changement permet de relire ou d'annuler chaque modification séparément.

**Lab 3 · Travailler sur une branche.** Branche `feat/ajout-section` (nommage *Conventional Commits*), commit `feat: ajout d'une nouvelle section sur le site`, puis fusion dans `main`. L'amélioration n'apparaît dans `main` qu'au moment de la fusion.

![Branches](screenshots/03-branches.png)

**Lab 4 · Partager le travail avec un camarade.** Une branche par personne, chacune sur un fichier différent : `feat/titre-site-html` ajoute un titre dans la page (PR #1), `style/titre-site-css` le met en forme (PR #2). Les deux pull requests ont été fusionnées sans conflit.

![Pull requests](screenshots/04-pull-requests.png)

**Lab 5 · Résoudre un conflit.**
1. `titre-branche-A` change le titre en « Le site de l'équipe » (PR #3).
2. `titre-branche-B` le change en « Bienvenue sur notre site » (PR #4).
3. Après la fusion de A, GitHub indique que la PR #4 est **en conflit**.
4. Résolution : on garde un mélange des deux, « Bienvenue sur le site de l'équipe », et on supprime les marqueurs de conflit.

![Résolution du conflit](screenshots/05-resolution-conflit.png)

![PR #4 fusionnée](screenshots/06-pr4-conflit.png)

**Historique final :**

![Graphe Git](screenshots/02-graphe-git.png)

## Partie 2 · JavaScript (exercices 1 à 4)

**Exercice 1 · Découvrir JavaScript** (`exercice1.js`, branche `feat/js-exercice1`). Le script est chargé avec `<script src="exercice1.js" defer>` (`defer` : il s'exécute une fois la page chargée). La fonction `afficherPokemonPrefere(nom, niveau)` affiche le Pokémon préféré dans la **console du navigateur** (F12, onglet Console). Notions : `console.log()`, `let` et `const`, les types (texte, nombre, booléen, `null`), `if / else` avec `===`, les fonctions.

**Exercice 2 · Tableaux et objets** (`exercice2.js`, branche `feat/js-exercice2`). Cinq Pokémon sont rangés dans un tableau d'objets (`equipePokemon`) et affichés dans la console :
- objets `{ }` et tableaux `[ ]`, accès aux propriétés (`equipePokemon[0].nom`) ;
- `forEach()` pour afficher chaque Pokémon ;
- `map()` pour obtenir la liste des noms ;
- `filter()` pour garder ceux de niveau 25 ou plus.

**Exercice 3 · Manipuler la page (DOM)** (`exercice3.js`, bas de l'accueil). Le bouton « Afficher mon Pokémon préféré » modifie un paragraphe (`querySelector`, `textContent`, événement `click`), un autre bouton le remet à zéro, et une image apparaît au survol d'un bouton (`mouseover` et `mouseout`).

**Exercice 4 · API et fetch** (`exercice4.js`). Au clic, le Pokémon préféré est récupéré sur PokéAPI avec `fetch` et `async / await`, puis son image est affichée.

## Partie 3 · API (exercices 1 à 8 bis)

**Exercice 1 · Cat Facts** (`catfacts.html`, branches `feat/cat-facts` puis `feat/page-cat-facts`). Le bouton « Cat Facts » appelle `https://catfact.ninja/fact` et affiche l'anecdote reçue, avec « Chargement… » pendant l'appel et un message en cas d'erreur.

**Exercice 2 · PokéAPI** (`catfacts.html`, branche `feat/pokeapi`). On tape le nom (en anglais) ou le numéro d'un Pokémon ; le bouton appelle `https://pokeapi.co/api/v2/pokemon/<nom>` et affiche son image, son numéro, son nom, son type et ses statistiques. Un nom inconnu affiche « Pokémon introuvable ». L'affichage utilise `textContent` et `createElement` (jamais `innerHTML`) pour ne pas injecter de HTML venant de l'API.

**Exercice 2 bis · Pokédex** (`pokedex.html`). La liste des Pokémon, 24 par page avec Précédent et Suivant ; un clic ouvre la fiche (image, types, taille, poids, statistiques en barres).

**Exercice 3 · Serveur Flask** (`backend/`). Le serveur affiche le site et propose ces routes :

| Route | Rôle |
|---|---|
| `GET /api/catfact` | Appel de l'API Cat Facts |
| `GET /api/pokemon/<nom>` | Appel de PokéAPI (id, nom, types, image, statistiques) |

Les appels externes passent par `backend/services/http.py` : 10 secondes maximum et 3 nouvelles tentatives en cas d'erreur 429 ou 5xx.

**Exercice 4 · Documentation.** Ce README.

**Exercice 5 · Cartes Pokémon** (`tcg.html`). Les cartes de `https://api.pokemontcg.io/v2/cards`, filtrables par **type**, **rareté** et **HP minimum**, avec une recherche par nom et 20 cartes par page. Chaque carte montre son image, son nom, ses HP et son type. L'API renvoie parfois des erreurs 502 : le script réessaie jusqu'à 6 fois.

**Exercice 6 · Films avec The Movie Database** (`films.html` + serveur).

| Route | Rôle |
|---|---|
| `GET /movies/search?q=...&page=...&par_page=20` | Recherche paginée (`par_page` : 10, 20 ou 100) |
| `GET /movies/<id>` | Détails d'un film (titre, synopsis, date, image) |
| `POST /favorites` (corps `{"id": 123}`) | Ajoute un film aux favoris (fichier JSON local) |
| `GET /favorites` | Liste des favoris |

La clé TMDB est lue par le serveur avec `os.getenv("TMDB_API_KEY")` : elle n'apparaît jamais dans le navigateur.

<details>
<summary><b>Obtenir et configurer la clé TMDB</b></summary>
<br>

1. Créer un compte sur <https://www.themoviedb.org>.
2. Aller dans **Paramètres → API** et demander une clé (usage « Developer », personnel ou éducatif).
3. Copier la **Clé de l'API (v3 auth)**.
4. La mettre dans le fichier `.env` à la racine : `TMDB_API_KEY=ta_cle`. Ce fichier est dans `.gitignore`, il n'est jamais envoyé sur GitHub.
5. Sur GitHub : **Settings → Secrets and variables → Actions → New repository secret**, nom `TMDB_API_KEY`. Les tests n'en ont pas besoin (TMDB y est simulé), mais un futur déploiement pourra la lire avec `${{ secrets.TMDB_API_KEY }}`.

</details>

**Exercice 7 · Banque.** Les comptes sont enregistrés dans `backend/data/banque.json`, en centimes (des entiers) pour éviter les erreurs d'arrondi.

| Route | Rôle |
|---|---|
| `POST /bank/accounts` (`{"titulaire": "Alice"}`) | Créer un compte |
| `GET /bank/accounts/<id>` | Afficher un compte |
| `DELETE /bank/accounts/<id>` | Supprimer un compte (refusé si le solde n'est pas à 0) |
| `POST /bank/accounts/<id>/deposit` (`{"montant": 50}`) | Déposer |
| `POST /bank/accounts/<id>/withdraw` (`{"montant": 20}`) | Retirer |
| `POST /bank/transfers` (`source`, `destination`, `montant`) | Virement entre comptes |
| `GET /bank/accounts/<id>/history` | Historique des opérations |

Règles : montant strictement positif, 2 décimales maximum, un million au plus ; le solde ne peut jamais devenir négatif (réponse 409).

**Exercice 8 · Todolist sécurisée (JWT).**

| Route | Connexion requise | Rôle |
|---|---|---|
| `POST /auth/register` | non | Créer un compte (`email`, `nom`, `mot_de_passe`) |
| `POST /auth/login` | non | Se connecter, renvoie un jeton JWT |
| `GET` / `PUT` / `DELETE /auth/me` | oui | Lire, modifier, supprimer son profil |
| `GET` / `POST /todos` | oui | Lister et créer ses tâches |
| `PUT` / `DELETE /todos/<id>` | oui | Modifier et supprimer une tâche |

Les routes protégées attendent l'en-tête `Authorization: Bearer <jeton>`. Sécurité :
- mots de passe hachés avec `werkzeug.security`, jamais stockés en clair ;
- jeton signé en HS256 avec `JWT_SECRET` (dans `.env`), valable 1 heure, algorithme imposé à la lecture ;
- même message pour un mauvais email ou un mauvais mot de passe ;
- chacun ne voit et ne modifie que ses propres tâches (vérifié par un test).

**Exercice 8 bis · Ma propre API : l'analyseur d'équipe Pokémon.** Quand on compose une équipe, on voit mal quels types d'attaque menacent plusieurs Pokémon à la fois. `GET /api/equipe/analyse?pokemon=gyarados,vaporeon,charizard` (1 à 6 Pokémon) renvoie, pour chaque type d'attaque, les membres faibles (dégâts x2 ou plus) et résistants, puis les **points faibles** de l'équipe : les types qui touchent au moins la moitié de l'équipe sans qu'aucun membre ne résiste. Pour cette équipe : `electric` et `rock`. Les tables de types viennent de PokéAPI et sont gardées en mémoire.

## Organisation du code

| Fichier ou dossier | Rôle |
|---|---|
| `index.html` | Accueil : cartes de créatures, liens vers les autres pages, exercices JavaScript 3 et 4 |
| `catfacts.html` | Exercices API 1 et 2 : Cat Facts et PokéAPI |
| `pokedex.html`, `pokedex.js` | Exercice API 2 bis : Pokédex |
| `tcg.html`, `tcg.js` | Exercice API 5 : cartes Pokémon |
| `films.html`, `films.js` | Exercice API 6 : films (avec le serveur) |
| `exercice1.js` à `exercice4.js` | Exercices JavaScript |
| `script.js` | Boutons Cat Facts et PokéAPI |
| `styles.css` | Styles de toutes les pages |
| `backend/` | Serveur Python Flask (exercices API 3, 6, 7, 8 et 8 bis) |
| `backend/tests/` | Tests pytest (les API externes y sont simulées, aucun appel réseau réel) |
| `.github/workflows/tests.yml` | Contrôles automatiques à chaque push : black, ruff et pytest |
| `screenshots/` | Captures des labs Git |
