# Brukerhistorie 7:
def vis_flest_gruppetimer(con, month):

    query = """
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
                GROUP BY Bookinger.brukerID
            )
        )
    """

    result = con.execute(query, (month,))
    for row in result:
        print(f"Bruker ID: {row[0]}, Navn: {row[1]}, Antall treninger: {row[2]}")