import sqlite3
import konrad

def setup_database():
    con = sqlite3.connect("trening.db")
    cursor = con.cursor()
    
    cursor.execute("PRAGMA foreign_keys = OFF")  # Slå av temporarily

    # Slett alle tabeller
    cursor.execute("DROP TABLE IF EXISTS Bookinger")
    cursor.execute("DROP TABLE IF EXISTS Gruppetime")
    cursor.execute("DROP TABLE IF EXISTS Instruktor")
    cursor.execute("DROP TABLE IF EXISTS Reservasjoner")
    cursor.execute("DROP TABLE IF EXISTS Sykkel")
    cursor.execute("DROP TABLE IF EXISTS Sal")
    cursor.execute("DROP TABLE IF EXISTS Senter")
    cursor.execute("DROP TABLE IF EXISTS Bruker")
    # ... drop resten av tabellene

    cursor.execute("PRAGMA foreign_keys = ON")
    
    # Lag tabellene på nytt
    with open("create_tables.sql") as f:
        cursor.executescript(f.read())
    
    # Fyll med data
    with open("insert_data.sql") as f:
        cursor.executescript(f.read())
    
    con.commit()
    return con

def vis_sentre(con):
    cursor = con.cursor()

    for row in cursor.execute("SELECT * FROM Senter"):
        print(row)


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




def sjekk_in(con, brukerID, gruppetimeID):
    query = """
        SELECT status
        FROM Booking
        WHERE brukerID = ? AND gruppetimeID = ?
    """

    action = """
        UPDATE Booking
        SET status = 'Insjekket'
        WHERE brukerID = ? AND gruppetimeID = ?
    """

    booking = con.execute(query, (brukerID, gruppetimeID)).fetchone()

    if booking is None:
        return "Ingen booking funnet."
    
    status = booking[0]

    if status == 'Registrert':
        con.execute(action, (brukerID, gruppetimeID))
        con.commit()
        return f'{brukerID} er nå sjekket inn for gruppetime {gruppetimeID}'
    elif status == 'Insjekket':
        return f'{brukerID} er allerede sjekket inn for gruppetime {gruppetimeID}'
    else:
        return f'Booking for {brukerID} og gruppetime {gruppetimeID} har status {status}'



    # Brukstilfelle 4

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


        
def main():

    con = setup_database()

    # USECASES
    konrad.book_gruppetime(con, "1", "7")

    while True:

        print("\n--- Treningssystem ---")
        print("1 Se sentre")
        print("2 Se gruppetimer")
        print("3 Book gruppetime")
        print("4 Vis flest gruppetimer i måned")
        print("5  Vis økter i uke")
        print("6 Avslutt")

        valg = input("Velg: ")

        if valg == "1":
            vis_sentre(con)

        elif valg == "2":
            vis_gruppetimer(con)

        elif valg == "3":
            konrad.vis_reservasjoner(con)
            gruppetimeID = input("Velg gruppetime-nummer: ")
            brukerID = input("Bruker ID: ")
            konrad.book_gruppetime(con, brukerID, gruppetimeID)

        elif valg == "4":
            month = input("Skriv inn måned (MM): ")
            konrad.vis_flest_gruppetimer(con, month)
        
        elif valg == "5":
            start_dato = input("Startdato for uken (YYYY-MM-DD): ")
            uke = input("Ukenummer (01-53): ")
            vis_okter_uke(start_dato, uke, con)
        
        elif valg == "6":
            print("Avslutter...")
            break

    con.close()

main()