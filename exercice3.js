// Exercice 3 : Manipuler la page HTML (DOM)
// querySelector, textContent, événements click / mouseover

const monInfo = document.querySelector("#info");
const monBouton = document.querySelector("#btn-prefere");
const monReset = document.querySelector("#btn-reset");
const texteDeDepart = monInfo.textContent;

monBouton.addEventListener("click", () => {
  console.log("Clic !");
  monInfo.textContent = "Mon Pokémon préféré : Pikachu, niveau 25 !";
});

// Équivalent avec une fonction nommée
function reinitialiser() {
  monInfo.textContent = texteDeDepart;
}
monReset.addEventListener("click", reinitialiser);

// Image qui apparaît au survol d'un bouton
const boutonSurvol = document.querySelector("#btn-survol");
const imageSurvol = document.querySelector("#image-survol");

boutonSurvol.addEventListener("mouseover", () => {
  imageSurvol.hidden = false;
});
boutonSurvol.addEventListener("mouseout", () => {
  imageSurvol.hidden = true;
});
