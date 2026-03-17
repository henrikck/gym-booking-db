# Brukerhistorie 1: 
def vis_gruppetimer(con):

    query = """
    SELECT Gruppetime.gruppetimeID, Gruppetime.navn, Gruppetime.aktivitet,
           Instruktor.fornavn, Instruktor.etternavn
    FROM Gruppetime
    JOIN Instruktor
    ON Gruppetime.instruktorID = Instruktor.instruktorID
    """

    cursor = con.cursor()

    for row in cursor.execute(query):
        print(row)