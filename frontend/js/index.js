import { getEquipes } from "./api.js";

async function afficherNombreEquipes() {
	const element = document.getElementById("nb-equipes");
	try {
		const equipes = await getEquipes();
		if (!Array.isArray(equipes)) {
			throw new Error("Réponse inattendue de l'API");
		}
		element.textContent = equipes.length;
	} catch (erreur) {
		console.warn("Impossible de récupérer les équipes :", erreur.message);
		element.textContent = "—";
	}
}

afficherNombreEquipes();