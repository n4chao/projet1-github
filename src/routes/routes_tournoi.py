from flask import Blueprint, jsonify, request
from tournoi import Tournoi
tournoi_bp = Blueprint("tournoi", __name__) #initialise le blueprint
@tournoi_bp.route("/tournois", methods=["GET"])
def get_tournois():
    resultats = Tournoi.get_all()
    return jsonify(resultats), 200
@tournoi_bp.route("/tournois/<int:tournoi_id>", methods=["GET"])
def get_tournoi_by_id(tournoi_id):
    resultat = Tournoi.get_by_id(tournoi_id)
    if resultat is None:
        return jsonify({"erreur": "Tournoi introuvable"}), 404
    return jsonify(resultat), 200
@tournoi_bp.route("/tournois", methods=["POST"])
def creer_tournoi():
    request_data = request.get_json()
    if not request_data or "nom" not in request_data :
            return jsonify({"erreur": "Données invalides"}), 400
    Tournoi.creer_tournoi(request.data["nom"], phase="reguliere")
        