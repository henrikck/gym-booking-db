def svarteliste_bruker(epost, con):

    cursor = con.cursor()

    bruker = cursor.execute(
        "SELECT brukerID FROM Bruker WHERE epost = ?", (epost,)
    ).fetchone()

    if not bruker:
        print(f"\nFinner ingen bruker med e-post: {epost}")
        return

    bruker_id = bruker[0]

    allerede_svartelistet = cursor.execute("""
        SELECT slutt_dato FROM Svarteliste
        WHERE brukerID = ?
          AND slutt_dato >= date('now')
    """, (bruker_id,)).fetchone()

    if allerede_svartelistet:
        print(f"\nBrukeren er allerede svartelistet til: {allerede_svartelistet[0]}")
        return

    antall_prikker = cursor.execute("""
        SELECT COUNT(*) FROM Prikk
        WHERE brukerID = ?
          AND dato >= date('now', '-30 days')
    """, (bruker_id,)).fetchone()[0]

    print(f"\nAntall prikker siste 30 dager: {antall_prikker}")

    if antall_prikker >= 3:
        cursor.execute("""
            INSERT INTO Svarteliste (brukerID, start_dato, slutt_dato)
            VALUES (?, date('now'), date('now', '+30 days'))
        """, (bruker_id,))
        con.commit()
        print(f"Bruker '{epost}' er nå svartelistet i 30 dager.")
    else:
        print(f"Ikke nok prikker ({antall_prikker}/3) – ingen svartelisting.")