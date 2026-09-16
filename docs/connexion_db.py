#connexion à la base de données
from dotenv import load_dotenv   
import os
import sqlite3

load_dotenv()

def get_connexion():
    nom_db = os.getenv("DB_NAME", "goalball.db") #revue nom
    conn = sqlite3.connect(nom_db) #revue nom 
    conn.row_factory = sqlite3.Row 
    return conn



