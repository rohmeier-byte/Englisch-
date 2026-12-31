# Auftrag Runde 5: Kleinigkeiten nach dem zweiten Lesen

Lies zuerst buch/05_stilleitfaden.md, buch/15_auftrag_runde4.md (alle Regeln dort gelten weiter) und in buch/03_entscheidungen.md die Punkte 22 und 23.

## Markierungspflicht
Jede Stelle, die du änderst oder neu schreibst, wird mit den Zeichen ⟦ und ⟧ eingeschlossen. Regeln:
- Ein Marker umschließt höchstens einen Absatz. Bei mehreren geänderten Absätzen bekommt jeder Absatz sein eigenes Paar.
- Bei Prompts im Zitat: `> ⟦Text⟧`. Bei Listenpunkten: `- ⟦Text⟧`. Bei Zwischenüberschriften: `## ⟦Titel⟧`. In der Kapitelüberschrift mit `# ` nicht markieren.
- Fettdruck bleibt innerhalb des Markers: `⟦**Wort.** Text⟧`.
- Gestrichene Stellen kann man nicht markieren. Wenn durch das Streichen ein Übergang neu formuliert wird, markiere den neuen Übergang.
- Kleine Änderungen innerhalb eines Absatzes: nur den geänderten Satz markieren.
- Ändere nur, was der Auftrag verlangt. Nichts Unmarkiertes umschreiben.

## Aufgaben Teil A: 00_einleitung.md und 01_neue_welt.md
1. Die Einleitung beginnt mit einem kurzen Überblick (3 bis 5 Sätze, direkt nach dem Aufwärm-Absatz oder an seiner Stelle), warum KI dir im Leben hilft. Dabei wird klar: KI bringt wirklich in jedem Lebensbereich eine Verbesserung, bei Gesundheit, Job und Geld, Beziehungen, Zuhause, Entwicklung und innerer Ruhe, mit je einem winzigen konkreten Beispiel.
2. Ein Satz in der Einleitung erklärt, was Glow-up heißt (eine spürbare Verbesserung, ein Aufblühen) und dass am Ende jedes Kapitels ein Balken zeigt, wie weit dein Glow-up-Level schon gestiegen ist. Passt gut in „So liest du dieses Buch“ beim Punkt Glow-up-Level.
3. Im Abschnitt „Was du nach diesem Buch garantiert mitnimmst“ fehlt der Job. Ergänze einen Punkt zum Beruf (etwa: mehr Zeit für das, was du gut kannst, Mut für das Gehaltsgespräch, Fleißarbeit an die KI), im Stil der anderen Punkte.
4. Der Forschungsabschnitt wird kürzer: etwa 120 bis 150 Wörter statt jetzt rund 230. Die Zahlen bleiben die geprüften (D21 und IAB: 37 zu 53 Prozent, Selbstlernen plus 15 zu plus 8 Prozentpunkte; Harvard: 18 Studien, über 140.000 Menschen, rund 20 Prozent seltener, Gründe; Dänemark PNAS 2025: 16 Prozentpunkte, fehlende Schulung). Lieber eine Studie knapper nennen als Zahlen verändern. Ton ermutigend.
5. An der Stelle, wo ChatGPT zum ersten Mal vorkommt, ein kurzer Nebensatz: Es gibt auch andere KIs wie Gemini, Claude oder Grok; der Einfachheit halber sprechen wir über ChatGPT, und du nimmst die, die dir am meisten liegt. Nur einmal im Buch. Danach wie bisher „deine KI“.
6. Weniger Handy: Das Wort „Handy“ und Handyszenen sparsamer, wo es ohne geht (Kapitel 1 hat 4).

## Aufgaben Teil B: 03 bis 13
1. **Weniger Handy:** Das Handy kommt zu oft vor (03: 9, 05: 7, 08: 12, 09: 6, 11: 5, 12: 5). Ziel: höchstens 3 pro Kapitel, wo das Handy wirklich gebraucht wird (etwa Diktieren, Foto). Szenen und Tipps rund ums Handy weglassen oder durch andere Alltagsbilder ersetzen. Die Regel „Handy aus dem Schlafzimmer“ darf bei Gesundheit bleiben.
2. **Weniger „Nein“:** „Nein sagen“ und „Nein“ kommen zu oft (10: 7, 11: 3, 08: 2). Ziel: im ganzen Buch höchstens 4 Mal, im Kapitel Weiblichkeit höchstens 2. Andere Worte: Grenzen setzen, absagen, ablehnen, für dich einstehen, auf dich hören.
3. **04_beruf_geld.md:** „denn Beruf und Geld sind im Alltag Zwillinge“ wird zu einer Formulierung mit „gehören zusammen“.
4. **07_entwicklung.md:** Der Buchtipp von Viktor Frankl (Konzentrationslager) ist zu schwer. Ersetze ihn durch: Carol Dweck, „Selbstbild. Wie unser Denken Erfolge oder Niederlagen bewirkt“, Piper [prüfen: Ausgabe und Jahr]. Zwei bis drei Sätze, warum es zum Kapitel passt (Wachstum durch Lernen, Fehler als Übung). Wenn Frankl oder sein Gedanke sonst im Kapitel erwähnt wird, passe das an.
5. **03_gesundheit.md:** Eine kleine Zusatzidee, etwa 60 bis 100 Wörter plus Prompt: Deine KI baut dir ein schön gestaltetes Gesundheits-Dashboard, auf einer Seite und auf einen Blick (Schlaf, Bewegung, Wasser, Energie, Stimmung über eine Woche), mit Farben, Symbolen und kleinen Balken. Die Leserin trägt ihre Werte ein, die KI gestaltet daraus eine Übersicht zum Ausdrucken oder als Bild. Prompt konkret mit Beispielwerten, ohne Platzhalter. Ein Satz, wofür es gut ist (Fortschritt sehen motiviert). Platz: an passender Stelle im Kapitel, vor der Alltagsgeschichte.
6. Wenn eine Änderung einen Prompt oder eine Übung betrifft, die auch im 30-Tage-Plan oder in der Prompt-Toolbox in 11_zum_schluss.md steht, passe dort an und markiere auch dort.

## Abschluss
- Danach für jede geänderte Datei im Ordner buch/kapitel: `pandoc DATEI.md -o DATEI.docx`. Die Marker ⟦ ⟧ dürfen dabei in der docx stehen bleiben.
- Python-Prüfung: 0 Mal U+2013/U+2014, 0 Mal „ehrlich“, alle ⟦ haben ein passendes ⟧ im selben Absatz, Zählung „Handy“ und „Nein“ je Datei.
- Bericht knapp: je Aufgabe was geändert wurde, neue Texte wörtlich bei Teil A 1, 2, 3, 5 und Teil B 4, 5; Zählungen vorher und nachher.
