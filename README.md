# Gym Booking Database

A relational database and command-line app for running a chain of gyms: group classes, bookings, check-ins, visit history and a strike/blacklist system for no-shows.

Built in **Python** and **SQLite** with no external dependencies. The schema is normalized into 17 tables, with integrity enforced by the database itself: foreign keys, `CHECK` constraints and composite keys. Every user story is backed by a hand-written SQL query.

> Group project in **TDT4145 Data Modelling, Databases and Database Management Systems** at NTNU, spring 2026.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![No dependencies](https://img.shields.io/badge/dependencies-none-success)

## Features

| # | User story | What it does |
|---|---|---|
| 1 | Browse classes | Lists every group class with activity and instructor |
| 2 | Book a class | Books a user onto a class by e-mail, activity, gym, date and time. Rejects full classes and blacklisted users |
| 3 | Check in | Marks a booking as attended |
| 4 | Weekly schedule | Shows all sessions in a given week, sorted by time and room |
| 5 | Visit history | A user's attended classes since a given date |
| 6 | Blacklisting | A user with 3 strikes in the last 30 days is blocked from booking for 30 days |
| 7 | Most active | Ranks users by classes attended in a month |
| 8 | Training partners | Finds pairs of users who often train together (self-join) |

## Quick start

```bash
git clone https://github.com/henrikck/gym-booking-db.git
cd gym-booking-db
python main.py
```

The database (`trening.db`) is rebuilt from `create_tables.sql` and `insert_data.sql` on every start, so each run begins from the same test data. Pick a menu number to run a user story. Sample input and output for every story is in [`output.txt`](output.txt).

> The CLI and the domain names are in Norwegian: *gruppetime* = group class, *sal* = room, *senter* = gym, *prikk* = strike, *svarteliste* = blacklist.

## Data model

```mermaid
erDiagram
    Senter ||--o{ Sal : has
    Senter ||--o{ Garderobe : has
    Senter ||--o{ Aapningstid : "open during"
    Senter ||--o{ Bemanningstid : "staffed during"
    TimeSlot ||--o{ Aapningstid : ""
    TimeSlot ||--o{ Bemanningstid : ""
    Sal ||--o{ Sykkel : contains
    Sal ||--o{ Tredemolle : contains
    Sal ||--o{ Reservasjoner : "booked by"
    Gruppetime ||--o{ Reservasjoner : "scheduled as"
    Idrettslag ||--o{ Reservasjoner : "or reserved by"
    Instruktor ||--o{ Gruppetime : leads
    Gruppetime ||--o{ Bookinger : ""
    Bruker ||--o{ Bookinger : makes
    Bruker ||--o{ Besok : visits
    Bruker ||--o{ Prikk : receives
    Bruker ||--o{ Svarteliste : "blocked in"

    Bruker {
        int brukerID PK
        string navn
        string epost UK
        bool medlemskap
    }
    Gruppetime {
        int gruppetimeID PK
        string navn
        string aktivitet
        int instruktorID FK
    }
    Reservasjoner {
        int reservasjonID PK
        date dato
        time start_tid
        time slutt_tid
        int salID FK
        int gruppetimeID FK
        int idrettslagID FK
    }
    Bookinger {
        int gruppetimeID PK
        int brukerID PK
        string status
    }
```

Some of the rules the schema enforces:

- A room reservation belongs to **either** a group class **or** a sports club, never both (`CHECK` on `Reservasjoner`).
- Booking status is limited to `Registrert`, `Innsjekket` or `Avmeldt`.
- Time slots must end after they start, and a user can't get two strikes at the same moment (`UNIQUE (brukerID, dato, tid)`).
- Deleting a gym cascades to its changing rooms and opening hours.

## Project structure

```
├── main.py              # CLI menu and database setup
├── create_tables.sql    # Schema: 17 tables with constraints
├── insert_data.sql      # Test data: gyms, rooms, instructors, users, bookings
├── functions/           # One module per user story
└── queries/             # The SQL behind each user story
```

## Team

Built by [Henrik Christoffer Kran](https://github.com/henrikck), Sigurd Wikdahl Schønfelder and Konrad Borgaard Henry.
