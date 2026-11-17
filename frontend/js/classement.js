import { getClassement } from "./api.js";

async function render() {
	try {
		const donnees = await getClassement();
		const tableau = document.getElementById("tableClassement");

		//génération du html
		tableau.innerHTML = donnees
			.map(
				(equipe) => `
            <tr>
                <td>${equipe.nom_equipe}</td>
                <td>${equipe.score}</td>
                <td>${equipe.buts_pour}</td>
                <td>${equipe.buts_contre}</td>
            </tr>
        `,
			)
			.join("");
	} catch (error) {
		console.error("Erreur lors du chargement du classement :", error);
	}
}

render();
