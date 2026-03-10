INSERT INTO Senter (navn, adresse)
VALUES ('Gløshaugen Treningssenter', 'Chr. Frederiks gate 20 7030 Trondheim');

INSERT INTO Senter (navn, adresse)
VALUES ('Øya Treningssenter', 'Vangslundsgate 2 7030 Trondheim');

INSERT INTO Senter (navn, adresse)
VALUES ('Dragvoll Treningssenter', 'Loholt allé 81 7049 Trondheim');

INSERT INTO Senter (navn, adresse)
VALUES ('DMMH Treningssenter', 'Thrond Nergaards veg 7 7044 Trondheim');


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
