import functions.book_gruppetime as book_gruppetime
import functions.translator as translator


def book_gruppetime_fra_detaljer(con, epost, aktivitet, senter, dato, start_tid):
    cursor = con.cursor()

    brukerID = translator.epost_to_brukerID(con, epost)

    if brukerID is None:
        return
    
    sjekk_svarte = cursor.execute("""
                                    SELECT slutt_dato
                                    FROM Svarteliste
                                    WHERE brukerID = ? AND slutt_dato >= DATE('now')
                                  """, (brukerID,)) 
    
    result = sjekk_svarte.fetchone()

    if result:
        return f'Brukeren er svartelistet og kan ikke booke før {result[0]}'

    query = ""
    with open("queries/find_gruppetime_by_senter_dato_tid_aktivitet.sql", "r", encoding="utf-8") as f:
        query = f.read()

        
    cursor.execute(query, (senter, dato, start_tid, aktivitet))

    result = cursor.fetchall()

    if len(result) == 0:
        return f'Ingen gruppetime funnet for {senter} den {dato} kl. {start_tid}.'
    
    if len(result) == 1:
        ok, melding = book_gruppetime.book_gruppetime(con, brukerID, result[0][0])
        if ok:
            return f'Booking gjennomført for {epost} på gruppetime {result[0][0]} ({senter}).'
        else:
            return melding

    print("Flere gruppetimer funnet for denne tiden. Vennligst velg en av følgende:")

    for i, row in enumerate(result):
        print(f"{i+1}. GruppetimeID: {row[0]}. Navn: {row[1]}")

    valg = input("Vennligst skriv inn nummeret for gruppetimen du ønsker å booke: ")

    if not valg.isdigit():
        return "Ugyldig input. Vennligst skriv inn et gyldig nummer."

    valg = int(valg)
    if valg < 1 or valg > len(result):
        return "Ugyldig valg. Vennligst skriv inn et gyldig nummer."
    
    valgt_gruppetimeID = result[valg - 1][0]

    ok, melding =  book_gruppetime.book_gruppetime(con, brukerID, valgt_gruppetimeID)

    if ok:
        return f'Booking gjennomført for {epost} på gruppetime {valgt_gruppetimeID} ({senter}).'
    else:
        return melding