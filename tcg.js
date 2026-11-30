// API Exercice 5 : PokeTCG API (cartes Pokémon)
// Appel GET des cartes, filtres (type, rareté, HP minimum), recherche textuelle,
// pagination de 20 cartes par page.

const API_TCG = "https://api.pokemontcg.io/v2";
const PAR_PAGE = 20;

const formulaire = document.querySelector("#filtres-tcg");
const champNom = document.querySelector("#tcg-nom");
const choixType = document.querySelector("#tcg-type");
const choixRarete = document.querySelector("#tcg-rarete");
const champHp = document.querySelector("#tcg-hp");
const statut = document.querySelector("#tcg-statut");
const zoneCartes = document.querySelector("#tcg-cartes");
const boutonPrecedent = document.querySelector("#tcg-precedent");
const boutonSuivant = document.querySelector("#tcg-suivant");
const numeroPage = document.querySelector("#tcg-page");

let page = 1;

// L'API PokeTCG renvoie souvent des erreurs 5xx (environ 1 appel sur 2) : on réessaie jusqu'à 6 fois.
async function getJSON(url, essais = 6) {
  for (let i = 1; i <= essais; i++) {
    try {
      const reponse = await fetch(url);
      if (reponse.ok) {
        return await reponse.json();
      }
      if (reponse.status < 500 && reponse.status !== 429) {
        throw new Error("Erreur HTTP " + reponse.status);
      }
    } catch (erreur) {
      if (i === essais) throw erreur;
    }
    await new Promise((r) => setTimeout(r, 400 * i));
  }
  throw new Error("L'API ne répond pas, réessaie dans un instant");
}

// Les valeurs saisies vont dans la requête : on retire les caractères spéciaux de la syntaxe de recherche.
function nettoyer(texte) {
  return texte.replace(/[^\p{L}\p{N} '-]/gu, "").trim();
}

function construireRequete() {
  const morceaux = [];
  const nom = nettoyer(champNom.value);
  if (nom) morceaux.push(`name:"${nom}*"`);
  if (choixType.value) morceaux.push(`types:"${choixType.value}"`);
  if (choixRarete.value) morceaux.push(`rarity:"${choixRarete.value}"`);
  const hp = parseInt(champHp.value, 10);
  if (!Number.isNaN(hp) && hp > 0) morceaux.push(`hp:[${hp} TO *]`);
  return morceaux.join(" ");
}

async function chercherCartes() {
  statut.textContent = "Chargement...";
  zoneCartes.textContent = "";
  const params = new URLSearchParams({
    page: String(page),
    pageSize: String(PAR_PAGE),
    orderBy: "name",
    select: "id,name,hp,types,rarity,images",
  });
  const q = construireRequete();
  if (q) params.set("q", q);

  try {
    const data = await getJSON(`${API_TCG}/cards?${params}`);
    const nbPages = Math.max(1, Math.ceil(data.totalCount / PAR_PAGE));
    statut.textContent = `${data.totalCount} carte(s) trouvée(s)`;
    numeroPage.textContent = `Page ${page} / ${nbPages}`;
    boutonPrecedent.disabled = page <= 1;
    boutonSuivant.disabled = page >= nbPages;
    data.data.forEach((carte) => zoneCartes.appendChild(creerCarte(carte)));
  } catch (erreur) {
    statut.textContent = "Impossible de charger les cartes : " + erreur.message;
  }
}

function creerCarte(carte) {
  const bloc = document.createElement("article");
  bloc.className = "carte-tcg";

  const img = document.createElement("img");
  img.src = carte.images.small;
  img.alt = "Carte " + carte.name;
  img.loading = "lazy";

  const nom = document.createElement("h3");
  nom.textContent = carte.name;

  const infos = document.createElement("p");
  infos.textContent = `HP : ${carte.hp ?? "–"} · Type : ${(carte.types || ["–"]).join(", ")}`;

  const rarete = document.createElement("p");
  rarete.textContent = carte.rarity ?? "Rareté inconnue";

  bloc.append(img, nom, infos, rarete);
  return bloc;
}

async function remplirListe(url, select) {
  try {
    const data = await getJSON(url);
    data.data.forEach((valeur) => select.appendChild(new Option(valeur, valeur)));
  } catch {
    // Les filtres restent sur "Tous" si la liste n'a pas pu être chargée
  }
}

formulaire.addEventListener("submit", (evenement) => {
  evenement.preventDefault();
  page = 1;
  chercherCartes();
});
boutonPrecedent.addEventListener("click", () => {
  page--;
  chercherCartes();
});
boutonSuivant.addEventListener("click", () => {
  page++;
  chercherCartes();
});

remplirListe(`${API_TCG}/types`, choixType);
remplirListe(`${API_TCG}/rarities`, choixRarete);
chercherCartes();
