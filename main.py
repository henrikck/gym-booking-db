import sqlite3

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

# USECASE 2
def book_gruppetime(con, brukerID, gruppetimeID):

    query = """
        SELECT Gruppetime.gruppetimeID, Sal.plasser, COUNT(Bookinger.brukerID)
        FROM Gruppetime
        JOIN Bookinger ON Gruppetime.gruppetimeID = Bookinger.gruppetimeID
        JOIN Reservasjoner ON Gruppetime.gruppetimeID = Reservasjoner.gruppetimeID
        JOIN Sal ON Reservasjoner.salID = Sal.salID
        WHERE Gruppetime.gruppetimeID = ?
        GROUP BY Gruppetime.gruppetimeID
    """

    result = con.execute(query, (gruppetimeID,)).fetchone()
    if not result: print("Trening finnes ikke"); return
    gruppetimeID = result[0]

    action = """
        INSERT INTO Bookinger (brukerID, gruppetimeID)
        VALUES (?, ?)
    """

    if result[1] <= result[2]:
        print("Det er ikke ledige plasser på gruppetimen.")
        return
    else:
        con.execute(action, (brukerID, gruppetimeID))
    con.commit()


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
    SELECT Gruppetime.navn, Reservasjoner.dato, Reservasjoner.start_tid
    FROM Reservasjoner
    JOIN Gruppetime 
        ON Reservasjoner.gruppetimeID = Gruppetime.gruppetimeID
    WHERE strftime('%W', Reservasjoner.dato) = ?
      AND strftime('%Y', Reservasjoner.dato) = ?
    ORDER BY Reservasjoner.start_tid
    """

    cursor = con.cursor()

    year = start_dato.split("-")[0]

    for row in cursor.execute(query, (uke, year)):
        print(row)


        
def main():

    con = setup_database()

    while True:

        print("\n--- Treningssystem ---")
        print("1 Se sentre")
        print("2 Se gruppetimer")
        print("3 Book gruppetime")
        print("4 Avslutt")

        valg = input("Velg: ")

        if valg == "1":
            vis_sentre(con)

        elif valg == "2":
            vis_gruppetimer(con)

        elif valg == "3":
            brukerID = input("Bruker ID: ")
            gruppetimeID = input("Gruppetime ID: ")
            book_gruppetime(con, brukerID, gruppetimeID)
        
        elif valg == "4":
            print("Avslutter...")
            break

    con.close()

main()