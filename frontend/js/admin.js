import {
    get_equipe,
    ajouter_equipe,
    ajouter_joueur,
    ajouter_joueur_equipe,
    ajouter_match
} from "./api.js";

// Charger les équipes dans les listes déroulantes
async function chargerEquipes() {
    const equipes = await get_equipe();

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
}


// Créer une équipe
document.getElementById("form-create-equipe").addEventListener("submit", async (event) => {
    event.preventDefault();

    const nom = document.getElementById("nom-equipe").value;
    const score = Number(document.getElementById("score").value);
    const buts_pour = Number(document.getElementById("but_pour").value);
    const buts_contre = Number(document.getElementById("but_contre").value);

    try {
        await ajouter_equipe({
            nom_equipe: nom,
            score: score,
            buts_pour: buts_pour,
            buts_contre: buts_contre
        });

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
    const num_jersey = Number(document.getElementById("num-jersey").value);

    try {
        // Créer le joueur
        const joueur = await ajouter_joueur({
            nom: nom,
            prenom: prenom,
            age: age,
            numero: num_jersey
        });

        // Récupérer son identifiant
        const id_joueur = joueur.id_joueur;

        // Associer le joueur à son équipe
        await ajouter_joueur_equipe(id_joueur, id_equipe);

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
        await ajouter_match({
            id_equipe1: id_equipe1,
            id_equipe2: id_equipe2,
            score_equipe1: score_equipe1,
            score_equipe2: score_equipe2,
            match_termine: true
        });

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