from equipe import Equipe
from docs.connexion_db import get_connexion, est_postgresql


class Match:
    @staticmethod
    def creer_match(match):
        conn = get_connexion()
        if not est_postgresql():
            conn.execute("PRAGMA foreign_keys = ON")
        cur = conn.cursor()
        if est_postgresql():
            cur.execute(
                """
                INSERT INTO match (id_equipe1, id_equipe2, score_equipe1, score_equipe2, match_termine)
                VALUES (%s, %s, %s, %s, %s)
                """,
                (
                    match.id_equipe1,
                    match.id_equipe2,
                    match.score_equipe1,
                    match.score_equipe2,
                    match.match_termine
                )
            )
        else:
            cur.execute(
                """
                INSERT INTO match (id_equipe1, id_equipe2, score_equipe1, score_equipe2, match_termine)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    match.id_equipe1,
                    match.id_equipe2,
                    match.score_equipe1,
                    match.score_equipe2,
                    match.match_termine
                )
            )
        conn.commit()
        cur.close()
        conn.close()

    @staticmethod
    def lister_matchs():
        conn = get_connexion()
        cur = conn.cursor()
        cur.execute("SELECT * FROM match")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [dict(row) for row in rows]

    def __init__(self, id_tournoi: int, id_equipe1: int, id_equipe2: int, score_equipe1: int, score_equipe2: int, match_termine: bool, phase: str = "reguliere"):
        self.id_tournoi = id_tournoi
        self.id_equipe1 = id_equipe1
        self.id_equipe2 = id_equipe2
        self.score_equipe1 = score_equipe1
        self.score_equipe2 = score_equipe2
        self.match_termine = match_termine
        self.phase = phase
        if self.match_termine and self.phase == "reguliere":
            self.resultat_match()
        else:
            print("Le match n'est pas terminé, impossible de déterminer le résultat")

    def resultat_match(self):
        # déterminer le résultat et auguementer les scores des équipes en conséquence
        if self.score_equipe1 > self.score_equipe2:
            # équipe 1 gagne
            Equipe.augmenter_statistique(self.id_equipe1, "score", 3)  # équipe 1 gagne, +3 points
        elif self.score_equipe1 < self.score_equipe2:
            # équipe 2 gagne
            Equipe.augmenter_statistique(self.id_equipe2, "score", 3)  # équipe 2 gagne, +3 points
        else:
            # match nul
            Equipe.augmenter_statistique(self.id_equipe1, "score", 1)  # match nul, +1 point pour chaque équipe
            Equipe.augmenter_statistique(self.id_equipe2, "score", 1)
        # augmenter les buts pour et contre pour chaque équipe
        Equipe.augmenter_statistique(self.id_equipe1, "buts_pour", self.score_equipe1)
        Equipe.augmenter_statistique(self.id_equipe1, "buts_contre", self.score_equipe2)
        Equipe.augmenter_statistique(self.id_equipe2, "buts_pour", self.score_equipe2)
        Equipe.augmenter_statistique(self.id_equipe2, "buts_contre", self.score_equipe1)