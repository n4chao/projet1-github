from flask import Blueprint, jsonify
accueil_bp = Blueprint("accueil", __name__) #initialise le blueprint
@accueil_bp.route("/") #définit l'url de la route. Ici, ce sera: http:/3localhost:5000/
def accueil():
    return jsonify({"message": "Bienvenue sur l'API de gestion de la ligue"}) #Ce returne est du json, et marque le texte qui sera envoyé lorsqu'on testera la route.

    """Tests :
    curl http://localhost:5000/

    Dans Postman, créer une requête GET vers http://localhost:5000/ puis
    cliquer sur Send. Réponse attendue :
    {"message": "Bienvenue sur l'API de gestion de la ligue"}
    """