# Comment lancer les test?

## Création d'un environnement virtuel (optionel)

Il est recommandé de créer un environnement virtuel en but de ne pas polluer votre installation globale de Python.

Tapez cette commande dans le terminal bash de VS code pour créer un environnement virtuel.

```bash
python -m venv venv
```

Pour activez l'environnement virtuel, veuillez tapex cette commande selon votre OS.

- Sur Windows:
```bash
venv\Scripts\activate
```

- Sur Linux ou MacOS :
```bash
source venv/bin/activate
```
## Installation et lancement
Installation du module "pytest"
```bash
pip install pytest
```
Lancer le fichier de test :
```bash
python -m pytest .\tests\pytest\test.py
```
ou
```bash
pytest .\tests\test.py  
```
