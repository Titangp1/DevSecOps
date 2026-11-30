// API Exercice 6 : TMDB, côté navigateur.
// Appelle les routes du backend Flask (la clé TMDB reste côté serveur, jamais dans le navigateur).

const formulaire = document.querySelector("#recherche-films");
const champQ = document.querySelector("#films-q");
const choixParPage = document.querySelector("#films-par-page");
const statut = document.querySelector("#films-statut");
const liste = document.querySelector("#films-liste");
const boutonPrecedent = document.querySelector("#films-precedent");
const boutonSuivant = document.querySelector("#films-suivant");
const numeroPage = document.querySelector("#films-page");
const boutonFavoris = document.querySelector("#btn-favoris");

let page = 1;

async function appel(url, options) {
  const reponse = await fetch(url, options);
  const data = await reponse.json().catch(() => ({}));
  if (!reponse.ok) {
    throw new Error(data.erreur || "Erreur HTTP " + reponse.status);
  }
  return data;
}

async function rechercher() {
  statut.textContent = "Chargement...";
  liste.textContent = "";
  const params = new URLSearchParams({ q: champQ.value, page, par_page: choixParPage.value });
  try {
    const data = await appel(`/movies/search?${params}`);
    statut.textContent = `${data.total} film(s) trouvé(s)`;
    numeroPage.textContent = `Page ${data.page} / ${data.pages}`;
    boutonPrecedent.disabled = data.page <= 1;
    boutonSuivant.disabled = data.page >= data.pages;
    data.films.forEach((film) => liste.appendChild(creerFilm(film, true)));
  } catch (erreur) {
    statut.textContent = "Erreur : " + erreur.message;
  }
}

function creerFilm(film, avecBouton) {
  const bloc = document.createElement("article");
  bloc.className = "carte-tcg";

  if (film.image) {
    const img = document.createElement("img");
    img.src = film.image;
    img.alt = "Affiche de " + film.titre;
    img.loading = "lazy";
    bloc.appendChild(img);
  }

  const titre = document.createElement("h3");
  titre.textContent = film.titre;
  const date = document.createElement("p");
  date.textContent = film.date || "Date inconnue";
  const synopsis = document.createElement("p");
  synopsis.textContent = film.synopsis || "Pas de synopsis.";
  bloc.append(titre, date, synopsis);

  if (avecBouton) {
    const bouton = document.createElement("button");
    bouton.type = "button";
    bouton.textContent = "Ajouter aux favoris";
    bouton.addEventListener("click", async () => {
      try {
        await appel("/favorites", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ id: film.id }),
        });
        bouton.textContent = "Ajouté ✔";
      } catch (erreur) {
        bouton.textContent = erreur.message;
      }
      bouton.disabled = true;
    });
    bloc.appendChild(bouton);
  }
  return bloc;
}

async function afficherFavoris() {
  liste.textContent = "";
  numeroPage.textContent = "";
  boutonPrecedent.disabled = boutonSuivant.disabled = true;
  try {
    const favoris = await appel("/favorites");
    statut.textContent = `${favoris.length} film(s) en favori`;
    favoris.forEach((film) => liste.appendChild(creerFilm(film, false)));
  } catch (erreur) {
    statut.textContent = "Erreur : " + erreur.message;
  }
}

formulaire.addEventListener("submit", (e) => {
  e.preventDefault();
  page = 1;
  rechercher();
});
boutonPrecedent.addEventListener("click", () => {
  page--;
  rechercher();
});
boutonSuivant.addEventListener("click", () => {
  page++;
  rechercher();
});
boutonFavoris.addEventListener("click", afficherFavoris);
