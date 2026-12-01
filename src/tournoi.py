
from docs.connexion_db import get_connexion, est_postgresql


class Tournoi:

    @staticmethod
    def creer(tournoi):
        conn = get_connexion()

        if not est_postgresql():
            conn.execute("PRAGMA foreign_keys = ON")

        cur = conn.cursor()

        if est_postgresql():
            cur.execute(
                """
                INSERT INTO tournoi (nom, phase)
                VALUES (%s, %s)
                """,
                (tournoi.nom, tournoi.phase)
            )
        else:
            cur.execute(
                """
                INSERT INTO tournoi (nom, phase)
                VALUES (?, ?)
                """,
                (tournoi.nom, tournoi.phase)
            )

        conn.commit()
        cur.close()
        conn.close()

    @staticmethod
    def get_all():
        conn = get_connexion()
        cur = conn.cursor()

        cur.execute("SELECT * FROM tournoi")
        rows = cur.fetchall()

        if est_postgresql():
            colonnes = [desc[0] for desc in cur.description]
            resultats = [
                dict(zip(colonnes, row)) for row in rows
            ]
        else:
            resultats = [dict(row) for row in rows]

        cur.close()
        conn.close()

        return resultats

    @staticmethod
    def get_by_id(tournoi_id):
        conn = get_connexion()
        cur = conn.cursor()

        if est_postgresql():
            cur.execute(
                "SELECT * FROM tournoi WHERE id = %s",
                (tournoi_id,)
            )
        else:
            cur.execute(
                "SELECT * FROM tournoi WHERE id = ?",
                (tournoi_id,)
            )

        row = cur.fetchone()

        if row:
            if est_postgresql():
                colonnes = [desc[0] for desc in cur.description]
                resultat = dict(zip(colonnes, row))
            else:
                resultat = dict(row)
        else:
            resultat = None

        cur.close()
        conn.close()

        return resultat
    def basculer_en_eliminatoires(id_tournoi):
        conn = get_connexion()
        cur = conn.cursor()

        if est_postgresql():
            cur.execute(
                "UPDATE tournoi SET phase = %s WHERE id = %s",
                ("Eliminatoires", id_tournoi)
            )
        else:
            cur.execute(
                "UPDATE tournoi SET phase = ? WHERE id = ?",
                ("Eliminatoires", id_tournoi)
            )

        conn.commit()
        cur.close()
        conn.close()
    def __init__(self, nom: str, phase: str):
        self.nom = nom
        self.phase = phase
