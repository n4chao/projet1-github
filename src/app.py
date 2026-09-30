from flask import Flask
from src.routes.accueil import accueil_bp
app = Flask(__name__)#Ce fichier ne sert qu'à lancer l'application Flask et à enregistrer les blueprints.
#importation du blueprint accueil. Il sera accessible via la requête http://127.0.0.1:5000/
#enregistrement du blueprint défini dans le dossier routes/accueil
app.register_blueprint(accueil_bp)
if __name__ == "__main__":
    app.run(debug=True)
