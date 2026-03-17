SELECT Gruppetime.gruppetimeID, Gruppetime.navn, Gruppetime.aktivitet,
        Instruktor.fornavn, Instruktor.etternavn
FROM Gruppetime
JOIN Instruktor
ON Gruppetime.instruktorID = Instruktor.instruktorID