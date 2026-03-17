-- Brukerhistorie 5:
SELECT DISTINCT Gruppetime.navn, Gruppetime.aktivitet, Senter.navn, Reservasjoner.dato, Reservasjoner.start_tid
FROM Bookinger 
JOIN Gruppetime ON Bookinger.gruppetimeID = Gruppetime.gruppetimeID
JOIN Reservasjoner ON Gruppetime.gruppetimeID = Reservasjoner.gruppetimeID
JOIN Sal ON Reservasjoner.salID = Sal.salID
JOIN Senter ON Sal.senterID = Senter.senterID
WHERE Bookinger.brukerID = ? AND Reservasjoner.dato >= ?