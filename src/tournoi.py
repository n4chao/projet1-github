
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

        placeholder = "%s" if est_postgresql() else "?"
        table_match = '"match"' if est_postgresql() else "`match`"

        sql_tournoi = f"SELECT id, nom, phase FROM tournoi WHERE id = {placeholder}"
        cur.execute(sql_tournoi, (tournoi_id,))
        row_tournoi = cur.fetchone()

        if not row_tournoi:
            cur.close()
            conn.close()
            return None

        if est_postgresql():
            cols_t = [desc[0] for desc in cur.description]
            tournoi_info = dict(zip(cols_t, row_tournoi))
        else:
            tournoi_info = dict(row_tournoi)

        sql_nb_matchs = f"SELECT COUNT(*) AS nombre_matchs FROM {table_match} WHERE id_tournoi = {placeholder}"
        cur.execute(sql_nb_matchs, (tournoi_id,))
        row_nb = cur.fetchone()
        nombre_matchs = row_nb[0] if est_postgresql() else row_nb["nombre_matchs"]

        sql_equipes = f"""
            SELECT DISTINCT e.nom
            FROM equipe e
            INNER JOIN {table_match} m
                ON m.id_tournoi = {placeholder}
                AND (m.id_equipe1 = e.id OR m.id_equipe2 = e.id)
            ORDER BY e.nom ASC
        """
        cur.execute(sql_equipes, (tournoi_id,))
        rows_equipes = cur.fetchall()
        equipes = [r[0] if est_postgresql() else r["nom"] for r in rows_equipes]

        cur.close()
        conn.close()

        return {
            "id": tournoi_info["id"],
            "nom": tournoi_info["nom"],
            "phase": tournoi_info["phase"],
            "equipes": equipes,
            "nombre_matchs": nombre_matchs,
        }
        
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
