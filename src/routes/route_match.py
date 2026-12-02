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
        id_tournoi=data.get("id_tournoi", None),  # Valeur par défaut si id_tournoi n'est pas fourni
        id_equipe1=data["id_equipe1"],
        id_equipe2=data["id_equipe2"],
        score_equipe1=data["score_equipe1"],
        score_equipe2=data["score_equipe2"],
        match_termine=data["match_termine"],
        phase=data.get("phase", "reguliere")  # Valeur par défaut si phase n'est pas fourni
    )
    Match.creer_match(match)
   
    return jsonify({"message": "Match créé avec succès"}), 201

@match_bp.route("/matchs", methods=["GET"])
def get_matchs():
    matchs = Match.lister_matchs()
    return jsonify(matchs), 200

