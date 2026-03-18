# Brukerhistorie 2:
def book_gruppetime(con, brukerID, gruppetimeID):

    cursor = con.cursor() 

    query = ""

    with open("queries/get_gruppetime_by_id_and_group_by_sal_and_plasser.sql", "r", encoding="utf-8") as f:
        query = f.read()

    result = cursor.execute(query, (gruppetimeID,)).fetchone()
    if not result: 
        print("Trening finnes ikke")
        return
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
            print(f"Bruker {brukerID} har allerede booket gruppetime {gruppetimeID} med status '{status}'.")
            return
        elif status == 'Avmeldt':
            if plasser <= aktive_bookinger:
                print("Det er ikke ledige plasser på gruppetimen.")
                return
            oppdatering = """
                UPDATE Bookinger
                SET status = 'Registrert'
                WHERE brukerID = ? AND gruppetimeID = ?
                """
            cursor.execute(oppdatering, (brukerID, gruppetimeID))
            print(f"Bruker {brukerID} har re-booket gruppetime {gruppetimeID}.")
            con.commit()
            return 

    if plasser <= aktive_bookinger:
        print("Det er ikke ledige plasser på gruppetimen.")
        return
    else:
        try:
            cursor.execute(action, (brukerID, gruppetimeID))
            print(f'Bruker {brukerID} har booket gruppetime {gruppetimeID}.')
            con.commit()
        except Exception as e:
            print(f"Kunne ikke booke gruppetime: {e}")

    return