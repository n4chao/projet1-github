# Comment démarrer l'API?

## Création d'un environnement virtuel (optionel)

Il est recommandé de créer un environnement virtuel en but de ne pas polluer votre installation globale.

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
## Installation de Flask 
```bash
pip install flask
```
```bash
pip freeze > requirements.txt
```

## Commande pour démarrer l'API

```bash
python .\src\app.py
```

Vous devriez voir  " * Running on http://127.0.0.1:5000"

Par la suite, ouvrir votre navigateur à http://127.0.0.1:5000 , vous devriez voir le message JSON.

Afin de quitter, cliquer CTRL+C

<<<<<<< HEAD
=======
<<<<<<< HEAD

=======
>>>>>>> fcd33cce6d6da6bf3fa8b4784cfe753c6f1752a0
>>>>>>> mise_a_jour_route
