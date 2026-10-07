from flask import Flask
from routes.accueil import accueil_bp
from routes.route_match import match_bp
from routes.routes_equipe import equipe_bp
from routes.route_joueur import joueur_bp
from routes.classement import classement_bp

app = Flask(__name__)#Ce fichier ne sert qu'à lancer l'application Flask et à enregistrer les blueprints.
#importation du blueprint accueil. Il sera accessible via la requête http://127.0.0.1:5000/
#enregistrement du blueprint défini dans le dossier routes/accueil
app.register_blueprint(accueil_bp)
app.register_blueprint(match_bp)
app.register_blueprint(equipe_bp)
app.register_blueprint(joueur_bp)
app.register_blueprint(classement_bp)
if __name__ == "__main__":
    app.run(debug=True)
