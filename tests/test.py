import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.equipe import Equipe
from src.joueur import Joueur

def test_creer_objet_ajouter_equipe():
    equipe = Equipe("Nom Equipe", 1, 2, 3)
    assert equipe.nom_equipe == "Nom Equipe"
    assert equipe.score == 1
    assert equipe.buts_pour == 2
    assert equipe.buts_contre == 3

def test_augmenter_score():
    equipe = Equipe("Nom Equipe", 1, 0, 0)
    equipe.augmenter_score(5)
    assert equipe.score == 6

def test_augmenter_buts_pour():
    equipe = Equipe("Nom Equipe", 0, 1, 0)
    equipe.auguementer_buts_pour(2)
    assert equipe.buts_pour == 3

def test_augmenter_buts_contre():
    equipe = Equipe("Nom Equipe", 0, 0, 1)
    equipe.auguementer_buts_contre(2)
    assert equipe.buts_contre == 3

def test_ajouter_but():
    joueur = Joueur ("Tremblay", "Ryan", 18, 4, "Nom Equipe", 2)
    joueur.ajouter_but(1)
    assert joueur.nb_but == 3
