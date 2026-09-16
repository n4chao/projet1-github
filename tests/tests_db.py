from docs.connexion_db import get_connexion 

conn = get_connexion()
conn.execute("PRAGMA foreign_keys = ON")
cur = conn.cursor()

# Insérer


cur.execute("""
    INSERT INTO Equipe (id_equipe, nom_equipe, buts_pour, buts_contre, score)
    VALUES (?, ?, ?, ?)
""", (10, 5, 15, 25)
); 
cur.execute("""
    INSERT INTO Equipe (id_equipe, nom_equipe, buts_pour, buts_contre, score)
    VALUES (?, ?, ?, ?)
""", (11, 6, 1,23)
); 


equipe2_id = cur.lastrowid
print(f"Équipe créée avec id : {equipe2_id}")

cur.execute("""
    INSERT INTO Joueur (nom, prenom, age, num_jersey, nombre_buts, id_equipe)
    VALUES (?, ?, ?)
""", ("Smith", "John", 30))



john_id = cur.lastrowid
print(f"Joueur créé avec id : {john_id}")


cur.execute("""
    INSERT INTO Match (id_match, score_equipe1, id_equipe2, match_termine)
    VALUES (?, ?, ?)
""", (1, 2, 1))



match2_id = cur.lastrowid
print(f"Match créé avec id : {match2_id}")

conn.commit()
cur.close()
conn.close()
