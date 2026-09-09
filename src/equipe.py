from joueur import Joueur
class Equipe:
    def __init__(self, nom_equipe: str, liste_joueurs: list[Joueur], score: int, buts_pour: int, buts_contre: int):
        self.nom_equipe=nom_equipe
        self.liste_joueurs=liste_joueurs
        self.score=score
        self.buts_pour=buts_pour
        self.buts_contre=buts_contre
    # note: mis list[joueur] à joueurs pour que l'attribut prenne une liste de joueur.

#ajouter un joueur
    def ajouteur_joueurs(self, joueur):
        self.liste_joueurs.append(joueur)
        
    #retirer un joueur
    def enlever_joueur(self, joueur):
        self.liste_joueurs.remove(joueur)
#augmenter le score de l'équipe au classement
    def augmenter_score(self, nb_point):
        self.score+=nb_point

#augmenter le nombre de buts pour et de buts contre. Ces variables pourront être utilisées plus tard si l'on doit intégrer la gestion des bris d'égalité.
    def auguementer_buts_pour(self, nb_buts):
        self.buts_pour+=nb_buts

    def auguementer_buts_contre(self, nb_buts):
        self.buts_contre+=nb_buts