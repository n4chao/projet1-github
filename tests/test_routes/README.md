## Créer les tables pour la base de donnée
Ceci devrait créer un fichier ``goalball.db``
``` bash
python -m docs.schema
```

## Démarrage de l'API
``` bash
python src/app.py
```
Ceci devrait retourner ``` * Running on http://127.0.0.1:5000 ```

Pour arrêter le serveur :

``` text
CTRL + C
```


# Équipes

## Création d'équipe ``GET``

```bash
curl.exe http://127.0.0.1:5000
```
Le message devrait être:

```bash
{
  "message": "Bienvenue sur l'API de gestion de la ligue"
}
````
Avec le code HTTP ``200``


```
"GET / HTTP/1.1" 200 -
````

## Création d'équipe ``POST /équipe/creer``

Cette route permet de créer une nouvelle équipe.

### Requête

``` powershell
'{"nom_equipe": "Les Aigles", "score": 25, "buts_pour": 30, "buts_contre": 12}' | curl.exe -X POST "http://127.0.0.1:5000/equipe/creer" -H "Content-Type: application/json" -d "@-"
```

### Réponse attendue

``` json
{
    "buts_contre": 12,
    "buts_pour": 30,
    "nom": "Les Aigles",
    "score": 25
}
```

## Vérifier l'équipe créée

### GET `/equipes/<id>`

Si l'équipe créée possède l'id `2` :

``` powershell
curl.exe "http://127.0.0.1:5000/equipes/2"
```

### Réponse attendue

``` json
{
    "id_equipe": 2,
    "joueurs": [],
    "nom_equipe": "Les Aigles"
}
```

# Obtenir toutes les équipes

### GET `/equipes`

``` powershell
curl.exe "http://127.0.0.1:5000/equipes"
```

### Exemple de réponse

``` json
[
    {
        "id_equipe": 1,
        "joueurs": [],
        "nom_equipe": "Les Lions"
    },
    {
        "id_equipe": 2,
        "joueurs": [],
        "nom_equipe": "Les Aigles"
    }
]
```




# Joueurs

## Créer un joueur

### POST `/joueur/creer`

``` powershell
'{"nom": "Tremblay", "prenom": "Ryan", "age": 20, "numero": 7, "id_equipe": 2, "nb_but": 0}' | curl.exe -X POST "http://127.0.0.1:5000/joueur/creer" -H "Content-Type: application/json" -d "@-"
```

### Exemple de réponse

``` json
{
    "prenom": "Ryan"   
    "nom": "Tremblay", 
    "age": 20,
    "id_joueur": 1,
    "nb_but": 0,
    "numero": 7,
}
```





## Obtenir tous les joueurs

### GET `/joueurs`

``` powershell
curl.exe "http://127.0.0.1:5000/joueurs"
```

### Exemple de réponse

``` json
[
    {
        "id_joueur": 1,
        "nom": "Tremblay",
        "prenom": "Ryan",
        "age": 20,
        "numero": 7,
        "nb_but": 0,
        "id_equipe": 2
    }
]
```



## Joueurs d'une équipe

## GET `/equipes/<id>/joueurs`

Pour obtenir les joueurs de l'équipe `2` :

``` powershell
curl.exe "http://127.0.0.1:5000/equipes/2/joueurs"
```

### Exemple de réponse

``` json
[
    {
        "id_joueur": 1,
        "nom": "Tremblay",
        "prenom": "Ryan",
        "age": 20,
        "numero": 7,
        "nb_but": 0,
        "id_equipe": 2
    }
]
```

## Ajouter un joueur à une équipe

## POST `/joueur/<id_joueur>/equipe/<id_equipe>`

Pour ajouter le joueur `1` à l'équipe `2` :

``` powershell
curl.exe -X POST "http://127.0.0.1:5000/joueur/1/equipe/2"
```

### Exemple de réponse

``` json
{
    "message": "Joueur ajouté à l'équipe"
}
```

On peut ensuite vérifier:

``` powershell
curl.exe "http://127.0.0.1:5000/equipes/2/joueurs"
```


# Classement

## GET `/classement`

``` powershell
curl.exe "http://127.0.0.1:5000/classement"
```

### Exemple de réponse

``` json
[
    {
        "id_equipe": 2,
        "nom_equipe": "Les Aigles",
        "score": 25,
        "buts_pour": 30,
        "buts_contre": 12
    },
    {
        "id_equipe": 1,
        "nom_equipe": "Les Lions",
        "score": 20,
        "buts_pour": 25,
        "buts_contre": 15
    }
]
```

Les équipes sont retournées selon leur classement


# Matchs

## Créer un match

### POST `/match/creer`

Exemple de création d'un match entre les équipes `1` et `2` :

``` powershell
'{"id_equipe1": 1, "id_equipe2": 2, "score_equipe1": 5, "score_equipe2": 3, "match_termine": true}' | curl.exe -X POST "http://127.0.0.1:5000/match/creer" -H "Content-Type: application/json" -d "@-"
```

### Exemple de réponse

``` json
{
    "id_match": 1,
    "id_equipe1": 1,
    "id_equipe2": 2,
    "score_equipe1": 5,
    "score_equipe2": 3,
    "match_termine": true
}
```

## Obtenir un match

### GET `/matchs/<id>`

Pour obtenir le match `1` :

``` powershell
curl.exe "http://127.0.0.1:5000/matchs/1"
```

### Exemple de réponse

``` json
{
    "id_match": 1,
    "id_equipe1": 1,
    "id_equipe2": 2,
    "score_equipe1": 5,
    "score_equipe2": 3,
    "match_termine": true
}
```



# Résumé des routes

  `POST`                  `/equipe/creer`                            Créer une équipe

  `GET`                   `/equipes`                                 Obtenir toutes les
                                                                     équipes

  `GET`                   `/equipes/<id>`                            Obtenir une équipe

  `POST`                  `/joueur/creer`                            Créer un joueur

  `GET`                   `/joueurs`                                 Obtenir tous les
                                                                     joueurs

  `GET`                   `/equipes/<id>/joueurs`                    Obtenir les joueurs
                                                                     d'une équipe

  `POST`                  `/joueur/<id_joueur>/equipe/<id_equipe>`   Ajouter un joueur à une
                                                                     équipe

  `GET`                   `/classement`                              Obtenir le classement

  `POST`                  `/match/creer`                             Créer un match


  `GET`                   `/matchs/<id>`                             Obtenir un match