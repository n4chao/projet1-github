import options
#Ce module crée le menu principal et crée les fonctions pour le menu. Or, ce module ne fait qu'appeler les fonctions du module option.
def creer_equipe():
    options.creer_equipe()
def lister_toutes_equipes():
    options.lister_toutes_les_equipe()
def ajouter_joueur_equipe():
    options.ajouter_joueur_equipe()
def lister_par_equipe():
    options.lister_par_equipe()
def menu():
    while True: #Boucle pour que le menu soit toujours actif
        choix=int(input("Choisissez une option. 1. Créer une équipe\n2. Lister toutes les équipes\n3. Ajouter un joueur à une équipe\n4. Lister les joueurs par équipe\n5. Quitter\n"))
        if choix==1:
            creer_equipe()
        elif choix==2:
            lister_toutes_equipes()
        elif choix==3:
            ajouter_joueur_equipe()
        elif choix==4:
            lister_par_equipe()
        elif choix==5:
            break
        else:
            print("Ce choix n'est pas valide. Veuillez réessayer.")