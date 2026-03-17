# Brukerhistorie 2: 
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