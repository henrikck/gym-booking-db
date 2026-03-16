SELECT Bruker.epost, Bookinger.status, Reservasjoner.dato, Reservasjoner.start_tid
FROM Bruker
JOIN Bookinger ON Bruker.brukerID = Bookinger.brukerID
JOIN Reservasjoner ON Bookinger.gruppetimeID = Reservasjoner.gruppetimeID
ORDER BY Reservasjoner.dato, Reservasjoner.start_tid

SELECT COUNT(*) 
FROM Prikk
WHERE brukerID = (SELECT brukerID FROM Bruker WHERE epost = ?)
  AND dato >= date('now', '-30 days')



INSERT INTO Svarteliste (brukerID, start_dato, slutt_dato)
VALUES (
    (SELECT brukerID FROM Bruker WHERE epost = ?),
    date('now'),
    date('now', '+30 days')
)
