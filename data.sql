INSERT OR IGNORE INTO hra (id, nazev, zanr, dostupna, demo) VALUES
	(1, 'hollow knight', 'metroidvania', 1, 0),
	(2, 'minecraft', 'survival', 1, 1),
	(3, 'don''t starve together', 'survival', 1, 0),
	(4, 'half-life 3', 'shooter', 0, 0),
	(5, 'counter strike', 'shooter', 1, 0);

INSERT OR IGNORE INTO hodnoceni
	(id, hra_id, doporucuje, pocet_hodin, obsahuje_text)
VALUES
	(1, 1, 1, 60, 0),
	(2, 1, 1, 30, 1),
	(3, 2, 0, 25, 1),
	(4, 2, 1, 1000, 1),
	(5, 2, 1, 100, 0),
	(6, 3, 1, 10, 0),
	(7, 3, 0, 80, 1),
	(8, 3, 0, 40, 0),
	(9, 3, 1, 300, 1),
	(10, 5, 0, 2500, 1),
	(11, 5, 1, 100, 0),
	(12, 5, 1, 25, 0),
	(13, 4, 1, 12, 1);
