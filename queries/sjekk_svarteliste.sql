SELECT slutt_dato 
FROM Svarteliste
WHERE brukerID = ?
AND slutt_dato >= date('now')