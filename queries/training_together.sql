-- Brukerhistrorie 9:
Select A.epost As student_1, B.epost As student_2, COUNT(*) As Antall_felles
FROM Besok AS BA

JOIN Besok AS BB
    ON  BA.senterID = BB.senterID
    AND BA.dato     = BB.dato
    AND BA.brukerID < BB.brukerID
    AND BA.innsjekkingsTid = BB.innsjekkingsTid

JOIN Bruker AS A ON BA.brukerID = A.brukerID
JOIN Bruker AS B ON BB.brukerID = B.brukerID
GROUP BY A.epost, B.epost
ORDER BY antall_felles DESC;