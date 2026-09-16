# Comment lancer le script?
## Ce placer à la racine du projet
Premièrement, il faut se placer dans le dossier où se trouve le fichier ``main.py``

## Création d'un environnement virtuel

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

## Installation et lancement de ``main.py``

Installation du module ``dotenv``

```bash
pip install python-dotenv
```

Exécuter la commande suivante dans le terminal afin de lancer le script.

```bash
python main.py
```
