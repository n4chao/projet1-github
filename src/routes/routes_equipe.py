from flask import Blueprint, jsonify, request
from equipe import Equipe
from joueur import Joueur
equipe_bp = Blueprint("equipe", __name__) #initialise le blueprint
#Conseil, ajoutez vos routes consernant les équipes dans ce fichier, en utilisant le même blueprint
@equipe_bp.route("/equipes", methods=["GET"])
def get_equipes():
    resultat = Equipe.lister_equipe()
    return jsonify(
        [
            {
                "id_equipe": id_equipe,
                "nom_equipe": equipe.nom_equipe,
                "score": equipe.score,
                "buts_pour": equipe.buts_pour,
                "buts_contre": equipe.buts_contre
            }
            for id_equipe, equipe in resultat.items()
        ]
    ), 200

@equipe_bp.route("/equipes/<int:equipe_id>", methods=["GET"])
def get_by_id(equipe_id):
    equipe = Equipe.obtenir_par_id(equipe_id)
    if equipe is None:
        return jsonify({"erreur": "Équipe introuvable"}), 404

    joueurs = Joueur.lister_par_equipe(equipe_id)
    return jsonify({
        "id_equipe": equipe_id,
        "nom_equipe": equipe.nom_equipe,
        "score": equipe.score,
        "buts_pour": equipe.buts_pour,
        "buts_contre": equipe.buts_contre,
        "joueurs": [
            {
                "nom": j.nom,
                "prenom": j.prenom,
                "age": j.age,
                "numero": j.numero,
                "nb_but": j.nb_but
            }
            for j in joueurs
        ]
    }), 200

from src.equipe import Equipe
equipe_bp = Blueprint("equipe", __name__) #initialise le blueprint
#Conseil, ajoutez vos routes consernant les équipes dans ce fichier, en utilisant le même blueprint
@equipe_bp.route("/equipe/creer", methods=["POST"]) #route pour poster une équipe. Si vous voulez faire une route pour lister les equipes, vous pourriez faire: "/equipe/lister"
def creer_equipe():
    donnees = request.get_json()
    if  not donnees:
        return jsonify({"erreur": "Aucune donnée reçue"}), 400
    if not donnees["nom_equipe"]: #permet de vérifier si le nom de l'éqipe est vide. Les autres valeurs ne sont pas obligées d'être mentionnées, j'ai mis les valeurs par défaut à 0 pour pouvoir créer un objet sans les préciser obligatoirement.
        return jsonify({"erreur": "Le nom de l'équipe ne doit pas être vide."}), 400
    equipe=Equipe(donnees["nom_equipe"], donnees["score"], donnees["buts_pour"], donnees["buts_contre"]) # création de l'objet. SI vous comprenez, j'ai repris la logique de option.py
    Equipe.creer_equipe(equipe)
    return jsonify({
        "nom": equipe.nom_equipe,
        "score": equipe.score,
        "buts_pour": equipe.buts_pour,
        "buts_contre": equipe.buts_contre
    })

from flask import Blueprint, jsonify, request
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

