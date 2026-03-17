import sqlite3
import functions.booking_service as booking_service
import book_gruppetime
import translator
import functions.besokshistorie as besokshistorie

from svarteliste_bruker import svarteliste_bruker
from vis_okter_uke import vis_okter_uke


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
    cursor.execute("DROP TABLE IF EXISTS Svarteliste")  
    cursor.execute("DROP TABLE IF EXISTS Prikk") 
    cursor.execute("DROP TABLE IF EXISTS Tredemolle")
    cursor.execute("DROP TABLE IF EXISTS Idrettslag")
    cursor.execute("DROP TABLE IF EXISTS Garderobe")
    cursor.execute("DROP TABLE IF EXISTS TimeSlot")
    cursor.execute("DROP TABLE IF EXISTS Aapningstid")
    cursor.execute("DROP TABLE IF EXISTS Bemanningstid")
    cursor.execute("DROP TABLE IF EXISTS Besok")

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
        FROM Bookinger
        WHERE brukerID = ? AND gruppetimeID = ?
    """

    action = """
        UPDATE Bookinger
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

        
def main():

    con = setup_database()

    # USECASES
    book_gruppetime.book_gruppetime(con, "1", "7")

    while True:

        print("\n--- Treningssystem ---")
        print("1 Se sentre")
        print("2 Se gruppetimer")
        print("3 Book gruppetime")
        print("4 Vis flest gruppetimer i måned")
        print("5 Vis besøkshistorie")
        print("6 Vis økter i uke")
        print("7 Svarteliste bruker")
        print("8 Avslutt")


        valg = input("Velg: ")

        if valg == "1":
            vis_sentre(con)

        elif valg == "2":
            vis_gruppetimer(con)

        elif valg == "3":
            book_gruppetime.vis_reservasjoner(con)
            epost = input("E-post: ")
            aktivitet = input("Type aktivitet: ")
            senter = input("Senter: ")
            dato = input("Dato (YYYY-MM-DD): ")
            start_tid = input("Starttid (HH:MM): ")
            print(booking_service.book_gruppetime_fra_detaljer(con, epost, aktivitet, senter, dato, start_tid))

        elif valg == "4":
            month = input("Skriv inn måned (MM): ")
            book_gruppetime.vis_flest_gruppetimer(con, month)
        
        elif valg == "5":
            epost = input("E-post: ")
            brukerID = translator.epost_to_brukerID(con, epost)
            print(besokshistorie.vis_besokshistorie(con, brukerID, input("Fra dato (YYYY-MM-DD): ")))
            
        elif valg == "6":

            start_dato = input("Startdato for uken (YYYY-MM-DD): ")
            uke = input("Ukenummer (01-53): ")
            vis_okter_uke(start_dato, uke, con)

        elif valg == "7":
            epost = input("E-post til bruker som skal svartelistes: ")
            svarteliste_bruker(epost, con)
        
        elif valg == "8":

            print("Avslutter...")
            break

    con.close()

main()