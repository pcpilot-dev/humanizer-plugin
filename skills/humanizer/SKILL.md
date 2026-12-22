---
name: humanizer
description: "Detect AI-generated text patterns, rewrite existing text to sound authentically human, or write new text from scratch free of AI tells (German & English). Combines deterministic pattern scanning (scripts/analyze_text.py) with semantic & genre-aware analysis (references/HUMANIZER_RULES.md). Three modes: (1) Detect — objective AI-Score & Humanity-Score across informational, technical, marketing, narrative, personal, and hybrid genres ('AI check', 'KI-Check', 'prüfe auf KI', 'wie menschlich', 'detect AI'). (2) Rewrite — removes classic & 2025/2026 AI patterns (negative parallelism, staccato hooks, participial tails, excess vocabulary, broetry, bold-colon lists, narrative clichés) without fake orality or inventing facts ('humanize', 'rewrite', 'mach menschlich', 'umschreiben'). (3) Write — Write-Clean-First generation with built-in self-audit ('schreib menschlich', 'ohne KI-Anschein', 'natürlich verfassen')."
---

# Humanizer

Drei Modi, ein gemeinsames Regelwerk ([HUMANIZER_RULES.md](references/HUMANIZER_RULES.md)) plus deterministischer Scanner ([analyze_text.py](scripts/analyze_text.py)):

| Modus | Zweck | Typische Trigger |
|---|---|---|
| **Detect** | Text auf KI-Muster prüfen & Score berechnen | „KI-Check“, „AI check“, „prüfe auf KI“, „wie menschlich“, „KI-Score“ |
| **Rewrite** | Bestehenden Text vom KI-Anschein befreien | „humanize“, „rewrite“, „mach menschlich“, „umschreiben“ |
| **Write** | Neuen Text von Grund auf KI-frei verfassen | „schreib menschlich“, „ohne KI-Anschein“, „natürlich formulieren“ |

**Pipeline:** Wenn der Nutzer „prüfen und ggf. umschreiben“ wünscht → erst **Detect**, ab KI-Score `> 25%` direkt in **Rewrite** wechseln. Bei unklarem Modus kurz nachfragen.

---

## Grundprinzipien (für alle Modi)

1. **Immer zuerst deterministisch messen, nicht im Kopf zählen:**
   Führe das lokale Skript aus (Pfad relativ zum Skill-Ordner):
   ```bash
   python3 scripts/analyze_text.py --genre auto --platform auto --file <pfad>
   ```
   (oder per STDIN mit `<<'EOF' ... EOF` bzw. `--text "..."` für kurze Texte; `--format json` für Weiterverarbeitung).
2. **Semantik gezielt ergänzen:** Lies [HUMANIZER_RULES.md](references/HUMANIZER_RULES.md) für die nicht-zählbaren Signale (Spiegelstruktur, Synonyme-Rotation, ungelistete Metaphern, Narrativ §5, echte Positiv-Muster §6, Genre-Ausnahmen). **Keine Doppelzählung** dessen, was der Scanner bereits gemeldet hat.
3. **Stil & Fakten der Quelle bewahren:** Kein fremder Hausstil, keine alte Rechtschreibung aufzwingen, keine erfundenen Anekdoten, keine Verfälschung von Zahlen oder Haltung.
4. **Anti-Überkorrektur (§6.2):** KI-Floskeln niemals durch *Humanizer-Floskeln* ersetzen („Ehrlich gesagt:“, „Spoiler:“, „Hand aufs Herz:“, erzwungene Semikolons, künstliche Ein-Satz-Broetry).

---

## Modus 1 — Detect (KI-Erkennung)

### Ablauf
1. **Scanner laufen lassen:** `scripts/analyze_text.py` mit passendem `--genre` (`informational`, `technical`, `marketing`, `narrative`, `personal`, `hybrid` oder `auto`) und `--platform` ausführen.
2. **Genre & Ausnahmen prüfen:**
   - Wissenschaft/Recht/Medizin: fachliches Hedging (§4.3) nicht als KI-Signal werten.
   - Technik/Doku: Markdown, saubere Listen und Vorgangspassiv sind normal.
   - Liedtext/Ritual: Refrainwiederholungen sind Stilmittel, kein KI-Signal.
   - Kurztexte (`<80` Wörter oder `<3` Absätze): keine Absatz-Varianz- oder Positiv-Abwesenheitsstrafe.
3. **Semantische Prüfung ergänzen** (nur Punkte, die das Skript offen lässt):
   - Block B/C/D: Spiegelstruktur & Harmonie-Reflex (§2.3), Synonyme-Rotation (§3.5), ungelistete leere Metaphern/redundante Einleitung (§4.4).
   - Block E (nur `narrative` / `hybrid`): Symbol-Überfrachtung, perfekter Dialog, Storyboard-Beats, emotionale Über-Kalibrierung, sentimentaler Schluss, fehlendes Rauschen (§5.1–§5.6).
   - §6 Positiv-Muster: **0 echte Positiv-Muster** bei `≥80` Wörtern → `+10%` KI-Score; **echte** Spezifik/Haltung/Mündlichkeit/Rauschen → `−2%` bis `−15%` Rabatt (Fake-Mündlichkeit gibt *keinen* Rabatt!).
4. **Score berechnen** (Formel aus `HUMANIZER_RULES.md §8`, je Block am Genre-Cap deckeln):
   - `KI-Score = clamp(0, 100, Summe_Block_A_bis_E + Abwesenheit_§6.1 − Positiv_Bonus_§6)`
   - `Menschlichkeits-Score = 100 − KI-Score`
5. **Ausgabe:**
   ```markdown
   ### KI-Analyse
   **KI-Score:** [X]% | **Menschlichkeits-Score:** [Y]% | **Genre:** [Genre]
   *(Deterministischer Basis-Malus: [D]%, Semantik & §6-Korrektur: [±S]%)*

   | Block | Befund (konkrete Textstellen) | Pkt. / Cap |
   |---|---|---:|
   | A. Typografie & Format | ... | X / Cap |
   | B. Struktur & Rhythmus | ... | X / Cap |
   | C. Syntax & Rhetorik | ... | X / Cap |
   | D. Lexik & Floskeln | ... | X / Cap |
   | E. Narrativ / Prosa | ... | X / Cap |
   | **§6 Positiv / Abwesenheit** | ... | ±X |

   **Einschätzung:** [1–2 Sätze nach Interpretationsskala §8]

   **Top-3-Hebel:**
   1. [Stelle] → [konkrete Änderung]
   2. ...
   3. ...
   ```
   Danach kurz anbieten: *„Soll ich den Text direkt umschreiben?“*

---

## Modus 2 — Rewrite (Humanisieren)

### Ablauf
1. **Kontext ohne Rückfrage-Ballast klären:**
   - **Standard:** Kanal, Format, Länge, Du/Sie und Ton der Quelle exakt beibehalten (nicht pauschal auf Social Media trimmen!).
   - Nur kurz nachfragen, wenn Zielkanal oder Ton völlig unklar sind und die Bearbeitung stark verändern würden.
2. **Vorher-Scan:** Quelltext durch `scripts/analyze_text.py` laufen lassen, um alle objektiven Baustellen zu sehen.
3. **Gezielte Umschreibung** anhand der Funde + [HUMANIZER_RULES.md](references/HUMANIZER_RULES.md):
   - **Zuerst Struktur & Einstieg/Schluss:** Redundanten Einstieg und Conclusio-Absatz oft einfach streichen; Spiegelstruktur und Dreier-Schemata brechen; Broetry zu echten Absätzen zusammenführen.
   - **Dann 2025/2026-Syntax-Killer:** Negative Parallelismen („Nicht X, sondern Y“), Partizipial-Schwänze („…und unterstreicht damit…“), Stakkato-Hooks („Das Ergebnis?“) und Fett-Doppelpunkt-Listen in direkte, aktive Sätze umbauen.
   - **Dann Lexik & Typografie:** Tier-1-Buzzwords streichen, Tier-2-Überschusswörter durch konkrete Alltagswörter ersetzen, englische `—` im Deutschen bereinigen, Format ans Zielmedium anpassen (§7).
   - **Bei Narrativ (§5):** Symbolik entlasten, banale Dialogzeilen und funktionsloses Rauschen zulassen, kommentierte Imperfektion entrahmen, offen enden.
   - **Anti-Überkorrektur (§6.2):** Keine Fake-Mündlichkeit einbauen, keine erfundenen Fakten/Anekdoten, keine berechtigte emotionale Schärfe weichspülen.
4. **Objektiver Nachher-Check (Pflicht!):**
   - Umgeschriebenen Text erneut durch `scripts/analyze_text.py` prüfen!
   - Ziel: **Deterministischer Malus ≤ 10%** (bei Narrativ ≤ 5%) und keine Fake-Mündlichkeit, kein Rest-Buzzword, kein negativer Parallelismus-Cluster.
   - Bei Resttreffern: 1× gezielt nachschärfen und kurz gegenprüfen.
5. **Ausgabe:** Den finalen Text sauber im Zielformat ausgeben. Nur wenn hilfreich (oder gewünscht), eine knappe Zeile zum Vorher/Nachher-Scan anhängen.

---

## Modus 3 — Write (Von Grund auf KI-frei schreiben)

Verwende diesen Modus, wenn der Nutzer einen **neuen** Text erstellen lassen will, der gar nicht erst nach KI klingt (*Write-Clean-First*).

### Ablauf
1. **Drei menschliche Anker vor dem Entwurf festlegen** (intern, ohne den Nutzer zu nerven):
   - **Einstieg ohne Anlauf:** Womit startet jemand, der wirklich etwas zu sagen hat? (Konkrete Beobachtung, These, Zahl, Frage oder Problem — nie „In der heutigen…“).
   - **Echte Substanz aus dem Briefing:** Welche konkreten Details, Grenzen, Preise, Zeiträume oder Gründe liegen vor? (Fehlen entscheidende Fakten → lieber konkret fragen oder weglassen statt generisch aufblähen.)
   - **Register & Kante:** Wer spricht zu wem (Du/Sie, Fachgrad, Kanal)? Was wird *nicht* diplomatisch relativiert?
2. **Direkt sauber entwerfen:**
   - Bewusst **gegen** den LLM-Autopiloten schreiben: keine 3er-Listen-Reflexe, keine „Nicht X, sondern Y“-Antithesen, keine Tier-1/Tier-2-Füllwörter, keine Partizipial-Schwänze, kein Moral-Fazit, keine Fett-Doppelpunkt-Schablonen.
   - Natürlichen Satzlängen-Wechsel (Burstiness) herstellen: kurze klare Aussagen im Wechsel mit längeren Gedanken.
3. **Selbst-Audit mit `scripts/analyze_text.py` (Pflicht!):**
   - Den eigenen Entwurf durch das Skript jagen + 10-Sekunden-Check auf Spiegelstruktur, Synonyme-Rotation und Fake-Mündlichkeit (§6.2).
   - Falls der Scanner anschlägt: still nachbessern, bis der Text sauber durchgeht.
4. **Ausgabe:** Nur den fertigen, sauberen Text liefern (keine Chatbot-Rahmung wie „Hier ist dein menschlicher Text:“ in den eigentlichen Textblock mischen!).

---

---

## Hinweis für ChatGPT / Sandbox-Umgebungen

- Führe `scripts/analyze_text.py` direkt in der Python-Umgebung (Code Interpreter / Shell) aus — das Skript benötigt keine externen Pakete.
- Falls in einer Umgebung keine Skriptausführung verfügbar ist, prüfe systematisch direkt gegen [HUMANIZER_RULES.md](references/HUMANIZER_RULES.md) und weise kurz darauf hin, dass die Zählwerte geschätzt sind.
