import sqlite3

def setup_database(con):
    
    cursor = con.cursor()

    cursor.execute("PRAGMA foreign_keys = ON")

    with open("create_tables.sql") as f:
        con.executescript(f.read())

    with open("insert_data.sql") as f:
        con.executescript(f.read())

    con.commit()
    return con

def vis_sentre(con):
    cursor = con.cursor()

    for row in cursor.execute("SELECT * FROM Senter"):
        print(row)


def vis_gruppetimer(con):

    query = """
    SELECT Gruppetime.navn, Gruppetime.aktivitet,
           Instruktor.fornavn, Instruktor.etternavn
    FROM Gruppetime
    JOIN Instruktor
    ON Gruppetime.instruktorID = Instruktor.instruktorID
    """

    cursor = con.cursor()

    for row in cursor.execute(query):
        print(row)


def book_gruppetime(con, brukerID, senter_navn, gruppetime_navn):

    query = """
        SELECT gruppetimeID
        FROM gruppetime JOIN reservarsjoner ON gruppetime.gruppetimeID = reservarsjoner.gruppetimeID
        JOIN sal ON reservasjoner.salID = sal.salID
        JOIN senter ON sal.senterID = senter.senterID
        WHERE senter.navn = ? AND gruppetime.navn = ?
    """

    result = con.execute(query, (senter_navn, gruppetime_navn))
    if not result.fetchone()[0] : print("Trening finnes ikke"); return
    gruppetimeID = result.fetchone()[0]

    action = """
        INSERT INTO Booking (brukerID, gruppetimeID)
        VALUES (?, ?)
    """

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

    con = sqlite3.connect("trening.db")
    # con = setup_database(con)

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
            senter_navn = input("Senter: ")
            gruppetime_navn = input("Gruppetime: ")
            book_gruppetime(con, brukerID, senter_navn, gruppetime_navn)

    con.close()

main()