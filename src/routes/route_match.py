
from flask import Blueprint, jsonify, request
from match import Match
from equipe import Equipe
from docs.connexion_db import get_connexion

match_bp = Blueprint("route_match", __name__)


# ==========================================
# POST : ENREGISTRER UN MATCH
# ==========================================

@match_bp.route("/matchs", methods=["POST"])
@match_bp.route("/match", methods=["POST"])
def creer_match():

    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "erreur": "Aucune donnée reçue."
        }), 400

    # Vérifier les champs obligatoires
    champs = [
        "id_equipe1",
        "id_equipe2",
        "score_equipe1",
        "score_equipe2"
    ]

    if not all(champ in data for champ in champs):
        return jsonify({
            "erreur": "Certaines données sont manquantes."
        }), 400

    # Vérifier les types de données
    try:
        id_equipe1 = int(data["id_equipe1"])
        id_equipe2 = int(data["id_equipe2"])
        score_equipe1 = int(data["score_equipe1"])
        score_equipe2 = int(data["score_equipe2"])

    except (ValueError, TypeError):
        return jsonify({
            "erreur": "Les identifiants et les scores doivent être des nombres entiers."
        }), 400

    # Vérifier que les scores sont positifs
    if score_equipe1 < 0 or score_equipe2 < 0:
        return jsonify({
            "erreur": "Les scores ne peuvent pas être négatifs."
        }), 400

    # Vérifier que les deux équipes sont différentes
    if id_equipe1 == id_equipe2:
        return jsonify({
            "erreur": "Une équipe ne peut pas jouer contre elle-même."
        }), 400

    # Vérifier que les équipes existent
    equipe1 = Equipe.obtenir_par_id(id_equipe1)
    equipe2 = Equipe.obtenir_par_id(id_equipe2)

    if equipe1 is None or equipe2 is None:
        return jsonify({
            "erreur": "Une ou plusieurs équipes n'existent pas."
        }), 404

    # Déterminer si le match est terminé
    match_termine = data.get("match_termine", True)

    if not isinstance(match_termine, bool):
        return jsonify({
            "erreur": "Le statut du match doit être booléen."
        }), 400

    try:
        # Créer le match sans calculer les statistiques immédiatement
        match = Match(
            id_equipe1,
            id_equipe2,
            score_equipe1,
            score_equipe2,
            False
        )

        # Définir le statut avant l'enregistrement
        match.match_termine = match_termine

        # Enregistrer le match dans la base de données
        Match.creer_match(match)

        # Mettre à jour les statistiques une seule fois
        if match_termine:
            match.resultat_match()

        return jsonify({
            "message": "Match enregistré avec succès !"
        }), 201

    except Exception as erreur:
        return jsonify({
            "erreur": f"Erreur lors de l'enregistrement du match : {str(erreur)}"
        }), 500


# ==========================================
# GET : RÉCUPÉRER TOUS LES MATCHS
# ==========================================

@match_bp.route("/matchs", methods=["GET"])
def get_matchs():

    conn = get_connexion()
    cur = conn.cursor()

    try:
        cur.execute("""
            SELECT
                m.id_match,
                m.id_equipe1,
                m.id_equipe2,
                m.score_equipe1,
                m.score_equipe2,
                m.match_termine,
                e1.nom_equipe AS equipe_domicile,
                e2.nom_equipe AS equipe_visiteur

            FROM Match m

            JOIN Equipe e1
                ON m.id_equipe1 = e1.id_equipe

            JOIN Equipe e2
                ON m.id_equipe2 = e2.id_equipe

            ORDER BY m.id_match DESC
        """)

        matchs = cur.fetchall()

        return jsonify([
            {
                "id_match": match["id_match"],
                "id_equipe1": match["id_equipe1"],
                "id_equipe2": match["id_equipe2"],
                "equipe_domicile": match["equipe_domicile"],
                "equipe_visiteur": match["equipe_visiteur"],
                "score_equipe1": match["score_equipe1"],
                "score_equipe2": match["score_equipe2"],
                "match_termine": bool(match["match_termine"])
            }
            for match in matchs
        ]), 200

    except Exception as erreur:
        return jsonify({
            "erreur": f"Impossible de récupérer les matchs : {str(erreur)}"
        }), 500

    finally:
        cur.close()
        conn.close()
