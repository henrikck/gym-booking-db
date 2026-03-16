PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS Senter(
    senterID INTEGER PRIMARY KEY AUTOINCREMENT,
    navn VARCHAR(50) NOT NULL,
    adresse VARCHAR(100) NOT NULL
);


CREATE TABLE IF NOT EXISTS Sal(
    salID INTEGER PRIMARY KEY AUTOINCREMENT,
    navn VARCHAR(50) NOT NULL,
    plasser INTEGER NOT NULL,
    senterID INTEGER NOT NULL,
    FOREIGN KEY (senterID) REFERENCES Senter(senterID)
);


CREATE TABLE IF NOT EXISTS Sykkel(
    sykkelID INTEGER PRIMARY KEY AUTOINCREMENT,
    type VARCHAR(50) NOT NULL,
    salID INTEGER NOT NULL,
    FOREIGN KEY (salID) REFERENCES Sal(salID)
);


CREATE TABLE IF NOT EXISTS Tredemolle(
    tredemolleID INTEGER PRIMARY KEY AUTOINCREMENT,
    produsent VARCHAR(50) NOT NULL,
    maks_hastighet INTEGER NOT NULL,
    stigning INTEGER NOT NULL,
    salID INTEGER NOT NULL,
    FOREIGN KEY (salID) REFERENCES Sal(salID)
);

CREATE TABLE IF NOT EXISTS Idrettslag(
    idrettslagID INTEGER PRIMARY KEY,
    navn VARCHAR(50) NOT NULL
);

CREATE TABLE IF NOT EXISTS Reservasjoner (
    reservasjonID INTEGER PRIMARY KEY AUTOINCREMENT,
    dato DATE NOT NULL,
    start_tid TIME NOT NULL,
    slutt_tid TIME NOT NULL,
    salID INTEGER NOT NULL,
    idrettslagID INTEGER,
    gruppetimeID INTEGER,

    FOREIGN KEY (salID) REFERENCES Sal(salID),
    FOREIGN KEY (idrettslagID) REFERENCES Idrettslag(idrettslagID),
    FOREIGN KEY (gruppetimeID) REFERENCES Gruppetime(gruppetimeID),

    CHECK (
        (idrettslagID IS NOT NULL AND gruppetimeID IS NULL)
        OR
        (idrettslagID IS NULL AND gruppetimeID IS NOT NULL)
    ), 

    CHECK (slutt_tid > start_tid)
	
);


CREATE TABLE IF NOT EXISTS Instruktor (
    instruktorID INTEGER PRIMARY KEY AUTOINCREMENT,
    fornavn VARCHAR(50) NOT NULL,
    etternavn VARCHAR(50) NOT NULL
);

CREATE TABLE IF NOT EXISTS Gruppetime (
    gruppetimeID INTEGER PRIMARY KEY AUTOINCREMENT,
    navn VARCHAR(50) NOT NULL,
    aktivitet VARCHAR(100) NOT NULL,
    instruktorID INTEGER NOT NULL,
    FOREIGN KEY (instruktorID) REFERENCES Instruktor(instruktorID)
);


CREATE TABLE IF NOT EXISTS Bruker (
    brukerID INTEGER PRIMARY KEY AUTOINCREMENT,
    navn VARCHAR(50) NOT NULL,
    fodselsdato DATE NOT NULL,
    epost VARCHAR(100) NOT NULL UNIQUE,
    telefonnummer VARCHAR(20) NOT NULL,
    medlemskap BOOLEAN NOT NULL DEFAULT FALSE
);

CREATE TABLE IF NOT EXISTS Bookinger (
    gruppetimeID INTEGER NOT NULL,
    brukerID INTEGER NOT NULL,
    status VARCHAR(50),

    PRIMARY KEY (gruppetimeID, brukerID),

    FOREIGN KEY (gruppetimeID) REFERENCES Gruppetime(gruppetimeID),
    FOREIGN KEY (brukerID) REFERENCES Bruker(brukerID),
    CHECK (status IN ('Registrert', 'Innsjekket', 'Avmeldt'))
);


CREATE TABLE IF NOT EXISTS Garderobe(
   garderobeID INTEGER PRIMARY KEY AUTOINCREMENT,
   dusj INTEGER NOT NULL DEFAULT 0,
   badstue INTEGER NOT NULL DEFAULT 0,
   senterID INTEGER NOT NULL,
   FOREIGN KEY (senterID) REFERENCES Senter(senterID) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS TimeSlot(
   timeSlotID INTEGER PRIMARY KEY AUTOINCREMENT,
   dag INTEGER NOT NULL CHECK (dag BETWEEN 1 AND 7),
   startTime TIME NOT NULL,
   endTime TIME NOT NULL,
   UNIQUE(dag, startTime, endTime),
   CHECK (startTime < endTime)
);

CREATE TABLE IF NOT EXISTS Aapningstid(
   senterID INTEGER NOT NULL,
   timeSlotID INTEGER NOT NULL,
   PRIMARY KEY (senterID, timeSlotID),
   FOREIGN KEY (senterID) REFERENCES Senter(senterID) ON DELETE CASCADE,
   FOREIGN KEY (timeSlotID) REFERENCES TimeSlot(timeSlotID)
);

CREATE TABLE IF NOT EXISTS Bemanningstid(
   senterID INTEGER NOT NULL,
   timeSlotID INTEGER NOT NULL,
   PRIMARY KEY (senterID, timeSlotID),
   FOREIGN KEY (senterID) REFERENCES Senter(senterID) ON DELETE CASCADE,
   FOREIGN KEY (timeSlotID) REFERENCES TimeSlot(timeSlotID)
);

CREATE TABLE IF NOT EXISTS Prikk (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    brukerID INTEGER NOT NULL,
    dato DATE NOT NULL,
    tid TIME NOT NULL,
    UNIQUE (brukerID, dato, tid),

    FOREIGN KEY (brukerID) REFERENCES Bruker(brukerID)
);

CREATE TABLE IF NOT EXISTS Besok (
    brukerID INTEGER NOT NULL,
    dato DATE NOT NULL,
    innsjekkingsTid TIME NOT NULL,
    utsjekksTid TIME,
    senterID INTEGER NOT NULL,
    PRIMARY KEY (brukerID, dato, innsjekkingsTid),
    FOREIGN KEY (brukerID) REFERENCES Bruker(brukerID),
    FOREIGN KEY (senterID) REFERENCES Senter(senterID),
    CHECK (utsjekksTid > innsjekkingsTid OR utsjekksTid IS NULL)
);



CREATE TABLE IF NOT EXISTS Svarteliste (
    svartelisteID   INTEGER PRIMARY KEY AUTOINCREMENT,
    brukerID        INTEGER NOT NULL,
    start_dato      DATE NOT NULL,
    slutt_dato      DATE NOT NULL,
    FOREIGN KEY (brukerID) REFERENCES Bruker(brukerID)
);