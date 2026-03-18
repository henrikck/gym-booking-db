SELECT 
    Gruppetime.navn,
    Reservasjoner.dato,
    Reservasjoner.start_tid,
    Sal.navn AS sal_navn
FROM Reservasjoner
JOIN Gruppetime 
    ON Reservasjoner.gruppetimeID = Gruppetime.gruppetimeID
JOIN Sal ON Reservasjoner.salID = Sal.salID
WHERE Reservasjoner.dato BETWEEN ? AND date(?, '+6 days')
ORDER BY Reservasjoner.dato, Reservasjoner.start_tid