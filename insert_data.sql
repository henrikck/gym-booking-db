INSERT INTO Senter (navn, adresse)
VALUES ('Gløshaugen Treningssenter', 'Trondheim');

INSERT INTO Sal (navn, plasser, senterID)
VALUES ('Spinningsal', 30, 1);

INSERT INTO Instruktor (fornavn, etternavn)
VALUES ('Ola', 'Nordmann');

INSERT INTO Gruppetime (navn, aktivitet, instruktorID)
VALUES ('Morning Spin', 'Spinning', 1);

INSERT INTO Bruker (navn, fodselsdato, epost, telefonnummer, medlemskap)
VALUES ('Per Hansen', '1999-05-10', 'per@mail.com', '99999999', 1);

INSERT INTO Sykkel (type, salID)
VALUES ('BodyBike', 1);
