SELECT Gruppetime.gruppetimeID, Gruppetime.navn
FROM Gruppetime
JOIN Reservasjoner ON Gruppetime.gruppetimeID = Reservasjoner.gruppetimeID
JOIN Sal ON Reservasjoner.salID = Sal.salID
JOIN Senter ON Sal.senterID = Senter.senterID
WHERE Senter.navn = ? AND Reservasjoner.dato = ? AND Reservasjoner.start_tid = ? AND Gruppetime.aktivitet = ?