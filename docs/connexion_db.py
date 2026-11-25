import os
import sqlite3
from flask import g
from dotenv import load_dotenv

load_dotenv()

# Render injecte DATABASE_URL automatiquement.
# En local, cette variable n'existe pas → on utilise SQLite.
DOSSIER_PROJET = os.getenv("DOSSIER_PROJET")

def est_postgresql():
    """Vrai si l'application tourne avec PostgreSQL (sur Render)."""
    return DOSSIER_PROJET is not None

#  Chemin absolu vers la racine du projet
# DOSSIER_PROJET = Path(__file__).resolve().parents[2]

def obtenir_connexion():
    """Ouvre une nouvelle connexion selon le moteur détecté."""
    if est_postgresql():
        import psycopg2
        return psycopg2.connect(DOSSIER_PROJET / "goalball.db")
    else:
        conn = sqlite3.connect(
            os.path.join(os.path.dirname(__file__), "goalball.db")
        )
        conn.row_factory = sqlite3.Row  # les lignes se comportent comme des dicts
        return conn

def get_db():
    """Connexion réutilisable dans le contexte d'une requête Flask (via g)."""
    if "conn" not in g:
        g.conn = obtenir_connexion()
    return g.conn

    # nom_db = os.getenv("DB_NAME", "goalball.db")
    # chemin_db = Path(nom_db)
    # if not chemin_db.is_absolute():
    #     chemin_db = DOSSIER_PROJET / chemin_db

    # conn = sqlite3.connect(chemin_db)
    # conn.row_factory = sqlite3.Row
    # return conn
