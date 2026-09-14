from src.equipe import Equipe
from src.joueur import Joueur
def creer_equipe():
    # entrée des informations
    equipe=Equipe()
    nom=input("Entrez le nom de l'équipe : ")
    equipe.nom_equipe=nom
    score=int(input("Entrez le score de l'équipe (son nombre de point au classement actuel) : "))
    equipe.score=score
    but_pour=int(input("Entrez le nombre de buts pour l'équipe : "))
    equipe.buts_pour=but_pour
    but_contre=int(input("Entrez le nombre de buts contre l'équipe : "))
    equipe.buts_contre=but_contre
    # ajout des joueurs à l'équipe
    equipe.liste_joueurs=[]
    choix=0
    while choix !=3:
        choix=int(input("1. Ajouter un joueur\n2. Retirer un joueur\n3. Terminer l'ajout de joueurs\n"))
        if choix==1:
            #vérification pour que l'équipe n'ait que 6 joueurs au maximum
            if len(equipe.liste_joueur<7):
                            joueur=Joueur(input("entrez le joueur à ajouter, grâce à son IDentifiant (j1, j2, etc.)"))
            equipe.ajouter_joueurs(joueur)
        else:
            print("L'équipe est complète, vous ne pouvez pas ajouter plus de joueurs.")
        if choix==2:
            joueur=Joueur(input("entrez le joueur à retirer, grâce à son IDentifiant (j1, j2, etc.)"))
            equipe.enlever_joueur(joueur)
    Equipe.ajouter_equipe(equipe)#toute cette fonction sera probablement à changer quand j'aurai accès à la base de données

#toute cette fonction sera probablement à changer quand j'aurai accès à la base de données
    
def lister_toutes_les_equipe():
    Equipe.lister_equipe()
def ajouter_joueur_equipe():
    #ligne placeholder
    print ("Cette action n'est pas possible pour le moment")
def lister_par_equipe():#ligne placeholder, vouée à disparaître
    print("Ratté, encore une option impossible à exécuter!")
    

            
            
            
            
            
liste_joueur=[]