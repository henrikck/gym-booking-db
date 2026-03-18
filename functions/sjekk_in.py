import functions.translator as translator

def sjekk_in(con, epost, aktivitet, senter, dato, start_tid):
    
    cursor = con.cursor()

    brukerID = translator.epost_to_brukerID(con, epost)

    if brukerID is None:
        return "Fant ingen bruker med denne e-posten."
    
    # map aktivitet, senter, dato og starttid til riktig gruppetime.
    query = ""
    with open("queries/find_gruppetime_by_senter_dato_tid_aktivitet.sql", "r", encoding="utf-8") as f:
        query = f.read()

    cursor.execute(query, (senter, dato, start_tid, aktivitet))

    result = cursor.fetchall()

    if len(result) == 0:
        return f'Ingen gruppetime funnet for {senter} den {dato} kl. {start_tid}.'
    elif len(result) == 1:
        gruppetimeID = result[0][0]
    else:
        print("Flere gruppetimer funnet for denne tiden. Vennligst velg en av følgende:")

        for i, row in enumerate(result):
            print(f"{i+1}. GruppetimeID: {row[0]}. Navn: {row[1]}")

        valg = input("Vennligst skriv inn nummeret for gruppetimen du ønsker å sjekke inn på: ")

        if not valg.isdigit():
            return "Ugyldig input. Vennligst skriv inn et gyldig nummer."

        valg = int(valg)
        if valg < 1 or valg > len(result):
            return "Ugyldig valg. Vennligst skriv inn et gyldig nummer."
        
        gruppetimeID = result[valg - 1][0]

    query = """
        SELECT status
        FROM Bookinger
        WHERE brukerID = ? AND gruppetimeID = ?
    """

    action = """
        UPDATE Bookinger
        SET status = 'Innsjekket'
        WHERE brukerID = ? AND gruppetimeID = ?
    """

    booking = cursor.execute(query, (brukerID, gruppetimeID)).fetchone()

    if booking is None:
        return "Ingen booking funnet."
    
    status = booking[0]

    if status == 'Registrert':
        cursor.execute(action, (brukerID, gruppetimeID))
        con.commit()
        return f'{epost} er nå sjekket inn for gruppetime {gruppetimeID}'
    elif status == 'Innsjekket':
        return f'{epost} er allerede sjekket inn for gruppetime {gruppetimeID}'
    else:
        return f'Booking for {brukerID} og gruppetime {gruppetimeID} har status {status}'