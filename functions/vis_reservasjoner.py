# Brukerhistorie 2: 
def vis_reservasjoner(con):
    
    query = ""

    with open("queries/vis_reservasjoner.sql", "r", encoding="utf-8") as f:
        query = f.read()

    cursor = con.cursor()
    
    result = cursor.execute(query).fetchall()
    for row in result:
        print(row)