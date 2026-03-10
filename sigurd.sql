-- Saler til Øya Treningssenter

INSERT INTO Sal (navn, plasser, senterID)
VALUES ('Øya-Spinning 1', 15, 2),
         ('Øya-Spinning 2', 10, 2),
         ('Øya-Spinning 3', 5, 2),
         ('Øya-Dans 1', 20, 2),
         ('Øya-Yoga 1', 30, 2);

-- Saler til Dragvoll Treningssenter

INSERT INTO Sal (navn, plasser, senterID)
VALUES ('DRAG-Spinn 1', 10, 3),
         ('DRAG-Spinn 2', 8, 3),
         ('DRAG-Kombihall', 100, 3),
         ('DRAG-Dans', 30, 3);


-- Sykler til Øya-Spinning 1

INSERT INTO Sykkel (type, salID)
VALUES ('BodyBike', 1),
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


-- Syler til Øya-Spinning 2

INSERT INTO Sykkel (type, salID)
VALUES ('Master Fitness', 2),
        ('Master Fitness', 2),
        ('Master Fitness', 2),
        ('Master Fitness', 2),
        ('Master Fitness', 2),
        ('BodyBike', 1),
        ('BodyBike', 1),
        ('BodyBike', 1),
        ('BodyBike', 1),
        ('BodyBike', 1),


-- Sykler til Øya-Spinning 3

INSERT INTO Sykkel (type, salID)
VALUES ('Titan Life', 3),
         ('Titan Life', 3),
         ('Titan Life', 3),
         ('Titan Life', 3),
         ('Titan Life', 3);



-- Sykler til DRAG-Spinn 1

INSERT INTO Sykkel (type, salID)
VALUES ('BodyBike', 4),
        ('BodyBike', 4),
        ('BodyBike', 4),
        ('BodyBike', 4),
        ('BodyBike', 4),
        ('Titan Life', 4),
        ('Titan Life', 4),
        ('Titan Life', 4),
        ('Titan Life', 4),
        ('Titan Life', 4);


-- Sykler til DRAG-Spinn 2

INSERT INTO Sykkel (type, salID)
VALUES ('Master Fitness', 5),
        ('Master Fitness', 5),
        ('Master Fitness', 5),
        ('Master Fitness', 5),
        ('Master Fitness', 5),
        ('Master Fitness', 5),
        ('Master Fitness', 5),
        ('Master Fitness', 5);

