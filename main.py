import sqlite3
import functions.booking_service as booking_service
import functions.book_gruppetime as book_gruppetime
import functions.translator as translator
import functions.besokshistorie as besokshistorie
import functions.vis_gruppetimer as vis_gruppetimer
import functions.svarteliste_bruker as svarteliste_bruker
import functions.vis_okter_uke as vis_okter_uke
import functions.vis_reservasjoner as vis_reservasjoner
import functions.vis_flest_gruppetimer as vis_flest_gruppetimer
import functions.sjekk_in as sjekk_in


def setup_database():
    con = sqlite3.connect("trening.db")
    cursor = con.cursor()
    
    cursor.execute("PRAGMA foreign_keys = OFF;")  # Slå av temporarily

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
    with open("create_tables.sql", encoding="utf-8") as f:
        cursor.executescript(f.read())
    
    # Fyll med data
    with open("insert_data.sql", encoding="utf-8") as f:
        cursor.executescript(f.read())
    
    con.commit()
    return con

        
def main():

    con = setup_database()

    while True:

        print("\n--- Treningssystem ---")
        print("1 Se gruppetimer")
        print("2 Book gruppetime")
        print("3 Register oppmøte")
        print("4 Vis økter i uke")
        print("5 Vis besøkshistorie")
        print("6 Svarteliste bruker")
        print("7 Vis flest gruppetimer i måned")
        print("8 Vis hvem som har trent sammen")
        print("q Avslutt")


        valg = input("Velg: ")

        # Brukerhistorie 1: tester at gruppetimene vi har lagt inn i databasen vises korrekt
        if valg == "1":
            vis_gruppetimer.vis_gruppetimer(con)

        # Brukerhistorie 2: tester at en bruker kan booke en gruppetime 
        elif valg == "2":
            epost = input("E-post: ")
            aktivitet = input("Type aktivitet: ")
            senter = input("Senter: ")
            dato = input("Dato (YYYY-MM-DD): ")
            start_tid = input("Starttid (HH:MM): ")
            print(booking_service.book_gruppetime_fra_detaljer(con, epost, aktivitet, senter, dato, start_tid))

        # Brukerhistorie 3: Registrere oppmøte for en gruppetime
        elif valg == "3":
            epost = input("E-post: ")
            aktivitet = input("Type aktivitet: ")
            senter = input("Senter: ")
            dato = input("Dato (YYYY-MM-DD): ")
            start_tid = input("Starttid (HH:MM): ")
            print(sjekk_in.sjekk_in(con, epost, aktivitet, senter, dato, start_tid))

        # Brukerhistorie 4: Viser alle økter for en gitt uke
        elif valg == "4":
            start_dato = input("Startdato for uken (YYYY-MM-DD): ")
            uke = input("Ukenummer (01-53): ")
            vis_okter_uke.vis_okter_uke(start_dato, uke, con)

        # Brukerhistorie 5: Viser besøkshistorie for en gitt bruker
        elif valg == "5":
            epost = input("E-post: ")
            brukerID = translator.epost_to_brukerID(con, epost)
            print(besokshistorie.vis_besokshistorie(con, brukerID, input("Fra dato (YYYY-MM-DD): ")))
        
        # Brukerhistorie 6: Svarteliste en bruker
        elif valg == "6":
            epost = input("E-post til bruker som skal svartelistes: ")
            svarteliste_bruker.svarteliste_bruker(epost, con)

        # Brukerhistorie 7: Viser hvem som har booket flest gruppetimer i en gitt måned
        elif valg == "7":
            month = input("Skriv inn måned (MM): ")
            vis_flest_gruppetimer.vis_flest_gruppetimer(con, month)

        
        # Brukerhistrorie 8: Viser hvem som trener sammen
        elif valg == "8":
            with open("queries/training_together.sql", "r", encoding="utf-8") as f:
                query = f.read()
            
            results = con.execute(query).fetchall()
            
            if not results:
                print("Ingen par funnet som har trent sammen.")
            else:
                print(f"\n{'Student 1':<35} {'Student 2':<35} {'Felles treninger'}")
                print("-" * 80)
                for row in results:
                    print(f"{row[0]:<35} {row[1]:<35} {row[2]}")

        
        
        elif valg == "q":
            print("Avslutter...")
            break

    con.close()

main()