def sjekk_in(con, brukerID, gruppetimeID):
    query = """
        SELECT status
        FROM Bookinger
        WHERE brukerID = ? AND gruppetimeID = ?
    """

    action = """
        UPDATE Bookinger
        SET status = 'Innsjekket'
        WHERE brukerID = ? AND gruppetimeID = ?
    """

    cursor = con.cursor()

    booking = cursor.execute(query, (brukerID, gruppetimeID)).fetchone()

    if booking is None:
        return "Ingen booking funnet."
    
    status = booking[0]

    if status == 'Registrert':
        cursor.execute(action, (brukerID, gruppetimeID))
        con.commit()
        return f'{brukerID} er nå sjekket inn for gruppetime {gruppetimeID}'
    elif status == 'Innsjekket':
        return f'{brukerID} er allerede sjekket inn for gruppetime {gruppetimeID}'
    else:
        return f'Booking for {brukerID} og gruppetime {gruppetimeID} har status {status}'