# Brukerhistorie 4
def vis_okter_uke(start_dato, uke, con):

    query = ""

    with open("queries/vis_okter_uke.sql", "r") as f:
        query = f.read()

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