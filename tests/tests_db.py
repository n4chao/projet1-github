from docs.connexion_db import get_connexion 

conn = get_connexion()
conn.execute("PRAGMA foreign_keys = ON")
cur = conn.cursor()

# Insérer

cur.execute("""
    INSERT INTO Equipe (nom_equipe, buts_pour, buts_contre, score)
    VALUES (?, ?, ?, ?)
""", ("Équipe 1", 10, 5, 15)
); 
equipe1_id = cur.lastrowid
print(f"Équipe créée avec id : {equipe1_id}")

cur.execute("""
    INSERT INTO Equipe (nom_equipe, buts_pour, buts_contre, score)
    VALUES (?, ?, ?, ?)
""", ("Équipe 2", 11, 6, 23)
); 

equipe2_id = cur.lastrowid
print(f"Équipe créée avec id : {equipe2_id}")

cur.execute("SELECT name FROM sqlite_master WHERE type='table';")
print(cur.fetchall())

cur.execute("""
    INSERT INTO Joueur (nom, prenom, age, num_jersey, nombre_buts)
    VALUES (?, ?, ?, ?, ?)
""", ("Smith", "John", 30, 10, 5));

john_id = cur.lastrowid
print(f"Joueur créé avec id : {john_id}")

cur.execute("""
    INSERT INTO Joueur (nom, prenom, age, num_jersey, nombre_buts)
    VALUES (?, ?, ?, ?, ?)
""", ("Ludo", "Bonhomme", 21, 17, 3));

ludo_id = cur.lastrowid
print(f"Joueur créé avec id : {ludo_id}")


cur.execute("""
    INSERT INTO Match (id_equipe1, id_equipe2, score_equipe1, score_equipe2, match_termine)
    VALUES (?, ?, ?, ?, ?)
""", (1, 2, 1, 1, 1))
match2_id = cur.lastrowid
print(f"Match créé avec id : {match2_id}")

cur.execute("""
    INSERT INTO Match (id_equipe1, id_equipe2, score_equipe1, score_equipe2, match_termine)
    VALUES (?, ?, ?, ?, ?)
""", (1, 2, 2, 1, 1))
match3_id = cur.lastrowid
print(f"Match créé avec id : {match3_id}")

conn.commit()
cur.close()
conn.close()
