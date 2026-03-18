# Brukerhistorie 6: 
import functions.translator as translator

def svarteliste_bruker(epost, con):

    cursor = con.cursor()

    bruker_id = translator.epost_to_brukerID(con, epost)

    if bruker_id is None:
        print("Fant ingen bruker med denne e-posten.")
        return

    query = ""

    with open("queries/sjekk_svarteliste.sql", "r", encoding="utf-8") as f:
        query = f.read()

    allerede_svartelistet = cursor.execute(query, (bruker_id,)).fetchone()

    if allerede_svartelistet:
        print(f"\nBrukeren er allerede svartelistet til: {allerede_svartelistet[0]}")
        return

    with open("queries/get_antall_prikker.sql", "r", encoding="utf-8") as f:
        query = f.read()

    antall_prikker = cursor.execute(query, (bruker_id,)).fetchone()[0]

    print(f"\nAntall prikker siste 30 dager: {antall_prikker}")

    action = """
            INSERT INTO Svarteliste (brukerID, start_dato, slutt_dato)
            VALUES (?, date('now'), date('now', '+30 days'))
        """
    
    if antall_prikker >= 3:
        cursor.execute(action, (bruker_id,))
        con.commit()
        print(f"Bruker '{epost}' er nå svartelistet i 30 dager.")
    else:
        print(f"Ikke nok prikker ({antall_prikker}/3) – ingen svartelisting.")