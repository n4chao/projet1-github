--Insertions table Equipe 
CREATE TABLE IF NOT EXISTS Equipe (
    id_equipe INT PRIMARY KEY, -- AUTOINCREMENT ??
    nom_equipe TEXT NOT NULL,
    buts_pour INT DEFAULT 0,
    buts_contre INT DEFAULT 0,
    score INT DEFAULT 0
);

--Insertions table Joueur 
CREATE TABLE IF NOT EXISTS Joueur (
    id_joueur INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL, 
    prenom TEXT NOT NULL, 
    age INT,
    num_jersey INT,
    nombre_buts INT DEFAULT 0,
    id_equipe INT,
    foreign key(id_equipe) REFERENCES Equipe(id_equipe)
);

--Insertions table Match
CREATE TABLE IF NOT EXISTS Match (
    id_match INTEGER PRIMARY KEY AUTOINCREMENT,
    id_equipe1 INT NOT NULL,
    id_equipe2 INT NOT NULL,
    score_equipe1 INT DEFAULT 0,
    score_equipe2 INT DEFAULT 0,
    match_termine BOOLEAN DEFAULT FALSE,
    foreign key(id_equipe1) REFERENCES Equipe(id_equipe),
    foreign key(id_equipe2) REFERENCES Equipe(id_equipe),
    CHECK (id_equipe1 != id_equipe2) -- Ajout de la contrainte CHECK 
);

