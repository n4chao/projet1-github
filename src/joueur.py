class Joueur:
    def __init__(self, nom: str, age: int, nb_but: int):
        self.nom = nom
        self.age = age
        self.nb_but = nb_but
    #méthode pour augmenter son nombre de buts.
    def ajouter_but(self, buts):
        self.nb_but+=buts