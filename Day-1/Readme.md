# Day 1

## Tabelle erstellen

```SQL
CREATE TABLE aoc(
    id int,
)
```

## Daten vorbereiten

`STRG + F` finde `\n` ersetzen mit:

```SQL
);\nINSERT INTO aoc (id) VALUES(
```

Letze Zeile vor die erste Kopieren und alle Befehle ausführen.

## Aufgabe Teil I

```SQL
SELECT 
    id,
    COUNT(*) AS frequency
FROM 
    aocdayone
GROUP BY 
    id
ORDER BY 
    frequency DESC
LIMIT 3;
```

Alle Dreizahlen mit einander multiplizieren

## Aufgabe Teil II

```SQL
SELECT 
    id,
    COUNT(*) AS frequency
FROM 
    aocdayone
GROUP BY 
    id
ORDER BY 
    frequency ASC
LIMIT 3;
```

Alle Dreizahlen mit einander multiplizieren
