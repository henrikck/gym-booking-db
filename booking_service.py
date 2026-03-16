import book_gruppetime
import translator

def book_gruppetime_fra_detaljer(con, epost, aktivitet, senter, dato, start_tid):
    cursor = con.cursor()

    brukerID = translator.epost_to_brukerID(con, epost)

    if brukerID is None:
        return f'Ingen bruker funnet med epost {epost}.'

    query = """
            SELECT Gruppetime.gruppetimeID, Gruppetime.navn
            FROM Gruppetime
            JOIN Reservasjoner ON Gruppetime.gruppetimeID = Reservasjoner.gruppetimeID
            JOIN Sal ON Reservasjoner.salID = Sal.salID
            JOIN Senter ON Sal.senterID = Senter.senterID
            WHERE Senter.navn = ? AND Reservasjoner.dato = ? AND Reservasjoner.start_tid = ? AND Gruppetime.aktivitet = ?
            """
    
    cursor.execute(query, (senter, dato, start_tid, aktivitet))

    result = cursor.fetchall()

    if len(result) == 0:
        return f'Ingen gruppetime funnet for {senter} den {dato} kl. {start_tid}.'
    
    if len(result) == 1:
        return book_gruppetime.book_gruppetime(con, brukerID, result[0][0])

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

    return book_gruppetime.book_gruppetime(con, brukerID, valgt_gruppetimeID)
