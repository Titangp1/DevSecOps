// Exercice 2 : Manipuler des tableaux et objets
// Objectif : stocker cinq Pokémon dans un tableau d'objets et les afficher dans la console.

const equipe = [
  { nom: "Pikachu", niveau: 25, type: "Électrik", attaques: ["Éclair", "Vive-Attaque"] },
  { nom: "Bulbizarre", niveau: 12, type: "Plante", attaques: ["Fouet Lianes", "Charge"] },
  { nom: "Salamèche", niveau: 18, type: "Feu", attaques: ["Flammèche", "Griffe"] },
  { nom: "Carapuce", niveau: 15, type: "Eau", attaques: ["Pistolet à O", "Repli"] },
  { nom: "Évoli", niveau: 30, type: "Normal", attaques: ["Coup d'Boule", "Morsure"] },
];

// Accéder à une propriété
console.log("Premier Pokémon :", equipe[0].nom);
console.log("Sa première attaque :", equipe[0].attaques[0]);

// forEach : parcourir le tableau
equipe.forEach((pokemon) => {
  console.log(`${pokemon.nom} (${pokemon.type}) – niveau ${pokemon.niveau}`);
});

// map : créer un nouveau tableau (ici, seulement les noms)
const noms = equipe.map((pokemon) => pokemon.nom);
console.log("Noms de l'équipe :", noms);

// filter : garder seulement les Pokémon de niveau 18 ou plus
const forts = equipe.filter((pokemon) => pokemon.niveau >= 18);
console.log("Pokémon de niveau 18 ou plus :", forts.map((p) => p.nom));

// Tableau complet sous forme de tableau dans la console
console.table(equipe);
