# Brukerhistorie 1: 
def vis_gruppetimer(con):

    query = ""

    with open("queries/vis_gruppetimer_med_instruktor.sql", "r", encoding="utf-8") as f:
        query = f.read()

    cursor = con.cursor()

    print("Gruppetimer med instruktør:\n")
    print(f"{'GruppetimeID':<15}{'Navn':<20}{'Aktivitet':<15}{'Instruktør':<20}")
    print("-" * 70)
    for row in cursor.execute(query):
        print(f"{row[0]:<15}{row[1]:<20}{row[2]:<15}{row[3]:<20}")