
from flask import Flask
from routes.accueil import accueil_bp
from routes.route_match import match_bp
from routes.routes_equipe import equipe_bp
from routes.route_joueur import joueur_bp
from routes.classement import classement_bp

app = Flask(__name__)

# Autoriser le frontend à communiquer avec Flask
@app.after_request
def ajouter_entetes_cors(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return response


app.register_blueprint(accueil_bp)
app.register_blueprint(match_bp)
app.register_blueprint(equipe_bp)
app.register_blueprint(joueur_bp)
app.register_blueprint(classement_bp)


if __name__ == "__main__":
    app.run(debug=True)
