
export const API_URL = "http://localhost:5000";

// Obtenir toutes les équipes
export async function getEquipes() {
    const response = await fetch(`${API_URL}/equipes`);
    return await response.json();
}

// Obtenir une équipe
export async function getEquipeParId(id) {
    const response = await fetch(`${API_URL}/equipes/${id}`);
    return await response.json();
}

// Obtenir le classement
export async function getClassement() {
    const response = await fetch(`${API_URL}/classement`);
    return await response.json();
}

// Obtenir tous les matchs
export async function getMatchs() {
    const response = await fetch(`${API_URL}/matchs`);
    return await response.json();
}
