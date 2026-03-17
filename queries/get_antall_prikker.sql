SELECT COUNT(*) FROM Prikk
WHERE brukerID = ?
AND dato >= date('now', '-30 days')