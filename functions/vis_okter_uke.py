# Brukerhistorie 4
def vis_okter_uke(start_dato, uke, con):

    query = """
    SELECT 
        Gruppetime.navn,
        Reservasjoner.dato,
        Reservasjoner.start_tid
    FROM Reservasjoner
    JOIN Gruppetime 
        ON Reservasjoner.gruppetimeID = Gruppetime.gruppetimeID
    WHERE Reservasjoner.dato BETWEEN ? AND date(?, '+6 days')
    ORDER BY Reservasjoner.dato, Reservasjoner.start_tid
    """

    cursor = con.cursor()
    resultater = cursor.execute(query, (start_dato, start_dato)).fetchall()

    if not resultater:
        print(f"\nIngen treninger registrert i uke {uke}.")
        return

    print(f"\n{'='*45}")
    print(f"  Ukeplan - Uke {uke} ({start_dato} til sluttdato)")
    print(f"{'='*45}")
    print(f"{'Navn':<25} {'Dato':<12} {'Tid'}")
    print(f"{'-'*45}")

    for navn, dato, tid in resultater:
        print(f"{navn:<25} {dato:<12} {tid}")

    print(f"{'='*45}")
    print(f"Totalt {len(resultater)} trening(er) denne uken.\n")

