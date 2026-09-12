from joueur import Joueur
class Equipe:
    @staticmethod
    def lister_equipe():
        # ligne placeholder pour que la méthode fonctionne, mais cette ligne est vouée à disparaître.
        return "impossible de lister les équipes pour le moment."
    def ajouter_equipe(equipe):
        #autre ligne qui ne vivra pas très longtemps.
        return "impossible d'ajouter une équipe pour le moment."
    #À déterminer les autres méthodes statiques, de la façon dont la base de donnée marchera.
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

    #lister les joueurs d'une équipe
    def lister_joueur(self):
        for joueur in self.liste_joueurs:
            print(joueur.nom, joueur.prenom)
#augmenter le score de l'équipe au classement
    def augmenter_score(self, nb_point):
        self.score+=nb_point

#augmenter le nombre de buts pour et de buts contre. Ces variables pourront être utilisées plus tard si l'on doit intégrer la gestion des bris d'égalité.
    def auguementer_buts_pour(self, nb_buts):
        self.buts_pour+=nb_buts

    def auguementer_buts_contre(self, nb_buts):
        self.buts_contre+=nb_buts