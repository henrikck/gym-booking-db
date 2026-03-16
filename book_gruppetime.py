# USECASE 2
def book_gruppetime(con, brukerID, gruppetimeID):

    query = """
        SELECT Gruppetime.gruppetimeID, Sal.plasser, COUNT(Bookinger.brukerID)
        FROM Gruppetime
        LEFT JOIN Bookinger ON Gruppetime.gruppetimeID = Bookinger.gruppetimeID
        JOIN Reservasjoner ON Gruppetime.gruppetimeID = Reservasjoner.gruppetimeID
        JOIN Sal ON Reservasjoner.salID = Sal.salID
        WHERE Gruppetime.gruppetimeID = ?
        GROUP BY Gruppetime.gruppetimeID, Sal.plasser
    """

    result = con.execute(query, (gruppetimeID,)).fetchone()
    if not result: print("Trening finnes ikke"); return
    gruppetimeID = result[0]

    action = """
        INSERT INTO Bookinger (brukerID, gruppetimeID)
        VALUES (?, ?)
    """

    sjekk_query = """
        SELECT 1
        FROM Bookinger
        WHERE brukerID = ? AND gruppetimeID = ?
    """

    finnes = con.execute(sjekk_query, (brukerID, gruppetimeID)).fetchone()

    if finnes:
        print("Brukeren er allerede meldt på denne gruppetimen.")
        return

    if result[1] <= result[2]:
        print("Det er ikke ledige plasser på gruppetimen.")
        return
    else:
        try:
            con.execute(action, (brukerID, gruppetimeID))
            print(f'Bruker {brukerID} har booket gruppetime {gruppetimeID}.')
            con.commit()
        except Exception as e:
            print(f"Kunne ikke booke gruppetime: {e}")

    return

def vis_reservasjoner(con):
    
    query = """
        SELECT
        Reservasjoner.reservasjonID,
        Gruppetime.navn,
        Reservasjoner.dato,
        Reservasjoner.start_tid,
        Reservasjoner.slutt_tid
        FROM Reservasjoner
        JOIN Gruppetime ON Reservasjoner.gruppetimeID = Gruppetime.gruppetimeID
    """
    
    result = con.execute(query).fetchall()
    for row in result:
        print(row)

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
