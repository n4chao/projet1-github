from docs.connexion_db import get_connexion
class Equipe:

    @staticmethod
    def lister_equipe():
        conn = get_connexion()
        cur = conn.cursor()

        cur.execute("SELECT * FROM Equipe")
        rows = cur.fetchall()

        cur.close()
        conn.close()

        return [
            (
                row["id_equipe"],
                Equipe(
                    row["nom_equipe"],
                    row["score"],
                    row["buts_pour"],
                    row["buts_contre"]
                )
            )
            for row in rows
        ]
    @staticmethod
    def obtenir_par_id(id_equipe):
        conn = get_connexion()
        cur = conn.cursor()

        cur.execute("SELECT * FROM Equipe WHERE id_equipe = ?", (id_equipe,))
        row = cur.fetchone()

        cur.close()
        conn.close()

        if row:
            return Equipe(
                row["nom_equipe"],
                row["score"],
                row["buts_pour"],
                row["buts_contre"]
            )
        else:
            return None
    @staticmethod
    def classement():
        conn = get_connexion()
        cur = conn.cursor()
        cur.execute("""
        SELECT * FROM Equipe ORDER BY score DESC 
        """) #trier les lignes par score 
        row = cur.fetchall()
        cur.close()
        conn.close() 


        #Faire en sorte que si deux équipes ont le même score, elles soient classées par le nombre de buts pour, puis par le nombre de buts contre.
        for i in range(len(row)):
            for j in range(i + 1, len(row)):
                if row[i]["score"] == row[j]["score"]:
                    if row[i]["buts_pour"] < row[j]["buts_pour"]:
                        row[i], row[j] = row[j], row[i]
                    elif row[i]["buts_pour"] == row[j]["buts_pour"]:
                        if row[i]["buts_contre"] > row[j]["buts_contre"]:
                            row[i], row[j] = row[j], row[i]
            return row

    @staticmethod
    def ajouter_equipe(equipe):
        conn = get_connexion()
        conn.execute("PRAGMA foreign_keys = ON")
        cur = conn.cursor()

        cur.execute(
            """
            INSERT INTO equipe (nom_equipe, buts_pour, buts_contre, score)
            VALUES (?, ?, ?, ?)
            """,
            (
                equipe.nom_equipe,
                equipe.buts_pour,
                equipe.buts_contre,
                equipe.score
            )
        )

        conn.commit()
        cur.close()
        conn.close()
        #méthode pour augmenter les stats d'une équipe, c'est-à-dire le score, les buts pour et les buts contre. La mtéhode prendra deux aguments, la statistique et la valeur, en point, à ajouter.
    @staticmethod
    def augmenter_statistique(id_equipe: int, statistique: str, valeur: int):
        conn = get_connexion()
        cur = conn.cursor()
        if statistique == "score":
            cur.execute(
                "UPDATE equipe SET score = score + ? WHERE id_equipe = ?",
                    (valeur, id_equipe)
                )
        elif statistique == "buts_pour":
                cur.execute("UPDATE equipe SET buts_pour = buts_pour + ? WHERE id_equipe = ?", (valeur, id_equipe))
        elif statistique == "buts_contre":
                cur.execute("UPDATE equipe SET buts_contre = buts_contre + ? WHERE id_equipe = ?",
                        (valeur, id_equipe)
                    )
        else:
                raise ValueError("Statistique invalide. Utilisez 'score', 'buts_pour' ou 'buts_contre'.")
        conn.commit()
        cur.close()
        conn.close()


    
    @staticmethod
    def ajouter_equipe(equipe):
        conn = get_connexion()
        conn.execute("PRAGMA foreign_keys = ON")
        cur = conn.cursor()

        cur.execute(
            """
            INSERT INTO equipe (nom_equipe, buts_pour, buts_contre, score)
            VALUES (?, ?, ?, ?)
            """,
            (
                equipe.nom_equipe,
                equipe.buts_pour,
                equipe.buts_contre,
                equipe.score
            )
        )

        id_equipe = cur.lastrowid

        conn.commit()
        cur.close()
        conn.close()

        return id_equipe


    def __init__(self, nom_equipe: str, score: int, buts_pour: int, buts_contre: int):
        self.nom_equipe = nom_equipe
        self.score = score 
        self.buts_pour = buts_pour
        self.buts_contre = buts_contre