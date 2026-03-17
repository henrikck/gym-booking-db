SELECT 
    Gruppetime.navn,
    Reservasjoner.dato,
    Reservasjoner.start_tid,
    Senter.navn
FROM Reservasjoner
JOIN Gruppetime 
    ON Reservasjoner.gruppetimeID = Gruppetime.gruppetimeID
JOIN Sal ON Reservasjoner.salID = Sal.salID
JOIN Senter ON Senter.senterID = Sal.senterID
WHERE Reservasjoner.dato BETWEEN ? AND date(?, '+6 days')
ORDER BY Reservasjoner.dato, Reservasjoner.start_tid