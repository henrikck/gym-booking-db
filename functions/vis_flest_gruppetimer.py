# Brukerhistorie 7:
def vis_flest_gruppetimer(con, month):

    cursor = con.cursor()

    query = ""

    with open("queries/vis_flest_gruppetimer.sql", "r", encoding="utf-8") as f:
        query = f.read()

    result = cursor.execute(query, (month, month))
    
    for row in result.fetchall():
        print(f"Bruker ID: {row[0]}, Navn: {row[1]}, Antall treninger: {row[2]}")