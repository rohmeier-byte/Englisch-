# Auftrag: Schlussteil schreiben

Du schreibst einen Teil des Schlusses für den Ratgeber „High-Tech, High Vibes, Happy Life. Glow-up für dein Leben mit Köpfchen und KI“. Zielgruppe: Frauen ab etwa 35, viele älter, keine Technikprofis. Arbeitsverzeichnis /home/user/Englisch-.

Lies zuerst vollständig:
- buch/05_stilleitfaden.md (gilt streng)
- buch/03_entscheidungen.md, vor allem 12, 14, 16, 18, 19, 20
- buch/kapitel/10_weiblichkeit_werte.md, vor allem den Schluss, an den der Schlussteil anknüpft
- den Schluss des alten Buchs: buch/quelle/alt_2025.txt, Zeilen 2880 bis 3084

## Regeln, die hier besonders gelten

- Keine Gedankenstriche, kein „nicht X, sondern Y“ und keine verdeckten Kontrastmuster („statt“, „kein X, nur Y“), kein „ehrlich“ in jeder Form, keine Moral- oder Doppelpunktpointen.
- ChatGPT höchstens einmal als Beispiel, sonst „deine KI“ oder „dein Assistent“. Keine Tool-Listen, keine anderen Anbieter, höchstens eine spezialisierte App.
- Keine Kapitelnummern. Wenn du dich auf einen Teil des Buchs beziehst, nenne den Lebensbereich.
- Prompts ohne eckige Platzhalter, mit konkreten Beispielen ausgefüllt. Vor jedem Prompt ein Satz, wozu er dient.
- Prompts stehen im Markdown so: eine Zeile `**Prompt:**`, eine Leerzeile, dann der Prompt als Zitat mit `> `.
- Kein Datenschutzabsatz und keine Hinweise auf Fachleute oder Telefonseelsorge.
- Keine erfundenen Zahlen, Studien oder Zitate.
- Format der Datei: zuerst eine kursive Mottozeile, dann eine Leerzeile, dann die Überschrift `# Stichwort: Titel` (das Stichwort wird im Satz zum Kicker über dem Titel), dann der Text mit `##` und `###`.
- Checklisten mit `- [ ] Text`.

## Abgabe

Schreibe die Datei, prüfe die Wortzahl mit `wc -w` (Ziel plus minus 5 Prozent) und erzeuge die Word-Datei aus dem Ordner buch/kapitel: `cd buch/kapitel && pandoc DATEI.md -o DATEI.docx`. Berichte kurz, was drinsteht und woher du es genommen hast.
