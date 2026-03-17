-- Brukerhistorie 2:
SELECT Gruppetime.gruppetimeID, Sal.plasser, COUNT(Bookinger.brukerID)
FROM Gruppetime
LEFT JOIN Bookinger ON Gruppetime.gruppetimeID = Bookinger.gruppetimeID AND Bookinger.status IN ('Registrert', 'Innsjekket')
JOIN Reservasjoner ON Gruppetime.gruppetimeID = Reservasjoner.gruppetimeID
JOIN Sal ON Reservasjoner.salID = Sal.salID
WHERE Gruppetime.gruppetimeID = ?
GROUP BY Gruppetime.gruppetimeID, Sal.plasser