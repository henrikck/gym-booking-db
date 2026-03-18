# Brukerhistorie 4
def vis_okter_uke(start_dato, uke, con):

    query = ""

    with open("queries/vis_okter_uke.sql", "r", encoding="utf-8") as f:
        query = f.read()

    cursor = con.cursor()

    resultater = cursor.execute(query, (start_dato, start_dato)).fetchall()

    if not resultater:
        print(f"\nIngen treninger registrert i uke {uke}.")
        return

    print(f"\n{'='*66}")
    print(f"  Ukeplan - Uke {uke} ({start_dato} til sluttdato)")
    print(f"{'='*66}")
    print(f"{'Navn':<25} {'Dato':<12} {'Tid':<8} {'Senter'}")
    print(f"{'-'*66}")

    for navn, dato, tid, senter in resultater:
        print(f"{navn:<25} {dato:<12} {tid:<8} {senter}")

    print(f"{'='*66}")
    print(f"Totalt {len(resultater)} trening(er) denne uken.\n")