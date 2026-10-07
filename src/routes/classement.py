from flask import Blueprint, jsonify 
from equipe import Equipe

classement_bp = Blueprint('classement', __name__) #initialise le blueprint

@classement_bp.route("/classement", methods=["GET"])
def classement():
    resultat = Equipe.classement()

    return jsonify([
        {
            "id_equipe": row["id_equipe"],
            "nom_equipe": row["nom_equipe"],
            "score": row["score"],
            "buts_pour": row["buts_pour"],
            "buts_contre": row["buts_contre"]
        }
        for row in resultat
    ])