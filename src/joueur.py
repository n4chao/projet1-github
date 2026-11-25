from docs.connexion_db import get_connexion, est_postgresql
from equipe import Equipe


class Joueur:

    @staticmethod
    def ajouter_joueur(joueur):
        conn = get_connexion()
        cur = conn.cursor()

        if est_postgresql():
            cur.execute(
                """
                INSERT INTO Joueur (nom, prenom, age, num_jersey, nombre_buts, id_equipe)
                VALUES (%s, %s, %s, %s, %s, %s)
                """,
                (
                    joueur.nom,
                    joueur.prenom,
                    joueur.age,
                    joueur.numero,
                    joueur.nb_but,
                    joueur.id_equipe
                )
            )
        else:
            cur.execute(
                """
                INSERT INTO Joueur (nom, prenom, age, num_jersey, nombre_buts, id_equipe)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    joueur.nom,
                    joueur.prenom,
                    joueur.age,
                    joueur.numero,
                    joueur.nb_but,
                    joueur.id_equipe
                )
            )

        conn.commit()
        cur.close()
        conn.close()

    @staticmethod
    def lister_joueurs():
        conn = get_connexion()
        cur = conn.cursor()

        cur.execute("SELECT * FROM Joueur")
        rows = cur.fetchall()

        cur.close()
        conn.close()

        return [
            (
            row["id_joueur"],
            Joueur(
                row["nom"],
                row["prenom"],
                row["age"],
                row["num_jersey"],
                row["nombre_buts"],
                row["id_equipe"]
            )
            )
            for row in rows
        ]

    @staticmethod
    def ajouter_joueur_equipe(id_joueur, id_equipe):
        conn = get_connexion()
        cur = conn.cursor()

        if est_postgresql():
            cur.execute(
                """
                UPDATE Joueur
                SET id_equipe = %s
                WHERE id_joueur = %s
                """,
                (
                    id_equipe,
                    id_joueur
                )
            )
        else:
            cur.execute(
                """
                UPDATE Joueur
                SET id_equipe = ?
                WHERE id_joueur = ?
                """,
                (
                    id_equipe,
                    id_joueur
                )
            )

        conn.commit()
        cur.close()
        conn.close()

    @staticmethod
    def lister_par_equipe(id_equipe):
        conn = get_connexion()
        cur = conn.cursor()

        if est_postgresql():
            cur.execute(
                """
                SELECT *
                FROM Joueur
                WHERE id_equipe = %s
                """,
                (id_equipe,)
            )
        else:
            cur.execute(
                """
                SELECT *
                FROM Joueur
                WHERE id_equipe = ?
                """,
                (id_equipe,)
            )

        rows = cur.fetchall()

        cur.close()
        conn.close()

        return [
            Joueur(
                row["nom"],
                row["prenom"],
                row["age"],
                row["num_jersey"],
                row["nombre_buts"],
                row["id_equipe"]
            )
            for row in rows
        ]

    def __init__(
        self,
        nom: str,
        prenom: str,
        age: int,
        numero: int,
        nb_but: int,
        id_equipe: int =None
    ):
        self.nom = nom
        self.prenom = prenom
        self.age = age
        self.numero = numero
        self.nb_but = nb_but
        self.id_equipe = id_equipe