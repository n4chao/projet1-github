const API_URL = "http://localhost:5000"
async function getEquipes() {
    const response = await fetch (`${API_URL}/equipes`)
    return await response.json()
}
export {getEquipes}
