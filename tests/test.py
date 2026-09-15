import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../src"))

from equipe import Equipe
from joueur import Joueur


def test_augmenter_score():
    equipe = Equipe("Equipe Test", [], 0, 0, 0)
    equipe.augmenter_score(5)
    assert equipe.score == 5

def test_augmenter_buts_pour():
    equipe = Equipe("Equipe Test", [], 0, 0, 0)
    equipe.auguementer_buts_pour(2)
    assert equipe.buts_pour == 2

def test_ajouter_but():
    joueur = Joueur("Chao", "Nelly", 18, 4)
    joueur.ajouter_but(2)
    assert joueur.nb_but == 6

def test_ajouter_joueur():
    equipe = Equipe("Equipe Test", [], 0, 0, 0)
    joueur = Joueur("Chao", "Nelly", 18, 4)
    equipe.ajouteur_joueurs(joueur)

    joueur = Joueur("Tremblay", "Ryan", 18, 4)
    equipe.ajouteur_joueurs(joueur)
    assert len(equipe.liste_joueurs) == 2
    assert equipe.liste_joueurs[0].nom == "Chao"
    assert equipe.liste_joueurs[0].prenom == "Nelly"
    assert equipe.liste_joueurs[1].nom == "Tremblay"
    assert equipe.liste_joueurs[1].prenom == "Ryan"

def test_enlever_joueur():
    equipe = Equipe("Equipe Test", [], 0, 0, 0)
    joueur = Joueur("Chao", "Nelly", 18, 4)
    equipe.ajouteur_joueurs(joueur)
    assert len(equipe.liste_joueurs) == 1
    equipe.enlever_joueur(joueur)
    assert len(equipe.liste_joueurs) == 0


