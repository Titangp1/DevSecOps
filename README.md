# DevSecOps – Site de cartes de créatures

Portfolio HTML/CSS/JavaScript + backend Python/Flask, versionné avec Git : labs Git (Labs 1 à 5), partie JavaScript (Exercices 1 à 4) et partie API (Exercices 1 à 8 bis).

**Site en ligne :** https://titangp1.github.io/DevSecOps/

## Structure du projet

| Fichier / dossier | Rôle |
|---|---|
| `index.html` | Accueil : cartes de créatures, liens vers les autres pages, exercices JS 3 et 4 |
| `catfacts.html` | Exercices API 1 et 2 : Cat Facts et PokéAPI |
| `pokedex.html` / `pokedex.js` | Exercice API 2 bis : Pokédex paginé avec fiche détaillée |
| `tcg.html` / `tcg.js` | Exercice API 5 : cartes Pokémon (PokeTCG API) |
| `films.html` / `films.js` | Exercice API 6 : films TMDB (nécessite le backend Flask) |
| `exercice1.js` à `exercice4.js` | Exercices de la partie JavaScript |
| `script.js` | Code des boutons Cat Facts et PokéAPI |
| `styles.css` | Styles de toutes les pages |
| `backend/` | Backend Python/Flask (exercices API 3, 6, 7, 8 et 8 bis) |
| `backend/tests/` | Tests pytest (aucun appel réseau réel : les API sont simulées) |
| `.github/workflows/tests.yml` | CI GitHub Actions : black, ruff et pytest à chaque push |
| `screenshots/` | Captures d'écran des labs Git |

> `site1.html` (cité dans les labs ci-dessous) a été renommé en `index.html` pour être servi par défaut par GitHub Pages.

![Le site](screenshots/01-site.png)

## Lab 1 – Versionner son code

Création du dépôt (`git init`), ajout des fichiers (`git add`) puis premier commit **« Version initiale du site »**.
`git status` affiche ensuite *nothing to commit, working tree clean* : aucune modification non enregistrée.

## Lab 2 – Observer les changements avant de les enregistrer

Deux modifications, deux commits distincts (vérifiées avec `git status` et `git diff`) :
- `Modification du texte dans site1.html`
- `Modification couleur dans styles.css`

Un commit par changement permet de comprendre, relire ou annuler chaque modification séparément.

## Lab 3 – Travailler sur une branche

Branche `feat/ajout-section` (nommage *Conventional Commits*) → commit `feat: ajout d'une nouvelle section sur le site` → fusion dans `main`.
L'amélioration n'apparaît dans `main` qu'au moment de la fusion.

![Branches](screenshots/03-branches.png)

## Lab 4 – Partager le travail avec un camarade

Une branche par personne, chacune sur un fichier différent :
- `feat/titre-site-html` : ajout d'un titre principal dans `site1.html` (PR #1)
- `style/titre-site-css` : mise en forme de ce titre dans `styles.css` (PR #2)

Les deux pull requests ont été fusionnées sans conflit dans `main`.

![Pull requests](screenshots/04-pull-requests.png)

## Lab 5 – Résoudre un conflit

1. `titre-branche-A` → titre « Le site de l'équipe » (PR #3)
2. `titre-branche-B` → titre « Bienvenue sur notre site » (PR #4)
3. Avant la fusion de A, la PR #4 était *mergeable* ; après la fusion de A, GitHub l'indique **en conflit**.
4. Résolution : on garde un mix des deux titres, **« Bienvenue sur le site de l'équipe »**, et on supprime les marqueurs de conflit.

![Résolution du conflit](screenshots/05-resolution-conflit.png)

![PR #4 fusionnée](screenshots/06-pr4-conflit.png)

## Historique final

![Graphe Git](screenshots/02-graphe-git.png)

## Exercice 1 – Cat Facts API

Sur `catfacts.html`, le bouton **Cat Facts** appelle `https://catfact.ninja/fact` avec `fetch` et affiche le fait reçu sous le bouton (message « Chargement... » pendant l'appel, message d'erreur en cas d'échec).

Branche : `feat/cat-facts`, puis `feat/page-cat-facts` (page dédiée + bouton de redirection depuis l'accueil).

## Exercice 2 – PokéAPI

Sur la même page, on saisit le nom (en anglais) ou le numéro d'un Pokémon, puis le bouton **Chercher le Pokémon** appelle `https://pokeapi.co/api/v2/pokemon/<nom>` et affiche :
- son sprite (image fournie par l'API),
- son numéro, son nom et son type,
- ses statistiques (hp, attack, defense, special-attack, special-defense, speed).

Un nom inconnu affiche « Pokémon introuvable ». L'affichage est construit avec `textContent` / `createElement` (pas d'`innerHTML`) pour ne pas injecter de HTML venant de l'API.

Branche : `feat/pokeapi`.

## Lancer le site en local

Ouvrir `index.html` dans un navigateur, ou publier via GitHub Pages (branche `main`, dossier racine). Chaque push sur `main` met le site en ligne à jour en une à deux minutes.

## JavaScript – Exercice 1 : Découvrir JavaScript

Fichier `exercice1.js`, chargé sur `index.html` avec `<script src="exercice1.js" defer>` (`defer` = le script s'exécute une fois le HTML chargé).

La fonction `afficherPokemonPrefere(nom, niveau)` affiche le Pokémon préféré dans la **console du navigateur** (F12 → onglet Console). Le fichier utilise les notions du cours : `console.log()`, `let` / `const`, les types (texte, nombre, booléen, `null`), `if / else if / else` avec `===`, et les fonctions.

Branche : `feat/js-exercice1`.

## JavaScript – Exercice 2 : Manipuler des tableaux et objets

Fichier `exercice2.js`, chargé sur `index.html` avec `<script src="exercice2.js" defer>`.

Cinq Pokémon sont stockés dans un tableau d'objets (`equipePokemon`) et affichés dans la **console du navigateur** (F12 → onglet Console). Le fichier met en pratique les notions du cours :
- les objets `{ }` et les tableaux `[ ]`,
- l'accès aux propriétés d'un objet (`equipePokemon[0].nom`),
- `forEach()` pour parcourir et afficher chaque Pokémon,
- `map()` pour extraire un tableau contenant uniquement les noms,
- `filter()` pour isoler les Pokémon de niveau supérieur ou égal à 25.

Branche : `feat/js-exercice2`.

## JavaScript – Exercice 3 : manipuler la page (DOM)

`exercice3.js`, bloc en bas de l'accueil : le bouton **Afficher mon Pokémon préféré** modifie un paragraphe (`querySelector`, `textContent`, événement `click`), un bouton le réinitialise, et une image apparaît au survol d'un bouton (`mouseover` / `mouseout`).

## JavaScript – Exercice 4 : API et fetch

`exercice4.js` : au clic, récupère le Pokémon préféré sur PokéAPI avec `fetch` + `async/await` et affiche son sprite.

## API – Exercice 2 bis : Pokédex

`pokedex.html` : un bouton charge la liste des Pokémon (24 par page, boutons Précédent/Suivant). Un clic sur un Pokémon affiche sa fiche : image, types, taille, poids et statistiques sous forme de barres.

## API – Exercice 3 : backend Flask

Le dossier `backend/` contient une application Flask qui sert le site et expose des routes :

| Route | Rôle |
|---|---|
| `GET /api/catfact` | Appel de l'API CatFacts |
| `GET /api/pokemon/<nom>` | Appel de PokéAPI (id, nom, types, sprite, stats) |

Les appels externes passent par `backend/services/http.py` : timeout de 10 s et 3 nouvelles tentatives automatiques en cas d'erreur 429/5xx.

### Lancer le backend

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python -m backend.app
```

Remplir `.env` (voir plus bas), puis ouvrir http://127.0.0.1:5000. GitHub Pages ne sert que les fichiers statiques : les pages qui utilisent le backend (`films.html`) ne fonctionnent qu'en local.

### Tests, formatage, linting

```powershell
pytest -q
black backend
ruff check backend
```

Les mêmes vérifications tournent automatiquement sur GitHub (onglet **Actions**) à chaque push.

## API – Exercice 4 : documentation

Ce README.

## API – Exercice 5 : PokeTCG API

`tcg.html` : appel GET des cartes sur `https://api.pokemontcg.io/v2/cards`, filtres par **type**, **rareté** et **HP minimum**, recherche par nom, et pagination de 20 cartes par page (bonus). Chaque carte affiche son image, son nom, ses HP et son type. L'API renvoie parfois des erreurs 502 : le script réessaie automatiquement jusqu'à 6 fois.

## API – Exercice 6 : The Movie Database (TMDB)

| Route | Rôle |
|---|---|
| `GET /movies/search?q=...&page=...&par_page=20` | Recherche paginée (`par_page` : 10, 20 ou 100) |
| `GET /movies/<id>` | Détails d'un film (titre, synopsis, date, image) |
| `POST /favorites` (corps `{"id": 123}`) | Ajoute un film aux favoris (stockage local JSON) |
| `GET /favorites` | Liste des favoris |

Le client TMDB (`backend/services/tmdb.py`) lit la clé avec `os.getenv("TMDB_API_KEY")`. La page `films.html` appelle ces routes : la clé reste sur le serveur et n'apparaît jamais dans le navigateur.

### Obtenir et configurer la clé TMDB

1. Créer un compte sur https://www.themoviedb.org.
2. Aller dans **Paramètres → API** et demander une clé (usage « Developer », personnel/éducatif).
3. Copier la valeur **Clé de l'API (v3 auth)**.
4. La mettre dans le fichier `.env` à la racine : `TMDB_API_KEY=ta_cle`. Ce fichier est dans `.gitignore`, il n'est jamais poussé sur GitHub.
5. Pour GitHub : **Settings → Secrets and variables → Actions → New repository secret**, nom `TMDB_API_KEY`. Les tests n'en ont pas besoin (TMDB est simulé), mais un futur déploiement pourra la lire via `${{ secrets.TMDB_API_KEY }}`.

## API – Exercice 7 : banque / gestionnaire de comptes

Base de données : `backend/data/banque.json`. Les montants sont stockés en centimes (entiers) pour éviter les erreurs d'arrondi.

| Route | Rôle |
|---|---|
| `POST /bank/accounts` (`{"titulaire": "Alice"}`) | Créer un compte |
| `GET /bank/accounts/<id>` | Afficher un compte |
| `DELETE /bank/accounts/<id>` | Supprimer un compte (refusé si le solde n'est pas à 0) |
| `POST /bank/accounts/<id>/deposit` (`{"montant": 50}`) | Déposer |
| `POST /bank/accounts/<id>/withdraw` (`{"montant": 20}`) | Retirer |
| `POST /bank/transfers` (`source`, `destination`, `montant`) | Transfert entre comptes |
| `GET /bank/accounts/<id>/history` | Historique des opérations du compte |

Règles : montant strictement positif, 2 décimales maximum, plafond d'un million ; le solde ne peut jamais devenir négatif (réponse 409).

## API – Exercice 8 : todolist sécurisée (JWT)

| Route | Protégée | Rôle |
|---|---|---|
| `POST /auth/register` | non | Créer un compte (`email`, `nom`, `mot_de_passe`) |
| `POST /auth/login` | non | Connexion, renvoie un JWT |
| `GET` / `PUT` / `DELETE /auth/me` | oui | Lire, modifier, supprimer son profil |
| `GET` / `POST /todos` | oui | Lister / créer ses todos |
| `PUT` / `DELETE /todos/<id>` | oui | Modifier / supprimer un todo |

Les routes protégées attendent l'en-tête `Authorization: Bearer <token>`.

Sécurité :
- mots de passe hachés avec `werkzeug.security`, jamais stockés en clair ;
- JWT signé en HS256 avec `JWT_SECRET` (dans `.env`), expiration après 1 heure, algorithme imposé au décodage ;
- message identique pour un mauvais email ou un mauvais mot de passe ;
- chaque utilisateur ne voit et ne modifie que ses propres todos (vérifié par un test).

## API – Exercice 8 bis : ma propre API, l'analyseur d'équipe Pokémon

**Problème résolu :** quand on compose une équipe, on ne voit pas facilement quels types d'attaque menacent plusieurs Pokémon à la fois.

`GET /api/equipe/analyse?pokemon=gyarados,vaporeon,charizard` (1 à 6 Pokémon) renvoie, pour chaque type d'attaque, les membres faibles (dégâts x2 ou plus) et résistants, puis les **points faibles** de l'équipe : les types qui touchent au moins la moitié de l'équipe sans qu'aucun membre ne résiste. Pour cette équipe : `electric` et `rock`.

Les tables de types viennent de PokéAPI et sont mises en cache en mémoire.
