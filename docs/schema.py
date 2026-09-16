#Connexion .py avec fichier .sql pour que .py lise le .sql et crée la base de données. 
from docs.connexion_db import get_connexion

#construire le path
def creer_tables():
    schema_path = "docs/schema.sql"

    #ouvre le fichier .sql et lit son contenu
    with open(schema_path, "r") as f:
        sql = f.read()

    #exécute le script SQL pour créer la base de données et les tables
    conn = get_connexion()
    conn.executescript(sql)
    
    #valide les changements
    conn.commit() 
    #ferme la connexion à la base de données
    conn.close()

if __name__ == "__main__":
       creer_tables()