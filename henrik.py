# Brukstilfelle 4

def vis_okter_uke(start_dato, uke, con):

    query = """
    SELECT Gruppetime.navn, Reservasjoner.dato, Reservasjoner.start_tid
    FROM Reservasjoner
    JOIN Gruppetime 
        ON Reservasjoner.gruppetimeID = Gruppetime.gruppetimeID
    WHERE strftime('%W', Reservasjoner.dato) = ?
      AND strftime('%Y', Reservasjoner.dato) = ?
    ORDER BY Reservasjoner.start_tid
    """

    cursor = con.cursor()

    year = start_dato.split("-")[0]

    for row in cursor.execute(query, (uke, year)):
        print(row)