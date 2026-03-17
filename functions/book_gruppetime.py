# Brukerhistorie 2:
def book_gruppetime(con, brukerID, gruppetimeID):

    cursor = con.cursor() 

    query = ""

    with open("queries/get_gruppetime_by_id_and_group_by_sal_and_plasser.sql", "r") as f:
        query = f.read()

    result = cursor.execute(query, (gruppetimeID,)).fetchone()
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

    finnes = cursor.execute(sjekk_query, (brukerID, gruppetimeID)).fetchone()

    if finnes:
        print("Brukeren er allerede meldt på denne gruppetimen.")
        return

    if result[1] <= result[2]:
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