from flask import Blueprint, jsonify, request
from equipe import Equipe
from joueur import Joueur
equipe_bp = Blueprint("equipe", __name__) #initialise le blueprint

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
            for id_equipe, equipe in resultat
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
    
@equipe_bp.route("/equipes/<int:equipe_id>/joueurs", methods=["GET"])
def get_joueurs_equipe(equipe_id):
    equipe = Equipe.obtenir_par_id(equipe_id)
    if equipe is None:
        return jsonify({"erreur": "Équipe introuvable"}), 404

    joueurs = Joueur.lister_par_equipe(equipe_id)
    return jsonify([
        {
            "nom": j.nom,
            "prenom": j.prenom,
            "age": j.age,
            "numero": j.numero,
            "nb_but": j.nb_but
        }
        for j in joueurs
    ]), 200

@equipe_bp.route("/equipe/creer", methods=["POST"])
def creer_equipe():
    donnees = request.get_json()
    if not donnees:
        return jsonify({"erreur": "Aucune donnée reçue"}), 400
    if not donnees["nom_equipe"]:
        return jsonify({"erreur": "Le nom de l'équipe ne doit pas être vide."}), 400
    equipe = Equipe(donnees["nom_equipe"], donnees["score"], donnees["buts_pour"], donnees["buts_contre"])
    Equipe.ajouter_equipe(equipe)
    return jsonify({
        "nom": equipe.nom_equipe,
        "score": equipe.score,
        "buts_pour": equipe.buts_pour,
        "buts_contre": equipe.buts_contre
    })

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