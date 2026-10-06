from flask import Blueprint, jsonify, request
from docs.connexion_db import get_connexion
from src.equipe import Equipe

equipe_bp = Blueprint("equipe", __name__) #initialise le blueprint
#Conseil, ajoutez vos routes consernant les équipes dans ce fichier, en utilisant le même blueprint
@equipe_bp.route("/equipes/<id>/stats", methods=["GET"])
def get_equipe_stats(id):
    equipe = Equipe.obtenir_par_id(id) 
    if equipe is None:
        return jsonify({"erreur": "Équipe introuvable"}), 404
    return jsonify({
        "id_equipe": id,
        "nom_equipe": equipe.nom_equipe,
        "score": equipe.score,
        "buts_pour": equipe.buts_pour,
        "buts_contre": equipe.buts_contre
    }), 200 
