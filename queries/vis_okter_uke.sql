SELECT 
    Gruppetime.navn,
    Reservasjoner.dato,
    Reservasjoner.start_tid
FROM Reservasjoner
JOIN Gruppetime 
    ON Reservasjoner.gruppetimeID = Gruppetime.gruppetimeID
WHERE Reservasjoner.dato BETWEEN ? AND date(?, '+6 days')
ORDER BY Reservasjoner.dato, Reservasjoner.start_tid