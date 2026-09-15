from src.equipe import Equipe
class Match:
    def __init__(self,equipe1: Equipe, equipe2: Equipe, score_equipe1: int, score_equipe2: int, match_termine: bool):
        self.equipe1 = equipe1
        self.equipe2 = equipe2
        self.score_equipe1 = score_equipe1
        self.score_equipe2 = score_equipe2
        self.match_termine = False
        if self.match_termine:
            self.resultat_match()
        else:
            print("Le match n'est pas terminé, impossible de déterminer le résultat")
    def resultat_match(self):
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
                        