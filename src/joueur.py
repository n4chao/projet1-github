from docs.connexion_db import get_connexion
from src.equipe import Equipe

class Joueur:
    @staticmethod
    def ajouter_joueur(joueur):
        conn = get_connexion()
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO Joueur (nom, prenom, age, numero, nb_but)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                joueur.nom,
                joueur.prenom,
                joueur.age,
                joueur.numero,
                                joueur.nb_but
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
        Joueur(
            row["nom"],
            row["prenom"],
            row["age"],
            row["numero"],
            row["equipe"],
            row["nb_but"]
        )
        for row in rows
    ]

    @staticmethod
    def ajouter_joueur_equipe(id_joueur, id_equipe):
        conn = get_connexion()
        cur = conn.cursor()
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
                row["numero"],
                row["equipe"],
                row["nb_but"]
            )
            for row in rows
        ]

    def __init__(self, nom: str, prenom: str, age: int, numero: int, equipe: Equipe, nb_but: int):
        self.nom = nom
        self.prenom = prenom
        self.age = age
        self.numero = numero
        self.equipe = equipe
        self.nb_but = 0

        # placer le joueur dans une équipe
        def placer_dans_equipe(self, equipe):
            self.equipe = equipe

    # méthode pour augmenter son nombre de buts.
    def ajouter_but(self, buts):
        self.nb_but += buts
