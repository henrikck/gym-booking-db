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
        SELECT *
        FROM Booking
        WHERE brukerID = ? AND gruppetimeID = ?
    """

    action = """
        UPDATE Booking
        SET status = 'Insjekket'
        WHERE brukerID = ? AND gruppetimeID = ?
    """

    booking = con.execute(query, (brukerID, gruppetimeID)).fetchone()

    status = booking[0]

    if booking is None:
        print("Ingen booking funnet.")
        return
    
    if status == 'Registrert':
        con.execute(action, (brukerID, gruppetimeID))
        return f'{brukerID} er nå sjekket inn for gruppetime {gruppetimeID}'
    elif status == 'Insjekket':
        return f'{brukerID} er allerede sjekket inn for gruppetime {gruppetimeID}'
    else:
        return f'Booking for {brukerID} og gruppetime {gruppetimeID} har status {status}'

def main():

    con = sqlite3.connect("trening.db")
    # setup_database(con)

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