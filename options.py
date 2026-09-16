from src.equipe import Equipe
from src.joueur import Joueur
def creer_equipe():
    # entrée des informations
    nom=input("Entrez le nom de l'équipe : ")
    
    score=int(input("Entrez le score de l'équipe (son nombre de point au classement actuel) : "))
    
    but_pour=int(input("Entrez le nombre de buts pour l'équipe : "))
    but_contre=int(input("Entrez le nombre de buts contre l'équipe : "))
    equipe = Equipe(nom, score, but_pour, but_contre)
        #appel de la méthode pour envoyer les infos vers la base de données
    Equipe.ajouter_equipe(equipe)
    
    
def lister_toutes_les_equipe():
    Equipe.lister_equipe()
def ajouter_joueur_equipe():
    id_joueur=int(input("Entrez l'identifiant du joueur à ajouter à une équipe : "))
    Id_equipe=int(input("Entrez l'identifiant de l'équipe à laquelle vous voulez ajouter le joueur : "))
    Joueur.ajouter_joueur_equipe(id_joueur, Id_equipe)

def lister_par_equipe():
    id_equipe=int(input("Entrez l'identifiant de l'équipe dont vous voulez lister les joueurs : "))
    Joueur.lister_par_equipe(id_equipe)