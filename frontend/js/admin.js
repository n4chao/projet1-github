
import { API_URL } from "./api.js";

// Formulaires
const formEquipe = document.getElementById("form-create-equipe");
const formJoueur = document.getElementById("form-create-joueur");
const formMatch = document.getElementById("form-create-match");

// Listes déroulantes
const selectEquipeJoueur = document.getElementById("select-equipe-joueur");
const selectEquipeDomicile = document.getElementById("equipe-domicile");
const selectEquipeVisiteur = document.getElementById("equipe-visiteur");

// Messages
const messageEquipe = document.getElementById("message-equipe");
const messageJoueur = document.getElementById("message-joueur");
const messageMatch = document.getElementById("message-match");


// Afficher un message
function afficherMessage(element, message, succes = true) {
    element.textContent = message;
    element.style.color = succes ? "green" : "red";
}


// Fonction générale pour communiquer avec Flask
async function requeteAPI(url, options = {}) {
    const response = await fetch(url, {
        ...options,
        cache: "no-store"
    });

    const donnees = await response.json();

    if (!response.ok) {
        throw new Error(
            donnees.erreur || donnees.message || "Une erreur est survenue."
        );
    }

    return donnees;
}


// ger les équipes dans les trois listes

async function chargerEquipes() {
    try {
        const equipes = await requeteAPI(`${API_URL}/equipes`);

        if (!Array.isArray(equipes)) {
            throw new Error("La réponse de l'API n'est pas une liste.");
        }

        const listes = [
            selectEquipeJoueur,
            selectEquipeDomicile,
            selectEquipeVisiteur
        ];

        listes.forEach(liste => {
            liste.replaceChildren();

            const option = document.createElement("option");
            option.value = "";
            option.textContent = "-- Sélectionner une équipe --";

            liste.appendChild(option);

            equipes.forEach(equipe => {
                const option = document.createElement("option");

                option.value = equipe.id_equipe;
                option.textContent = equipe.nom_equipe;

                liste.appendChild(option);
            });
        });

        console.log("Équipes chargées :", equipes);

    } catch (erreur) {
        console.error("Erreur chargement équipes :", erreur);

        afficherMessage(
            messageEquipe,
            "Impossible de charger les équipes : " + erreur.message,
            false
        );
    }
}



// ==========================================
// FORMULAIRE 1 : CRÉER UNE ÉQUIPE
// ==========================================


formEquipe.addEventListener("submit", async (event) => {
    event.preventDefault();

    const nom = document.getElementById("nom-equipe").value.trim();

    if (!nom) {
        afficherMessage(
            messageEquipe,
            "Veuillez entrer un nom d'équipe.",
            false
        );
        return;
    }

    try {
        const donnees = await requeteAPI(`${API_URL}/equipe/creer`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                nom_equipe: nom,
                score: 0,
                buts_pour: 0,
                buts_contre: 0
            })
        });

        formEquipe.reset();

        // Recharger les équipes dans les listes déroulantes
        await chargerEquipes();

        afficherMessage(
            messageEquipe,
            "Équipe créée avec succès !"
        );

    } catch (erreur) {
        console.error("Erreur création équipe :", erreur);

        afficherMessage(
            messageEquipe,
            erreur.message,
            false
        );
    }
});



// ==========================================
// FORMULAIRE 2 : AJOUTER UN JOUEUR
// ==========================================

formJoueur.addEventListener("submit", async (event) => {
    event.preventDefault();

    const equipeId = selectEquipeJoueur.value;
    const nom = document.getElementById("nom-joueur").value.trim();

    if (!equipeId || !nom) {
        afficherMessage(
            messageJoueur,
            "Veuillez sélectionner une équipe et entrer un nom.",
            false
        );
        return;
    }

    try {
        const donnees = await requeteAPI(
            `${API_URL}/equipes/${equipeId}/joueurs`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    nom: nom
                })
            }
        );

        formJoueur.reset();

        afficherMessage(
            messageJoueur,
            donnees.message || "Joueur ajouté avec succès !"
        );

    } catch (erreur) {
        afficherMessage(messageJoueur, erreur.message, false);
    }
});


// ==========================================
// FORMULAIRE 3 : ENREGISTRER UN MATCH
// ==========================================

formMatch.addEventListener("submit", async (event) => {
    event.preventDefault();

    const equipeDomicile = selectEquipeDomicile.value;
    const equipeVisiteur = selectEquipeVisiteur.value;

    const scoreDomicile = document.getElementById("score-domicile").value;
    const scoreVisiteur = document.getElementById("score-visiteur").value;

    if (
        !equipeDomicile ||
        !equipeVisiteur ||
        scoreDomicile === "" ||
        scoreVisiteur === ""
    ) {
        afficherMessage(
            messageMatch,
            "Veuillez remplir tous les champs.",
            false
        );
        return;
    }

    if (equipeDomicile === equipeVisiteur) {
        afficherMessage(
            messageMatch,
            "Une équipe ne peut pas jouer contre elle-même.",
            false
        );
        return;
    }

    try {
        const donnees = await requeteAPI(`${API_URL}/matchs`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                id_equipe1: Number(equipeDomicile),
                id_equipe2: Number(equipeVisiteur),
                score_equipe1: Number(scoreDomicile),
                score_equipe2: Number(scoreVisiteur),
                match_termine: true
            })
        });

        formMatch.reset();

        afficherMessage(
            messageMatch,
            donnees.message || "Match enregistré avec succès !"
        );

    } catch (erreur) {
        afficherMessage(messageMatch, erreur.message, false);
    }
});


// ==========================================
// CHARGEMENT INITIAL
// ==========================================

chargerEquipes();
