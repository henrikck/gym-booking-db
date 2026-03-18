# Brukerhistorie 5:
def vis_besokshistorie(con, brukerID, fra_dato):
    query = ""

    with open("queries/vis_besokshistorie.sql", "r", encoding="utf-8") as f:
        query = f.read()
    
    cursor = con.cursor()

    treninger = cursor.execute(query, (brukerID, str(fra_dato))).fetchall()

    if not treninger:
        return f'Ingen besøk funnet for bruker {brukerID} fra denne datoen.'
    
    out = f'Besøkshistorikk for bruker {brukerID}:\n'

    for i in range(len(treninger)):
        trening = treninger[i]
        out += f"{i+1}. {trening[0]} ({trening[1]}) på {trening[2]} den {trening[3]} kl. {trening[4]}\n"

    
    return out