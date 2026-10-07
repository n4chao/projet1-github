from flask import Blueprint, jsonify, request
from joueur import Joueur

joueur_bp = Blueprint("joueur", __name__)


@joueur_bp.route("/joueur/creer", methods=["POST"])
def creer_joueur():
    donnees = request.get_json()

    if not donnees:
        return jsonify({"erreur": "Aucune donnée reçue"}), 400

    if not donnees["nom"] or not donnees["prenom"]:
        return jsonify({
            "erreur": "Le nom et le prénom du joueur ne doivent pas être vides."
        }), 400

    joueur = Joueur(
        donnees["nom"],
        donnees["prenom"],
        donnees["age"],
        donnees["numero"],
        0,
            donnees["id_equipe"]
    )

    Joueur.ajouter_joueur(joueur)

    return jsonify({
        "nom": joueur.nom,
        "prenom": joueur.prenom,
        "age": joueur.age,
        "numero": joueur.numero,
        "nb_but": joueur.nb_but,
        "id_equipe": joueur.id_equipe
    }), 200


@joueur_bp.route("/joueurs", methods=["GET"])
def get_joueurs():
    resultat = Joueur.lister_joueurs()

    return jsonify([
        {
            "id_joueur": id_joueur,
            "nom": joueur.nom,
            "prenom": joueur.prenom,
            "age": joueur.age,
            "numero": joueur.numero,
            "nb_but": joueur.nb_but,
            "id_equipe": joueur.id_equipe
        }
        for id_joueur, joueur in resultat
    ]), 200