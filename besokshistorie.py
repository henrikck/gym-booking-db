def vis_besokshistorie(con, brukerID, fra_dato):
    query = """
        SELECT DISTINCT Gruppetime.navn, Gruppetime.aktivitet, Senter.navn, Reservasjoner.dato, Reservasjoner.start_tid
        FROM Bookinger 
        JOIN Gruppetime ON Bookinger.gruppetimeID = Gruppetime.gruppetimeID
        JOIN Reservasjoner ON Gruppetime.gruppetimeID = Reservasjoner.gruppetimeID
        JOIN Sal ON Reservasjoner.salID = Sal.salID
        JOIN Senter ON Sal.senterID = Senter.senterID
        WHERE Bookinger.brukerID = ? AND Reservasjoner.dato >= ?
        """
    

    cursor = con.cursor()

    treninger = cursor.execute(query, (brukerID, str(fra_dato))).fetchall()

    if not treninger:
        return f'Ingen besøk funnet for bruker {brukerID} fra denne datoen.'
    
    out = f'Besøkshistorikk for bruker {brukerID}:\n'

    for i in range(len(treninger)):
        trening = treninger[i]
        out += f"{i+1}. {trening[0]} ({trening[1]}) på {trening[2]} den {trening[3]} kl. {trening[4]}\n"

    
    return out