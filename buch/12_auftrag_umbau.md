# Auftrag: Umbau nach dem ersten Lesen (Runde 3)

Du überarbeitest ein Kapitel des Ratgebers „High-Tech, High Vibes, Happy Life. Glow-up für dein Leben mit Köpfchen und KI“. Zielgruppe: Frauen ab etwa 35, viele älter, keine Technikprofis. Die Autorinnen haben das ganze Buch gelesen und wünschen sich Änderungen. Lies zuerst diese Dateien vollständig:

- `buch/05_stilleitfaden.md` (Stil, Verbotsliste, gilt streng)
- `buch/03_entscheidungen.md`, vor allem Punkte 12, 14, 16, 18 (dauerhafte Regeln)
- dein aktuelles Kapitel in `buch/kapitel/`
- die angegebene Stelle im alten Buch `buch/quelle/alt_2025.txt`

## Was sich ändert

1. **Klare Einleitung mit Kontext, nah am alten Buch.** Nach dem Einstieg (siehe Punkt 2) folgt eine Szene aus dem Alltag, die erklärt in Ruhe, warum dieser Lebensbereich zählt, was im Alltag schiefläuft und wonach sich die Leserin sehnt. Übernimm Bilder, Szenen, Fragen und Gedanken aus dem alten Buch so weit wie möglich und glätte nur die Sprache nach Stilleitfaden. Erst danach kommen Selbstcheck, Übungen und Prompts. Die Einleitung darf eine bis anderthalb Buchseiten lang sein (etwa 250 bis 400 Wörter).
2. **Roter Faden und Kapitelanfang.** Die Geschichte des Buchs: Die Leserin verschafft mit KI einem Lebensbereich nach dem anderen einen Glow-up. Jedes Kapitel zu einem Lebensbereich beginnt deshalb mit ein bis drei Sätzen, die klar sagen: Jetzt steigen wir in den nächsten Lebensbereich ein, um ihm mit KI einen Glow-up zu verschaffen. Dabei darf kurz an den vorigen Bereich angeknüpft werden, ohne Kapitelnummer. Danach folgt die Alltagsszene mit Kontext.
3. **Warum statt Frage aus dem Off.** Vor jedem Prompt und jeder Übung steht ein Satz, wozu sie dient und was sie mit dem Glow-up zu tun hat. Beispiel: Die Erinnerungsfunktion von ChatGPT merkt sich auch, wer du bist, was dir wichtig ist und wohin du dich entwickeln willst. Eine tägliche Frage trainiert dein Mindset, so wie ein Spaziergang die Beine.
4. **ChatGPT nur als Einstiegsbeispiel.** Ab Kapitel 2 heißt es meist „deine KI“ oder „dein Assistent“, weil jede KI funktioniert. Das Wort ChatGPT höchstens ein- bis zweimal pro Kapitel. Andere Anbieter nicht aufzählen, keine Vergleiche, keine Tool-Listen. Spezialisierte Apps nur, wenn sie wirklich nötig sind, und dann höchstens eine.
4a. **Datenschutz nur einmal im Buch** (Kapitel 1). Sonst keine Datenschutzabsätze, höchstens ein halber Satz, wo ein Prompt sonst zu Leichtsinn verleiten würde.
5. **Ruhiger Text.** Keine Verweise auf Kapitelnummern, weder in Klammern noch im Satz („wie in Kapitel 5“). Wenn ein Bezug nötig ist, nenne den Lebensbereich („beim Thema Beziehungen“). Klammern im Fließtext möglichst auflösen.
6. **Keine Dauerwarnungen.** Telefonseelsorge, Notruf und Hinweise auf Ärztin oder Therapeutin stehen nur ein einziges Mal im Buch, im Kapitel Gesundheit. In allen anderen Kapiteln streichen. Ein kurzer sachlicher Satz zum Datenschutz oder zur Geldberatung darf bleiben, wo er fachlich nötig ist.
7. **Glow-up-Level am Kapitelende.** Der Abschnitt heißt `## Dein Glow-up-Level`. Darin in dieser Reihenfolge:
   - eine Zeile `<!-- GLOWUP NN -->` (NN = Kapitelnummer mal 10, Einleitung hat keinen)
   - zwei bis vier Sätze Rückblick: was die Leserin in diesem Bereich jetzt verbessert hat, ganz konkret mit den Prompts und Ideen aus dem Kapitel
   - eine kurze Überleitung zum nächsten Lebensbereich in der Art des alten Buchs (Beispiel alt: „Geld ist wichtig, keine Frage, aber was nützt dir ein prall gefülltes Konto, wenn du niemanden hast, mit dem du beim Italiener die beste Pasta der Stadt teilst?“). Die Überleitung nennt das Thema des nächsten Kapitels, keine Nummer.
   Ein bestehender Abschnitt „Weiter geht’s“ oder „Und jetzt“ geht in diesem Abschnitt auf.

## Was bleibt

- Alle Prompts bleiben ohne eckige Platzhalter und mit konkreten Beispielen ausgefüllt.
- Markierungen `[prüfen]` bleiben stehen.
- Kicker-Motto in Kursivschrift vor der Überschrift und die Überschrift `# Kapitel N: Titel` bleiben im Format erhalten.
- Keine erfundenen Zahlen, Studien oder Zitate. Namen in Alltagsgeschichten nicht ändern.
- Ton: warm, frech, alltagsnah, wie im Stilleitfaden. Keine Gedankenstriche, kein „nicht X, sondern Y“, kein „ehrlich“, keine Moral- oder Doppelpunkt-Pointen.

## Umfang

Zielwortzahl steht in deinem Einzelauftrag, plus minus 5 Prozent. Prüfe mit `wc -w`.

## Abgabe

Überschreibe die Markdown-Datei des Kapitels. Erzeuge danach die Word-Datei neu mit
`pandoc buch/kapitel/DATEI.md -o buch/kapitel/DATEI.docx`.
Melde zum Schluss: Wortzahl, welche Stellen aus dem alten Buch du übernommen hast, was du gestrichen hast.
