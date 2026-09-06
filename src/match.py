from equipe import Equipe
class Match:
    def __init__(self,equipe1: Equipe, equipe2: Equipe, score_equipe1: int, score_equipe2: int):
        self.equipe1=equipe1
        self.equipe2=equipe2
        self.score_equipe1=score_equipe1
        self.score_equipe2=score_equipe2
        self.determiner_resultat()
    def determiner_resultat(self):
        # déterminer le résultat et auguementer les scores des équipes en conséquence
        if self.score_equipe1>self.score_equipe2:
            self.equipe1.augmenter_score(2)
        elif self.score_equipe1<self.score_equipe2:
            self.equipe2.augmenter_score(2)
        else:
            self.equipe1.augmenter_score(1)
            self.equipe2.augmenter_score(1)
        #ajout des buts pour et des buts contre à chaque équipe
        self.equipe1.augmenter_buts_pour(self.score_equipe1)
        self.equipe1.augmenter_buts_contre(self.score_equipe2)
        self.equipe2.augmenter_buts_pour(self.score_equipe2)
        self.equipe2.augmenter_buts_contre(self.score_equipe1)
                        