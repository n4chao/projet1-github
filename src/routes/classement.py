from flask import Blueprint, jsonify 
from docs.connexion_db import get_connexion
from src.equipe import Equipe

classement_bp = Blueprint('classement', __name__) #initialise le blueprint

@classement_bp.route('/classement', methods=['GET']) #définit la route pour le classement
def get_classement(): #classement 
    classement = Equipe.classement() #appel de la méthode classement de la classe Equipe
    conn = get_connexion() 
    cur = conn.cursor()
    cur.execute(  """
    "SELECT * FROM Equipe ORDER BY score DESC"
    """  )
    lignes = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify([dict(ligne) for ligne in lignes]) 

