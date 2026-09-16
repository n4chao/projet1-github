#Insertions table Equipe 
CREATE TABLE Equipe (
    id_equipe INT PRIMARY KEY, -- AUTOINCREMENT ??
    nom_equipe TEXT NOT NULL,
    buts_pour INT DEFAULT 0,
    buts_contre INT DEFAULT 0,
    score INT DEFAULT 0
)

#Insertions table Joueur 
CREATE TABLE Joueur (
    id_joueur INT PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL, 
    prenom TEXT NOT NULL, 
    age INT,
    num_jersey INT,
    nombre_buts INT DEFAULT 0,
    id_equipe INT,
    foreign key(id_equipe) REFERENCES Equipe(id_equipe)
)
