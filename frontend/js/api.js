const API_URL = "http://localhost:5000";
/* Les fonctions suivantes servent à interroger l'api. Elles seront toutes exportées, vous devrez les utiliser pour renvoyer, sur les pages html, les infos importantes. Vous n'aurez juste pas à faire les fetch, ce qui vous sauvera du temps.*/
// fonction pour obtenir toutes les équipes. Toutes les fonctions retour du json, l'équivalent des dictionnaires en python. La façon d'obtenir les info-s se fait de la même façon qu'en python, sauf que vous n'utilisez pas les méthode du genre items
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
async function postMatch(
	idEquipe1,
	idEquipe2,
	scoreEquipe1,
	scoreEquipe2,
	matchTermine,
) {
	const response = await fetch(`${API_URL}/match`, {
		method: "POST",
		headers: {
			"Content-Type": "application/json",
		},
		body: JSON.stringify({
			idEquipe1: idEquipe1,
			idEquipe2: idEquipe2,
			scoreEquipe1: scoreEquipe1,
			scoreEquipe2: scoreEquipe2,
			matchTermine: matchTermine,
		}),
	});
	return await response.json();
}


async function postEquipe(nom_equipe, score, buts_pour, buts_contre) {
	const response = await fetch(`${API_URL}/equipe/creer`, {
		method: "POST",
		headers: {
			"Content-Type": "application/json",
		},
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
		headers: {
			"Content-Type": "application/json",
		},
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