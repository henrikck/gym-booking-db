# Brukerhistorie 2: 
def vis_reservasjoner(con):
    
    query = ""

    with open("queries/vis_reservasjoner.sql", "r") as f:
        query = f.read()

    cursor = con.cursor()
    
    result = cursor.execute(query).fetchall()
    for row in result:
        print(row)