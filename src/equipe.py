from src.docs.connexion_db import get_connexion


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

    def __init__(self, nom_equipe: str, score: int, buts_pour: int, buts_contre: int):
        self.nom_equipe = nom_equipe
        self.score = score
        self.buts_pour = buts_pour
        self.buts_contre = buts_contre

    # augmenter le score de l'équipe au classement
    def augmenter_score(self, nb_point):
        self.score += nb_point

    # augmenter le nombre de buts pour
    # et le nombre de buts contre
    def augmenter_buts_pour(self, nb_buts):
        self.buts_pour += nb_buts

    def augmenter_buts_contre(self, nb_buts):
        self.buts_contre += nb_buts