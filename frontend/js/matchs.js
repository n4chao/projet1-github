import { getMatchs, getEquipes } from "./api.js";

const CHAMPS = {
	id: "id_match",
	equipe1: "id_equipe1",
	equipe2: "id_equipe2",
	score1: "score_equipe1",
	score2: "score_equipe2",
	termine: "match_termine",
	date: "date_match",
};

function echapper(texte) {
	const div = document.createElement("div");
	div.textContent = texte ?? "";
	return div.innerHTML;
}

function nomEquipe(idEquipe, equipes) {
	const equipe = equipes.find((e) => e.id_equipe === idEquipe);
	return equipe ? equipe.nom_equipe : `Équipe ${idEquipe}`;
}

function formaterDate(valeur) {
	if (!valeur) return "—";
	const date = new Date(valeur);
	return isNaN(date) ? valeur : date.toLocaleDateString("fr-CA");
}

// du plus récent au plus ancien : par date si elle existe, sinon par id
function plusRecentDabord(a, b) {
	const dateA = new Date(a[CHAMPS.date]);
	const dateB = new Date(b[CHAMPS.date]);
	if (!isNaN(dateA) && !isNaN(dateB) && dateA - dateB !== 0) {
		return dateB - dateA;
	}
	return b[CHAMPS.id] - a[CHAMPS.id];
}

async function afficherMatchs() {
	const message = document.getElementById("message-matchs");
	const tableau = document.getElementById("tableau-matchs");
	const corps = document.getElementById("tableMatchs");

	try {
		const [tousLesMatchs, equipes] = await Promise.all([
			getMatchs(),
			getEquipes(),
		]);
		if (!Array.isArray(tousLesMatchs) || !Array.isArray(equipes)) {
			throw new Error("Réponse inattendue de l'API");
		}

		// seulement les matchs joués
		const matchs = tousLesMatchs.filter((m) => m[CHAMPS.termine]);

		if (matchs.length === 0) {
			message.textContent = "Aucun match n'a encore été joué.";
			return;
		}

		matchs.sort(plusRecentDabord);

		corps.innerHTML = matchs
			.map(
				(m) => `
            <tr>
                <td>${echapper(nomEquipe(m[CHAMPS.equipe1], equipes))}</td>
                <td>${echapper(nomEquipe(m[CHAMPS.equipe2], equipes))}</td>
                <td>${echapper(m[CHAMPS.score1])} - ${echapper(m[CHAMPS.score2])}</td>
                <td>${echapper(formaterDate(m[CHAMPS.date]))}</td>
            </tr>`,
			)
			.join("");

		message.textContent = "";
		tableau.hidden = false;
	} catch (erreur) {
		console.warn("Impossible de charger les matchs :", erreur.message);
		message.textContent =
			"Impossible de charger les matchs. Démarrez le serveur";
	}
}

afficherMatchs();