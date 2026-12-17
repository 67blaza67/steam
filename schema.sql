CREATE TABLE IF NOT EXISTS "hra" (
	"id" INTEGER UNIQUE,
	"nazev" TEXT UNIQUE,
	"zanr" TEXT,
	"dostupna" INTEGER DEFAULT 1 CHECK(dostupna = 1 OR dostupna = 0),
	"demo" INTEGER DEFAULT 0 CHECK(demo = 0 OR demo = 1 OR demo IS NULL),
	PRIMARY KEY("id")
);

CREATE TABLE IF NOT EXISTS "hodnoceni" (
	"id" INTEGER UNIQUE,
	"hra_id" INTEGER,
	"doporucuje" INTEGER CHECK(doporucuje = 1 OR doporucuje = 0),
	"pocet_hodin" INTEGER DEFAULT NULL CHECK(pocet_hodin > 0),
	"obsahuje_text" INTEGER DEFAULT 0 CHECK(obsahuje_text = 1 OR obsahuje_text = 0),
	PRIMARY KEY("id"),
	FOREIGN KEY ("hra_id") REFERENCES "hra"("id")
	ON UPDATE CASCADE ON DELETE CASCADE
);
