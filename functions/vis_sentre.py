# Brukerhistorie 1: 
def vis_sentre(con):
    cursor = con.cursor()

    for row in cursor.execute("SELECT * FROM Senter"):
        print(row)