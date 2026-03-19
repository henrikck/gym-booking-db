SELECT Bookinger.brukerID, Bruker.navn, COUNT(Bookinger.brukerID)
FROM Bookinger
JOIN Gruppetime ON Bookinger.gruppetimeID = Gruppetime.gruppetimeID
JOIN Reservasjoner ON Gruppetime.gruppetimeID = Reservasjoner.gruppetimeID
JOIN Bruker ON Bookinger.brukerID = Bruker.brukerID
WHERE strftime('%m', Reservasjoner.dato) = ?
GROUP BY Bookinger.brukerID
HAVING COUNT(Bookinger.brukerID) = (
    SELECT MAX(antall)
    FROM (
        SELECT COUNT(Bookinger.brukerID) as antall
        FROM Bookinger
        JOIN Reservasjoner ON Bookinger.gruppetimeID = Reservasjoner.gruppetimeID
        WHERE strftime('%m', Reservasjoner.dato) = ?
        GROUP BY Bookinger.brukerID
    )
)