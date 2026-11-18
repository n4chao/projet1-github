
import {
    getEquipes,
    postEquipe,
    postJoueur,
    postMatch
} from "./api.js";

// Charger les équipes dans les listes déroulantes
async function chargerEquipes() {
    try {
        const equipes = await getEquipes();

        const selectJoueur = document.getElementById("select-equipe-joueur");
        const selectDomicile = document.getElementById("equipe-domicile");
        const selectVisiteur = document.getElementById("equipe-visiteur");

        [selectJoueur, selectDomicile, selectVisiteur].forEach(select => {
            select.innerHTML = '<option value="">-- Sélectionner une équipe --</option>';

            equipes.forEach(equipe => {
                const option = document.createElement("option");
                option.value = equipe.id_equipe;
                option.textContent = equipe.nom_equipe;

                select.appendChild(option);
            });
        });

    } catch (erreur) {
        console.error("Erreur lors du chargement des équipes :", erreur);
    }
}


// Créer une équipe
document.getElementById("form-create-equipe").addEventListener("submit", async (event) => {
    event.preventDefault();

    const nom = document.getElementById("nom-equipe").value;
    const score = Number(document.getElementById("score").value);
    const buts_pour = Number(document.getElementById("but_pour").value);
    const buts_contre = Number(document.getElementById("but_contre").value);

    try {
        await postEquipe(nom, score, buts_pour, buts_contre);

        document.getElementById("message-equipe").textContent =
            "Équipe créée avec succès.";

        event.target.reset();

        await chargerEquipes();

    } catch (erreur) {
        document.getElementById("message-equipe").textContent =
            "Erreur lors de la création de l'équipe.";

        console.error(erreur);
    }
});


// Ajouter un joueur
document.getElementById("form-create-joueur").addEventListener("submit", async (event) => {
    event.preventDefault();

    const id_equipe = Number(document.getElementById("select-equipe-joueur").value);
    const nom = document.getElementById("nom-joueur").value;
    const prenom = document.getElementById("prenom-joueur").value;
    const age = Number(document.getElementById("age").value);
    const numero = Number(document.getElementById("num-jersey").value);

    try {
        await postJoueur(nom, prenom, age, numero, id_equipe);

        document.getElementById("message-joueur").textContent =
            "Joueur ajouté avec succès.";

        event.target.reset();

    } catch (erreur) {
        document.getElementById("message-joueur").textContent =
            "Erreur lors de l'ajout du joueur.";

        console.error(erreur);
    }
});


// Enregistrer un match
document.getElementById("form-create-match").addEventListener("submit", async (event) => {
    event.preventDefault();

    const id_equipe1 = Number(document.getElementById("equipe-domicile").value);
    const id_equipe2 = Number(document.getElementById("equipe-visiteur").value);

    const score_equipe1 = Number(document.getElementById("score-domicile").value);
    const score_equipe2 = Number(document.getElementById("score-visiteur").value);

    try {
        await postMatch(
            id_equipe1,
            id_equipe2,
            score_equipe1,
            score_equipe2,
            true
        );

        document.getElementById("message-match").textContent =
            "Match enregistré avec succès.";

        event.target.reset();

    } catch (erreur) {
        document.getElementById("message-match").textContent =
            "Erreur lors de l'enregistrement du match.";

        console.error(erreur);
    }
});


// Charger les équipes au démarrage
chargerEquipes();
