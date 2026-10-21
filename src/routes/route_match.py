from flask import Blueprint, jsonify, request
from match import Match
match_bp = Blueprint("route_match", __name__)

@match_bp.route("/match", methods=["POST"])
def creer_match():
    data = request.get_json()
    if not data:
        return jsonify({"erreur": "Aucune donnée reçue"}), 400
    if not all(key in data for key in ["id_equipe1", "id_equipe2", "score_equipe1", "score_equipe2", "match_termine"]): #cette ligne vérfie s,Il y a des lignes manquante et, si oui, renvoie une erreur à l'utilisateur.
        return jsonify({"erreur": "Certaines données sont manquantes"}), 400
    match = Match(
        id_equipe1=data["id_equipe1"],
        id_equipe2=data["id_equipe2"],
        score_equipe1=data["score_equipe1"],
        score_equipe2=data["score_equipe2"],
        match_termine=data["match_termine"]
    )
    Match.creer_match(match)
    if data["match_termine"]:
        match.resultat_match()
    else:
        print("Le match n'est pas terminé, impossible de déterminer le résultat")
    return jsonify({"message": "Match créé avec succès"}), 201