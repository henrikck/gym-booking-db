# Brukerhistorie 1: 
def vis_gruppetimer(con):

    query = ""

    with open("queries/vis_gruppetimer_med_instruktor.sql", "r") as f:
        query = f.read()

    cursor = con.cursor()

    for row in cursor.execute(query):
        print(row)