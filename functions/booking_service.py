import functions.book_gruppetime as book_gruppetime
import functions.translator as translator
from datetime import datetime

def normaliser_tid(tid_str):
    tid_str = tid_str.strip()
    try:
        return datetime.strptime(tid_str, "%H:%M").strftime("%H:%M:%S")
    except ValueError:
        return datetime.strptime(tid_str, "%H:%M:%S").strftime("%H:%M:%S")

def book_gruppetime_fra_detaljer(con, epost, aktivitet, senter, dato, start_tid):
    cursor = con.cursor()

    brukerID = translator.epost_to_brukerID(con, epost)

    if brukerID is None:
        return

    query = ""
    with open("queries/find_gruppetime_by_senter_dato_tid_aktivitet.sql", "r") as f:
        query = f.read()

    senter = senter.strip()
    aktivitet = aktivitet.strip()
    dato = dato.strip()
    start_tid = normaliser_tid(start_tid)

    ## Forsøk på å resolve en bug
    print("DEBUG senter:", repr(senter), type(senter))
    print("DEBUG dato:", repr(dato), type(dato))
    print("DEBUG start_tid:", repr(start_tid), type(start_tid))
    print("DEBUG aktivitet:", repr(aktivitet), type(aktivitet))
    print("DEBUG query:", query)

        
    cursor.execute(query, (senter, dato, start_tid, aktivitet))


    result = cursor.fetchall()

    print("DEBUG result: ", result)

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
