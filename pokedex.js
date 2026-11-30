// API Exercice 2 bis : Pokédex (PokéAPI)
// Bouton -> liste paginée des Pokémon -> clic sur un Pokémon -> fiche avec sprite et statistiques.

const API = "https://pokeapi.co/api/v2";
const PAR_PAGE = 24;
const SPRITE = (id) =>
  `https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/${id}.png`;

const grille = document.querySelector("#grille-pokemon");
const fiche = document.querySelector("#fiche-pokemon");
const boutonCharger = document.querySelector("#btn-charger");
const boutonPrecedent = document.querySelector("#btn-precedent");
const boutonSuivant = document.querySelector("#btn-suivant");
const numeroPage = document.querySelector("#numero-page");

let page = 0;
let total = 0;

async function getJSON(url) {
  const reponse = await fetch(url);
  if (!reponse.ok) {
    throw new Error("Erreur HTTP " + reponse.status);
  }
  return reponse.json();
}

// L'id d'un Pokémon est le dernier nombre de son URL : .../pokemon/25/
function idDepuisUrl(url) {
  return Number(url.split("/").filter(Boolean).pop());
}

async function chargerPage() {
  grille.textContent = "Chargement...";
  try {
    const data = await getJSON(`${API}/pokemon?limit=${PAR_PAGE}&offset=${page * PAR_PAGE}`);
    total = data.count;
    grille.textContent = "";
    for (const p of data.results) {
      grille.appendChild(creerVignette(p.name, idDepuisUrl(p.url)));
    }
    const nbPages = Math.ceil(total / PAR_PAGE);
    numeroPage.textContent = `Page ${page + 1} / ${nbPages}`;
    boutonPrecedent.disabled = page === 0;
    boutonSuivant.disabled = page + 1 >= nbPages;
  } catch (erreur) {
    grille.textContent = "Impossible de charger la liste : " + erreur.message;
  }
}

function creerVignette(nom, id) {
  const bouton = document.createElement("button");
  bouton.type = "button";
  bouton.className = "vignette";

  const img = document.createElement("img");
  img.src = SPRITE(id);
  img.alt = nom;
  img.loading = "lazy";

  const legende = document.createElement("span");
  legende.textContent = `#${id} ${nom}`;

  bouton.append(img, legende);
  bouton.addEventListener("click", () => afficherFiche(nom));
  return bouton;
}

async function afficherFiche(nom) {
  fiche.textContent = "Chargement...";
  try {
    const p = await getJSON(`${API}/pokemon/${encodeURIComponent(nom)}`);
    fiche.textContent = "";

    const titre = document.createElement("h2");
    titre.textContent = `#${p.id} ${p.name}`;

    const img = document.createElement("img");
    img.src = p.sprites.other["official-artwork"].front_default || p.sprites.front_default;
    img.alt = "Image de " + p.name;

    const types = document.createElement("p");
    types.textContent = "Type : " + p.types.map((t) => t.type.name).join(", ");

    const mesures = document.createElement("p");
    mesures.textContent = `Taille : ${p.height / 10} m – Poids : ${p.weight / 10} kg`;

    const stats = document.createElement("div");
    stats.className = "stats";
    for (const s of p.stats) {
      const ligne = document.createElement("div");
      ligne.className = "stat";
      const nomStat = document.createElement("span");
      nomStat.textContent = `${s.stat.name} : ${s.base_stat}`;
      const barre = document.createElement("progress");
      barre.max = 255;
      barre.value = s.base_stat;
      ligne.append(nomStat, barre);
      stats.appendChild(ligne);
    }

    fiche.append(titre, img, types, mesures, stats);
  } catch (erreur) {
    fiche.textContent = "Impossible de charger la fiche : " + erreur.message;
  }
}

boutonCharger.addEventListener("click", () => {
  page = 0;
  chargerPage();
});
boutonPrecedent.addEventListener("click", () => {
  page--;
  chargerPage();
});
boutonSuivant.addEventListener("click", () => {
  page++;
  chargerPage();
});
