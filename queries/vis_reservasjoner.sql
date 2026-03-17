SELECT
    Reservasjoner.reservasjonID,
    Gruppetime.navn,
    Reservasjoner.dato,
    Reservasjoner.start_tid,
    Reservasjoner.slutt_tid
FROM Reservasjoner
    JOIN Gruppetime ON Reservasjoner.gruppetimeID = Gruppetime.gruppetimeID