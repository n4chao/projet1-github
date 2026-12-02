from docs.connexion_db import get_connexion, est_postgresql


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

        if est_postgresql():
            cur.execute("SELECT * FROM Equipe WHERE id_equipe = %s", (id_equipe,))
        else:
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
        """)  # trier les lignes par score
        row = cur.fetchall()
        cur.close()
        conn.close()

        # Faire en sorte que si deux équipes ont le même score, elles soient classées par le nombre de buts pour, puis par le nombre de buts contre.
        for i in range(len(row)):
            for j in range(i + 1, len(row)):
                if row[i]["score"] == row[j]["score"]:
                    if row[i]["buts_pour"] < row[j]["buts_pour"]:
                        row[i], row[j] = row[j], row[i]
                    elif row[i]["buts_pour"] == row[j]["buts_pour"]:
                        if row[i]["buts_contre"] > row[j]["buts_contre"]:
                            row[i], row[j] = row[j], row[i]
            return row

    # méthode pour augmenter les stats d'une équipe, c'est-à-dire le les matchs joués, le score, les buts pour et les buts contre. La mtéhode prendra deux aguments, la statistique et la valeur, en point, à ajouter.
    @staticmethod
    def augmenter_statistique(id_equipe: int, statistique: str, valeur: int):
        conn = get_connexion()
        cur = conn.cursor()
        if statistiques=="match_joues":
            if est_postgresql():
                cur.execute(
                    "UPDATE equipe SET matchs_joues = matchs_joues + %s WHERE id_equipe = %s",
                    (valeur, id_equipe)
                )
            else:
                cur.execute(
                    "UPDATE equipe SET matchs_joues = matchs_joues + ? WHERE id_equipe = ?",
                    (valeur, id_equipe)
                )
        if statistique == "score":
            if est_postgresql():
                cur.execute(
                    "UPDATE equipe SET score = score + %s WHERE id_equipe = %s",
                    (valeur, id_equipe)
                )
            else:
                cur.execute(
                    "UPDATE equipe SET score = score + ? WHERE id_equipe = ?",
                    (valeur, id_equipe)
                )
        elif statistique == "buts_pour":
            if est_postgresql():
                cur.execute(
                    "UPDATE equipe SET buts_pour = buts_pour + %s WHERE id_equipe = %s",
                    (valeur, id_equipe)
                )
            else:
                cur.execute(
                    "UPDATE equipe SET buts_pour = buts_pour + ? WHERE id_equipe = ?",
                    (valeur, id_equipe)
                )
        elif statistique == "buts_contre":
            if est_postgresql():
                cur.execute(
                    "UPDATE equipe SET buts_contre = buts_contre + %s WHERE id_equipe = %s",
                    (valeur, id_equipe)
                )
            else:
                cur.execute(
                    "UPDATE equipe SET buts_contre = buts_contre + ? WHERE id_equipe = ?",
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
        if not est_postgresql():
            conn.execute("PRAGMA foreign_keys = ON")
        cur = conn.cursor()

        if est_postgresql():
            cur.execute(
                """
                INSERT INTO equipe (nom_equipe, buts_pour, buts_contre, score)
                VALUES (%s, %s, %s, %s)
                RETURNING id_equipe
                """,
                (
                    equipe.nom_equipe,
                    equipe.buts_pour,
                    equipe.buts_contre,
                    equipe.score
                )
            )
            id_equipe = cur.fetchone()["id_equipe"]
        else:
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

    def __init__(self, nom_equipe: str, matchs_joues: int, score: int, buts_pour: int, buts_contre: int):
        self.nom_equipe = nom_equipe
        self.matchs_joues = matchs_joues
        self.score = score
        self.buts_pour = buts_pour
        self.buts_contre = buts_contre