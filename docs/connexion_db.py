
from dotenv import load_dotenv
import os
import sqlite3
from pathlib import Path

load_dotenv()

# Chemin absolu vers la racine du projet
DOSSIER_PROJET = Path(__file__).resolve().parents[2]

def get_connexion():
    nom_db = os.getenv("DB_NAME", "goalball.db")

    chemin_db = Path(nom_db)

    if not chemin_db.is_absolute():
        chemin_db = DOSSIER_PROJET / chemin_db

    conn = sqlite3.connect(chemin_db)
    conn.row_factory = sqlite3.Row

    return conn
