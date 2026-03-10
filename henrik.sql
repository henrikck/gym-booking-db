INSERT INTO Gruppetime (navn, aktivitet, instruktorID)
VALUES
    ('Spin 4x4', 'Spinning', 1),
    ('Spin 4x4', 'Spinning', 2),
    ('Spin45', 'Spinning', 3),
    ('Spin 8x3', 'Spinning', 4),
    ('Spin60', 'Spinning', 5),
    ('Spin 8x3', 'Spinning', 6),
    ('Spin60', 'Spinning', 7),
    ('Spin 4x4', 'Spinning', 8),
    ('Spin60', 'Spinning', 9),
    ('Spin45', 'Spinning', 10),
    ('Spin 4x4', 'Spinning', 11),
    ('Spin45', 'Spinning', 12),
    ('Spin 8x3', 'Spinning', 13);


INSERT INTO Reservasjoner (dato, start_tid, slutt_tid, salID, idrettslagID, gruppetimeID)
VALUES
    ('2026-03-16', '07:00', '07:45', 1, NULL, 1),
    ('2026-03-16', '16:30', '17:15', 2, NULL, 2), 
    ('2026-03-16', '16:30', '17:15', 1, NULL, 3),
    ('2026-03-16', '17:40', '18:35', 1, NULL, 4),
    ('2026-03-16', '19:00', '20:00', 1, NULL, 5),
    ('2026-03-17', '07:00', '07:55', 1, NULL, 6),
    ('2026-03-17', '18:30', '19:30', 1, NULL, 7),
    ('2026-03-17', '19:45', '20:30', 1, NULL, 8),
    ('2026-03-18', '16:15', '17:15', 1, NULL, 9),
    ('2026-03-18', '16:30', '17:15', 2, NULL, 10), 
    ('2026-03-18', '17:30', '18:15', 1, NULL, 11),
    ('2026-03-18', '18:30', '19:15', 1, NULL, 12),
    ('2026-03-18', '19:30', '20:25', 1, NULL, 13);


