# Database-prosjekt

Dette prosjektet er et system for håndtering av treningssentre, brukere, bookinger og besøkshistorie. Systemet bruker **Python** og **SQLite** for å administrere data om alt fra gruppetimer og instruktører til utstyr som sykler og tredemøller.

---

## Forutsetninger

Før du starter, må du ha følgende installert:

- Python 3.x
- SQLite3

Sørg for at følgende filer ligger i prosjektmappen:

- `main.py` (hovedprogrammet)  
- `create_tables.sql` (skjema-definisjoner)  
- `insert_data.sql` (testdata)  
- Mappen `functions/` med alle nødvendige Python-moduler  
- Mappen `queries/` med SQL-spørringer  

---

## Slik kjører du prosjektet

1. Åpne terminalen og naviger til prosjektets rotmappe.  

    ```bash
    cd /sti/til/prosjektmappe
    ```

2. Opprett et virtuelt Python-miljø:

    ```bash
    python -m venv venv
    ```

3. Aktiver miljøet:

    - **Mac/Linux:**
    ```bash
    source venv/bin/activate
    ```

    - **Windows:**
    ```bash
    venv\Scripts\activate
    ````

4. Kjør hovedfilen:

    ```bash
    python main.py
    ```
    
Når programmet kjører, kan du teste de spesifikke brukerhistoriene ved å velge tilsvarende nummer i menyen:

# Prosjekt: Treningssenter-database
Dette dokumentet beskriver systemets funksjonaliteter basert på definerte brukerhistorier.

---

### 1. Se gruppetimer (Brukerhistorie 1)
Viser alle gruppetimene som er lagt inn i databasen.

* **Valg:** `1`
* **Eksempel på output:**
    ```text
    GruppetimeID Navn      Aktivitet   Instruktør
    1           Spin 4x4  Spinning    Ola Nordmann
    2           Spin 4x4  Spinning    Kari Johansen
    ...
    ```

---

### 2. Book en gruppetime (Brukerhistorie 2)
Lar en eksisterende bruker melde seg på en time.

* **Valg:** `2`
* **Input-eksempel:**
    * **E-post:** `johnny@stud.ntnu.no`
    * **Type aktivitet:** `Spinning`
    * **Senter:** `Øya Treningssenter`
    * **Dato:** `2026-03-16`
    * **Starttid:** `16:30`
* **Eksempel output:**
    > Booking fullført for Johnny Nordmann Ynge på Øya-Spinning 2 den 2026-03-16 kl. 16:30

---

### 3. Registrer oppmøte (Brukerhistorie 3)
Sjekker inn en bruker til en gruppetime de har booket.

* **Valg:** `3`
* **Input-eksempel:**
    * **Bruker ID:** `1`
    * **Gruppetime ID:** `2`
* **Output:**
    `Oppmøte registrert for bruker 1 på gruppetime 2`

---

### 4. Vis økter i en uke (Brukerhistorie 4)
Viser alle tilgjengelige økter for en spesifisert uke.

* **Valg:** `4`
* **Input-eksempel:**
    * **Startdato:** `2026-03-16`
    * **Ukenummer:** `11`
* **Output-eksempel:**
    ```text
    Dato       Start   Slutt   Sal
    2026-03-16 07:00   07:45   Øya-Spinning 1
    2026-03-16 16:30   17:15   Øya-Spinning 2
    ...
    ```

---

### 5. Besøkshistorie (Brukerhistorie 5)
Henter ut logg over når en spesifikk bruker har vært på senteret.

* **Valg:** `5`
* **Input-eksempel:**
    * **E-post:** `johnny@stud.ntnu.no`
    * **Fra dato:** `2026-03-01`
* **Output-eksempel:**
    * `2026-03-11 08:00 Øya Treningssenter`
    * `2026-03-12 16:30 Øya Treningssenter`

---

### 6. Svarteliste bruker (Brukerhistorie 6)
Demonstrerer funksjonalitet for å nekte brukere tilgang ved behov.

* **Valg:** `6`
* **Input-eksempel:**
    * **E-post:** `bjorn.sorensen@gmail.com`
* **Output:**
    `Bruker Bjørn Sørensen er nå svartelistet`

---

### 7. Flest gruppetimer (Brukerhistorie 7)
Statistikk som viser hvem som har vært mest aktiv i en valgt måned.

* **Valg:** `7`
* **Input-eksempel:**
    * **Måned:** `03`
* **Output-eksempel:**
    | Bruker | Antall timer |
    | :--- | :--- |
    | Johnny Nordmann Ynge | 5 |
    | Roger Olsen | 4 |

---

### 8. Treningspartnere (Brukerhistorie 8)
Finn brukere som ofte trener samtidig på samme senter.

* **Valg:** `8`
* **Output-eksempel:**
    | Student 1 | Student 2 | Felles treninger |
    | :--- | :--- | :--- |
    | Johnny Nordmann Ynge | Roger Olsen | 3 |
    | Anna Larsen | Camilla Johansen | 2 |