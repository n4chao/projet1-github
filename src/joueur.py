from src.equipe import Equipe
class Joueur:
    @staticmethod
    def ajouter_joueur_equipe(id_joueur, id_equipe):
        #ligne placeholder pour que la méthode fonctionne, mais cette ligne est vouée à disparaître.
        print("et non, toujours pas possible")
    @staticmethod
    def lister_par_equipe(id_equipe):
        #encore une ligne qui ne sert à rien
        print("Faut vraiment le taper lui, Ludo, ce développeur fatiguant qui met des méthodes qui ne fonctionnent pas. Mais bon, c'est pour le moment, hein.")

    def __init__(self, nom: str, prenom: str, age: int, numero: int, equipe: Equipe, nb_but: int):
        self.nom = nom
        self.prenom = prenom
        self.age = age
        self.numero = numero
        self.equipe = equipe
        self.nb_but = nb_but
        #placer le joueur dans une équipe
        def placer_dans_equipe(self, equipe):
            self.equipe = equipe
    #méthode pour augmenter son nombre de buts.
    def ajouter_but(self, buts):
        self.nb_but+=buts 