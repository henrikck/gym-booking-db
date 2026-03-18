# Brukerhistorie 2:
def book_gruppetime(con, brukerID, gruppetimeID):

    cursor = con.cursor() 

    query = ""

    with open("queries/get_gruppetime_by_id_and_group_by_sal_and_plasser.sql", "r", encoding="utf-8") as f:
        query = f.read()

    result = cursor.execute(query, (gruppetimeID,)).fetchone()
    if not result: 
        return False, 'Trening finnes ikke'
    gruppetimeID, plasser, aktive_bookinger = result

    action = """
        INSERT INTO Bookinger (brukerID, gruppetimeID, status)
        VALUES (?, ?, 'Registrert')
    """

    sjekk_query = """
        SELECT status
        FROM Bookinger
        WHERE brukerID = ? AND gruppetimeID = ?
    """

    finnes = cursor.execute(sjekk_query, (brukerID, gruppetimeID)).fetchone()

    if finnes:
        status = finnes[0]
        if status in ('Registrert', 'Innsjekket'):
            return False, f"Bruker {brukerID} har allerede booket gruppetime {gruppetimeID} med status '{status}'."
        elif status == 'Avmeldt':
            if plasser <= aktive_bookinger:
                return False, 'Det er ikke ledige plasser på gruppetimen.'
            oppdatering = """
                UPDATE Bookinger
                SET status = 'Registrert'
                WHERE brukerID = ? AND gruppetimeID = ?
                """
            cursor.execute(oppdatering, (brukerID, gruppetimeID))
            con.commit()
            return True, f"Bruker {brukerID} har re-booket gruppetime {gruppetimeID}."

    if plasser <= aktive_bookinger:
        return False, 'Det er ikke ledige plasser på gruppetimen.'
    else:
        try:
            cursor.execute(action, (brukerID, gruppetimeID))
            con.commit()
            return True, f"Booking gjennomført"
        except Exception as e:
            return False, "Det oppsto en feil under booking av gruppetime."

    