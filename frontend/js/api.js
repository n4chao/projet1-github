const API_URL = "http://localhost:5000";

async function getEquipes() {
    const response = await fetch(`${API_URL}/equipes`);
    return await response.json();
}

async function getEquipeParId(id) {
    const response = await fetch(`${API_URL}/equipes/${id}`);
    if (!response.ok) {
        throw new Error("Équipe introuvable.");
    }
    return await response.json();
}

async function getJoueursParEquipe(id) {
    const response = await fetch(`${API_URL}/equipes/${id}/joueurs`);
    if (!response.ok) {
        throw new Error("Impossible de charger les joueurs de l'équipe.");
    }
    return await response.json();
}

async function getClassement() {
    const response = await fetch(`${API_URL}/classement`);
    return await response.json();
}

async function getMatchs() {
    const response = await fetch(`${API_URL}/matchs`);
    return await response.json();
}

async function postMatch(idEquipe1, idEquipe2, scoreEquipe1, scoreEquipe2, matchTermine) {
    const response = await fetch(`${API_URL}/match`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            id_equipe1: idEquipe1,
            id_equipe2: idEquipe2,
            score_equipe1: scoreEquipe1,
            score_equipe2: scoreEquipe2,
            match_termine: matchTermine,
        }),
    });
    if (!response.ok) {
        throw new Error("Erreur lors de l'enregistrement du match.");
    }
    return await response.json();
}

async function postEquipe(nom_equipe, score, buts_pour, buts_contre) {
    const response = await fetch(`${API_URL}/equipe/creer`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            nom_equipe: nom_equipe,
            score: score,
            buts_pour: buts_pour,
            buts_contre: buts_contre,
        }),
    });
    return await response.json();
}

async function postJoueur(nom, prenom, age, numero, id_equipe) {
    const response = await fetch(`${API_URL}/joueur/creer`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            nom: nom,
            prenom: prenom,
            age: age,
            numero: numero,
            id_equipe: id_equipe,
        }),
    });
    return await response.json();
}

export {
    getEquipes,
    getEquipeParId,
    getJoueursParEquipe,
    getClassement,
    getMatchs,
    postMatch,
    postEquipe,
    postJoueur
};