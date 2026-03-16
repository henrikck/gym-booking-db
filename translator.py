def epost_to_brukerID(con, epost):
    cursor = con.cursor()

    query = """
        SELECT brukerID
        FROM Bruker
        WHERE epost LIKE ?
    """

    cursor.execute(query, (epost,))

    result = cursor.fetchone()

    if result is None:
        print(f'Ingen bruker funnet med epost {epost}.')
        return None
    
    return result[0]