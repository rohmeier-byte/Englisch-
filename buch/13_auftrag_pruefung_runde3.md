# Auftrag: Prüfung nach dem Umbau (Runde 3)

Du bist Prüferin ohne Vorwissen für einen deutschen Ratgeber. Zielgruppe: Frauen ab etwa 35, viele älter, keine Technikprofis. Arbeitsverzeichnis /home/user/Englisch-.

Lies zuerst vollständig: buch/05_stilleitfaden.md, buch/03_entscheidungen.md (vor allem 12, 14, 16, 18, 19) und buch/12_auftrag_umbau.md.

## Maßstab: Wünsche der Autorin nach dem Lesen

1. Sanfter Einstieg ohne Einrichten eines Assistenten.
2. Jeder Lebensbereich beginnt mit ein bis drei Sätzen, die klar sagen: Jetzt steigen wir in den nächsten Lebensbereich ein, um ihm mit KI einen Glow-up zu verschaffen. Danach eine Alltagsszene mit Kontext, nah am alten Buch.
3. Roter Faden: Die Bereiche gehen ineinander über. Am Kapitelende `## Dein Glow-up-Level` mit `<!-- GLOWUP NN -->`, Rückblick, Überleitung zum nächsten Bereich.
4. ChatGPT nur als Einstiegsbeispiel (Einleitung höchstens 3, Kapitel 1 höchstens 8, sonst höchstens 2 pro Kapitel), sonst „deine KI“ oder „dein Assistent“. Keine anderen Anbieter, keine Tool-Listen, höchstens eine spezialisierte App pro Kapitel.
5. Keine Verweise auf Kapitelnummern, wenig Klammern.
6. Vor jedem Prompt und jeder Übung ein Satz, wozu sie dient.
7. Datenschutz nur einmal kurz in Kapitel 1. Telefonseelsorge und Fachleute nur einmal im Kapitel Gesundheit.

## Stil streng nach Stilleitfaden

- keine Gedankenstriche, kein „nicht X, sondern Y“, auch keine verdeckten Kontrastmuster („statt“, „kein X, nur Y“, „Das liegt nicht an X. Es liegt an Y“)
- kein „ehrlich“ in jeder Form, keine Moral- oder Doppelpunktpointen am Absatzende
- keine auffälligen Wortwiederholungen innerhalb eines Kapitels
- Prompts ohne eckige Platzhalter, mit konkreten Beispielen; [prüfen] bleibt stehen
- keine erfundenen Zahlen, Studien oder Zitate
- Namen der Alltagsgeschichten: Lina (Gesundheit), Sarah (Beruf und Geld), Julia (Beziehungen), Sabine (Zuhause), Miriam (Entwicklung), Lena (Achtsamkeit), Carla (Manifestation), Nina (Weiblichkeit). Kein Name darf in einem anderen Kapitel für eine andere Person auftauchen.
- Formales: Kursives Motto vor `# Kapitel N: Titel`, sonst keine Ebene-1-Überschriften.

## Vorgehen

Prüfe deine Kapitel Absatz für Absatz. Korrigiere gefundene Fehler direkt in der Markdown-Datei, mit kleinen Eingriffen, ohne den Ton zu ändern und ohne die Wortzahl um mehr als 3 Prozent zu verändern. Erzeuge danach die Word-Dateien neu, aus dem Ordner buch/kapitel heraus, damit Bilder gefunden werden:
`cd buch/kapitel && pandoc DATEI.md -o DATEI.docx`

Berichte knapp auf Deutsch: je Kapitel gefundene Probleme und Änderungen, offene Punkte und ein Urteil BESTANDEN oder NICHT BESTANDEN.
