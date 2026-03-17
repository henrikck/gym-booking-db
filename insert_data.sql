INSERT INTO Senter (navn, adresse)
VALUES
    ('Gløshaugen Treningssenter', 'Chr. Frederiks gate 20 7030 Trondheim'),
    ('Øya Treningssenter', 'Vangslundsgate 2 7030 Trondheim'),
    ('Dragvoll Treningssenter', 'Loholt allé 81 7049 Trondheim'),
    ('DMMH Treningssenter', 'Thrond Nergaards veg 7 7044 Trondheim');


-- Saler til Øya Treningssenter

INSERT INTO Sal (navn, plasser, senterID)
VALUES
    ('Øya-Spinning 1', 15, 2),
    ('Øya-Spinning 2', 10, 2),
    ('Øya-Spinning 3', 5, 2),
    ('Øya-Dans 1', 20, 2),
    ('Øya-Yoga 1', 30, 2);


-- Saler til Dragvoll Treningssenter

INSERT INTO Sal (navn, plasser, senterID)
VALUES
    ('DRAG-Spinn 1', 10, 3),
    ('DRAG-Spinn 2', 8, 3),
    ('DRAG-Kombihall', 100, 3),
    ('DRAG-Dans', 30, 3);


-- Sykler til Øya-Spinning 1 (salID = 1)

INSERT INTO Sykkel (type, salID)
VALUES
    ('BodyBike', 1), 
    ('BodyBike', 1), 
    ('BodyBike', 1), 
    ('BodyBike', 1), 
    ('BodyBike', 1),
    ('BodyBike', 1), 
    ('BodyBike', 1), 
    ('BodyBike', 1), 
    ('BodyBike', 1), 
    ('BodyBike', 1),
    ('Master Fitness', 1), 
    ('Master Fitness', 1), 
    ('Master Fitness', 1),
    ('Master Fitness', 1), 
    ('Master Fitness', 1);


-- Sykler til Øya-Spinning 2 (salID = 2)

INSERT INTO Sykkel (type, salID)
VALUES
    ('Master Fitness', 2), 
    ('Master Fitness', 2), 
    ('Master Fitness', 2),
    ('Master Fitness', 2), 
    ('Master Fitness', 2),
    ('BodyBike', 2), 
    ('BodyBike', 2), 
    ('BodyBike', 2),
    ('BodyBike', 2), 
    ('BodyBike', 2);


-- Sykler til Øya-Spinning 3 (salID = 3)

INSERT INTO Sykkel (type, salID)
VALUES
    ('Titan Life', 3),
    ('Titan Life', 3),
    ('Titan Life', 3),
    ('Titan Life', 3),
    ('Titan Life', 3);


-- Sykler til DRAG-Spinn 1 (salID = 6)

INSERT INTO Sykkel (type, salID)
VALUES
    ('BodyBike', 6), 
    ('BodyBike', 6), 
    ('BodyBike', 6), 
    ('BodyBike', 6), 
    ('BodyBike', 6),
    ('Titan Life', 6), 
    ('Titan Life', 6), 
    ('Titan Life', 6), 
    ('Titan Life', 6), 
    ('Titan Life', 6);


-- Sykler til DRAG-Spinn 2 (salID = 7)

INSERT INTO Sykkel (type, salID)
VALUES
('Master Fitness', 7),
('Master Fitness', 7),
('Master Fitness', 7),
('Master Fitness', 7),
('Master Fitness', 7),
('Master Fitness', 7),
('Master Fitness', 7),
('Master Fitness', 7);


INSERT INTO Bruker (navn, fodselsdato, epost, telefonnummer, medlemskap)
VALUES 
    ('John Nordmann Ynge', '2001-01-11', 'johnny@stud.ntnu.no', '93442949', 1),
    ('Roger Olsen', '2002-05-12', 'RogerOlsen@gmail.com', '92473388', 1),
    ('Anna Larsen', '1995-03-22', 'anna.larsen@gmail.com', '91234567', 1),
    ('Bjørn Sørensen', '1988-11-08', 'bjorn.sorensen@gmail.com', '98765432', 0),
    ('Kristine Andersen', '2001-07-15', 'kristine.andersen@gmail.com', '97654321', 1),
    ('Tor Eriksen', '1992-01-30', 'tor.eriksen@gmail.com', '93456789', 1),
    ('Ingrid Nilsen', '1998-09-18', 'ingrid.nilsen@gmail.com', '92987654', 1),
    ('Magnus Hansen', '1985-04-05', 'magnus.hansen@gmail.com', '99123456', 0),
    ('Camilla Johansen', '2000-12-25', 'camilla.johansen@gmail.com', '91111111', 1),
    ('Sindre Gustavsen', '1997-06-10', 'sindre.gustavsen@gmail.com', '98888888', 1),
    ('Liv Bergman', '1993-02-14', 'liv.bergman@gmail.com', '97777777', 1),
    ('Stian Berggren', '2003-08-22', 'stian.berggren@gmail.com', '90123456', 1),
    ('Hanne Monsen', '1996-10-03', 'hanne.monsen@gmail.com', '94123456', 0),
    ('Thomas Olsen', '1989-05-17', 'thomas.olsen@gmail.com', '95234567', 1),
    ('Marianne Sæther', '2004-01-29', 'marianne.sæther@gmail.com', '90555555', 1),
    ('Pål Mykland', '1991-08-12', 'pal.mykland@gmail.com', '96444444', 1),
    ('Silje Vik', '1994-03-07', 'silje.vik@gmail.com', '97333333', 0),
    ('Kjetil Breivik', '1987-11-21', 'kjetil.breivik@gmail.com', '92222222', 1),
    ('Ellen Foss', '1999-06-14', 'ellen.foss@gmail.com', '98111111', 1),
    ('Ronny Strand', '1986-09-03', 'ronny.strand@gmail.com', '91999999', 0),
    ('Berit Andersen', '2002-04-19', 'berit.andersen@gmail.com', '99888888', 1),
    ('Geir Hellevik', '1990-07-26', 'geir.hellevik@gmail.com', '93777776', 1),
    ('Trine Martens', '1998-12-11', 'trine.martens@gmail.com', '94666665', 1),
    ('Trond Viken', '1984-02-08', 'trond.viken@gmail.com', '95555554', 0),
    ('Nils Christiansen', '1993-09-15', 'nils.christiansen@gmail.com', '91234568', 1),
    ('Gudrun Elin Moen', '2001-11-22', 'gudrun.moen@gmail.com', '99876543', 1),
    ('Espen Ekornes', '1988-01-10', 'espen.ekornes@gmail.com', '97654320', 0),
    ('Hilda Larson', '1995-07-04', 'hilda.larson@gmail.com', '92847569', 1),
    ('Niklas Bergman', '1991-04-28', 'niklas.bergman@gmail.com', '98374651', 1),
    ('Ulla Strand', '1986-12-03', 'ulla.strand@gmail.com', '91928374', 0),
    ('Dag Sæther', '2000-06-18', 'dag.sæther@gmail.com', '95037284', 1),
    ('Vibeke Gram', '1994-02-25', 'vibeke.gram@gmail.com', '93847561', 1),
    ('Ole Morten Vik', '1989-10-11', 'ole.morten.vik@gmail.com', '94756283', 0),
    ('Kristina Aas', '1997-08-30', 'kristina.aas@gmail.com', '96184752', 1),
    ('Gunnar Falk', '1985-03-16', 'gunnar.falk@gmail.com', '92019374', 1),
    ('Randi Myhre', '1992-05-22', 'randi.myhre@gmail.com', '98473829', 0),
    ('Leif Thoresen', '2003-09-07', 'leif.thoresen@gmail.com', '91928475', 1),
    ('Birgit Holm', '1990-04-13', 'birgit.holm@gmail.com', '97294857', 1),
    ('Steinar Haugen', '1987-11-29', 'steinar.haugen@gmail.com', '94857293', 0),
    ('Line Vestlund', '1998-07-19', 'line.vestlund@gmail.com', '93748291', 1),
    ('Frode Nilson', '1996-01-26', 'frode.nilson@gmail.com', '95029384', 1),
    ('Åse Moen', '1989-08-05', 'ase.moen@gmail.com', '91837465', 0),
    ('Rune Olsen', '2002-12-14', 'rune.olsen@gmail.com', '99384756', 1),
    ('Sylvia Gram', '1993-03-09', 'sylvia.gram@gmail.com', '96473829', 1),
    ('Vidar Skålevik', '1988-06-17', 'vidar.skalevik@gmail.com', '92837465', 0),
    ('Mona Lise Nilsen', '2001-02-20', 'mona.lise.nilsen@gmail.com', '98465739', 1),
    ('Georg Aasen', '1991-09-11', 'georg.aasen@gmail.com', '97384629', 1),
    ('Katrin Berg', '1995-10-03', 'katrin.berg@gmail.com', '91847263', 0);

INSERT INTO Instruktor (fornavn, etternavn)
VALUES 
    ('Ola', 'Nordmann'),
    ('Kari', 'Johansen'),
    ('Erik', 'Haugen'),
    ('Marte', 'Solberg'),
    ('Lars', 'Fredriksen'),
    ('Solveig', 'Andersen'),
    ('Jørgen', 'Kleppe'),
    ('Astrid', 'Grøtte'),
    ('Vidar', 'Kronen'),
    ('Gro', 'Midtun'),
    ('Soren', 'Myhre'),
    ('Ingebjørg', 'Torstensen'),
    ('Håkon', 'Aasen'),
    ('Tanja', 'Lium');



INSERT INTO Gruppetime (navn, aktivitet, instruktorID)
VALUES
    ('Spin 4x4', 'Spinning', 1),
    ('Spin 4x4', 'Spinning', 2),
    ('Spin45', 'Spinning', 3),
    ('Spin 8x3', 'Spinning', 4),
    ('Spin60', 'Spinning', 5),
    ('Spin 8x3', 'Spinning', 6),
    ('Spin60', 'Spinning', 7),
    ('Spin 4x4', 'Spinning', 8),
    ('Spin60', 'Spinning', 9),
    ('Spin45', 'Spinning', 10),
    ('Spin 4x4', 'Spinning', 11),
    ('Spin45', 'Spinning', 12),
    ('Spin 8x3', 'Spinning', 13);


INSERT INTO Reservasjoner (dato, start_tid, slutt_tid, salID, idrettslagID, gruppetimeID)
VALUES
    ('2026-03-16', '07:00', '07:45', 1, NULL, 1),
    ('2026-03-16', '16:30', '17:15', 2, NULL, 2), 
    ('2026-03-16', '16:30', '17:15', 1, NULL, 3),
    ('2026-03-16', '17:40', '18:35', 1, NULL, 4),
    ('2026-03-16', '19:00', '20:00', 1, NULL, 5),
    ('2026-03-17', '07:00', '07:55', 1, NULL, 6),
    ('2026-03-17', '18:30', '19:30', 1, NULL, 7),
    ('2026-03-17', '19:45', '20:30', 1, NULL, 8),
    ('2026-03-18', '16:15', '17:15', 1, NULL, 9),
    ('2026-03-18', '16:30', '17:15', 2, NULL, 10), 
    ('2026-03-18', '17:30', '18:15', 1, NULL, 11),
    ('2026-03-18', '18:30', '19:15', 1, NULL, 12),
    ('2026-03-18', '19:30', '20:25', 1, NULL, 13);

INSERT INTO Bookinger (brukerID, gruppetimeID, status)
VALUES 
    (1, 2, 'Registrert'),
    (2, 2, 'Registrert'),
    (3, 2, 'Registrert'),
    (4, 2, 'Registrert'),
    (5, 2, 'Registrert'),
    (6, 2, 'Registrert'),
    (7, 2, 'Registrert'),
    (8, 2, 'Registrert'),
    (9, 2, 'Registrert'),
    (10, 2, 'Registrert'),
    (1, 3, 'Registrert'),
    (1, 4, 'Registrert'),
    (1, 5, 'Registrert'),
    (2, 3, 'Registrert'),
    (2, 4, 'Registrert'),
    (2, 5, 'Registrert'),
    (3, 3, 'Registrert'),
    (3, 4, 'Registrert'),
    (3, 5, 'Registrert');


INSERT INTO Prikk (brukerID, dato, tid)
VALUES 
    ((SELECT brukerID FROM Bruker WHERE epost = 'johnny@stud.ntnu.no'), date('now', '-5 days'), '10:00:00'),
    ((SELECT brukerID FROM Bruker WHERE epost = 'johnny@stud.ntnu.no'), date('now', '-10 days'), '12:00:00'),
    ((SELECT brukerID FROM Bruker WHERE epost = 'johnny@stud.ntnu.no'), date('now', '-15 days'), '14:00:00');



INSERT INTO Besok (brukerID, dato, innsjekkingsTid, utsjekksTid, senterID) VALUES
    (3, '2024-01-08', '08:00', '09:30', 1),
    (2, '2024-01-08', '08:00', '09:15', 1),

    (3, '2024-01-10', '08:00', '09:30', 1),
    (2, '2024-01-10', '08:00', '09:00', 1),

    (3, '2024-01-12', '08:00', '09:30', 1),
    (2, '2024-01-12', '08:00', '09:30', 1),

    (2, '2024-01-15', '10:00', '11:00', 1),
    (4, '2024-01-15', '10:00', '11:30', 1),

    (1, '2024-01-08', '14:00', '15:00', 1),
    (1, '2024-01-10', '14:00', '15:00', 1);