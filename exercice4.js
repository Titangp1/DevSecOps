// Exercice 4 : Comprendre les API et fetch
// Récupérer mon Pokémon préféré depuis PokéAPI (HTTP + JSON, fetch, promesses, async/await)
// et afficher son sprite après un clic.

const POKEMON_PREFERE = "pikachu";

const boutonSprite = document.querySelector("#btn-sprite");
const infoSprite = document.querySelector("#info-sprite");
const imageSprite = document.querySelector("#sprite-prefere");

async function chargerPokemonPrefere() {
  infoSprite.textContent = "Chargement...";
  try {
    // fetch renvoie une promesse : await attend la réponse HTTP
    const reponse = await fetch("https://pokeapi.co/api/v2/pokemon/" + POKEMON_PREFERE);
    if (!reponse.ok) {
      throw new Error("Erreur HTTP " + reponse.status);
    }
    // .json() renvoie aussi une promesse : on attend le JSON décodé
    const pokemon = await reponse.json();
    console.log(pokemon.name, pokemon.types[0].type.name);

    infoSprite.textContent = pokemon.name + " – type " + pokemon.types[0].type.name;
    imageSprite.src = pokemon.sprites.front_default;
    imageSprite.alt = "Sprite de " + pokemon.name;
    imageSprite.hidden = false;
  } catch (erreur) {
    infoSprite.textContent = "Impossible de charger le Pokémon : " + erreur.message;
  }
}

boutonSprite.addEventListener("click", chargerPokemonPrefere);
