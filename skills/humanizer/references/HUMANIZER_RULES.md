# Humanizer Rules — Anti-KI-Musterkatalog (v2.0)

> Kanonische SSOT für KI-Erkennung, KI-freies Schreiben und Humanisierung (Deutsch & Englisch).
> Kombiniert deterministisch prüfbare Signale (`scripts/analyze_text.py`) mit semantischer/pragmatischer Prüfung.
> Jedes Muster ist ein **Indikator**, kein Einzelbeweis — entscheidend sind Häufung, Kontext und das Fehlen echter menschlicher Textur.

---

## 1. Typographische & Format-Signale

### 1.1 Gedankenstriche (`—` Em-Dash & exzessive ` – ` Einschübe)
- **Muster:** Inflationärer Einsatz von englischen Geviertstrichen (`—`, U+2014) im Deutschen oder von Gedankenstrich-Einschüben (` – `, U+2013) in jedem zweiten Satz.
- **Erkennung:**
  - Englischer Geviertstrich `—` im deutschen Text (besonders ohne Leerzeichen `Wort—Wort`): sofortiges Signal.
  - Gedankenstriche insgesamt: `>1` pro 400 Wörter (bei Texten `<150` Wörtern: `>1` gesamt).
- **Korrektur:** Durch Komma, Klammer, Punkt oder Satzumbau ersetzen. Im Deutschen bei Bedarf höchstens den typographischen Halbgeviertstrich (` – ` mit Leerzeichen) sparsam nutzen.

### 1.2 Formatierungs- & Markdown-Artefakte
- **Muster:**
  1. Rohe Markdown-Syntax (`**fett**`, `###`, `- `) in reinen Plaintext-Kanälen (Instagram, E-Mail, Messenger).
  2. **Fett-Doppelpunkt-Listen** (`- **Begriff:** gleichlange Erklärung`) — auch in Markdown-Kanälen ein starkes KI-Muster bei ≥3 identisch gebauten Punkten!
  3. **Emoji-Bullets** (`✨ Punkt 1`, `🌿 Punkt 2`, `🚀 Punkt 3`) als Aufzählungsersatz.
  4. **Chatbot-Reste / Meta-Rahmung:** „Hier ist dein überarbeiteter Text:“, „Gerne!“, „Lass mich wissen, wenn…“, „Sure, here is…“.
  5. **Versteckte Unicode-Artefakte:** Schmale geschützte Leerzeichen (`U+202F`), Zero-Width-Spaces (`U+200B`) oder BOM (`U+FEFF`) aus Copy-Paste.
- **Korrektur:** Reste und unsichtbare Zeichen entfernen; in Plaintext-Kanälen reinen Fließtext schreiben; Fett-Doppelpunkt-Listen auflösen oder natürlich mischen.

---

## 2. Strukturelle & Rhythmische Muster

### 2.1 Dreier-Schemata (Tricolon)
- **Muster:** LLMs gruppieren obsessiv in Dreierpacks — nicht nur als 3 Bullet Points oder „Erstens/Zweitens/Drittens“, sondern auch als **Adjektiv-/Substantiv-Triaden** („effizient, nachhaltig und zukunftsorientiert“, „schnell, sicher und zuverlässig“).
- **Erkennung:** ≥2 Dreier-Listen oder ≥2 formelhafte Triaden im selben Text.
- **Korrektur:** Anzahl brechen (2 oder 4 statt 3), in Fließtext umbauen oder das schwächste der drei Wörter einfach streichen.

### 2.2 Satz- & Absatz-Monotonie (Burstiness) + Broetry-Falle
- **Muster A (Gleichförmigkeit):** Jeder Absatz hat 2–3 Sätze, jeder Satz hat 14–20 Wörter. Niedrige Satzlängen-Varianz (Variationskoeffizient `CV < 0,30` ab ≥5 Sätzen) oder niedrige Absatzlängen-Varianz (`Stdabw < 12 Wörter` ab ≥3 Absätzen).
- **Muster B (LinkedIn-Broetry / Stakkato-Überkorrektur):** Fast jeder einzelne Satz steht als eigener Absatz (`>65%` Ein-Satz-Absätze ab ≥5 Absätzen). Ein typisches modernes KI-Muster für Social Media!
- **Anwendungsgrenze:** Bei Kurztexten (`<3` Absätze oder `<5` Sätze) **nicht** als Malus werten!
- **Korrektur:** Echten Rhythmus bauen: mal ein knackiger Fünf-Wort-Satz, dann ein längerer Gedanke mit Nebensatz; Absätze inhaltlich statt optisch trennen.

### 2.3 Spiegelstruktur & Harmonie-Reflex
- **Muster:**
  - Starres Schema *Einleitung → 3 Aspekte → Fazit* in jedem Abschnitt.
  - Zwanghafte Diplomatie („Auf der einen Seite… auf der anderen Seite…“, „Einerseits… andererseits…“, „Die Wahrheit liegt in der Mitte“, „Natürlich gibt es auch Risiken…“), die jede klare Aussage sofort wieder glättet.
- **Erkennung:** Mechanisches Pro/Contra-Gleichgewicht oder abgerundeter Schablonen-Aufbau ohne echte Gewichtung.
- **Korrektur:** Mitten im konkreten Punkt starten; Haltung zeigen statt alles weichzuzeichnen; einen Abschnitt einfach stehen lassen, wenn das Argument gesagt ist.

### 2.4 Formelhafte Übergänge & Listen-Ankündigung
- **Muster:** Jeder Absatz beginnt mit einem formellen Verbindungsstück („Darüber hinaus“, „Zudem“, „Des Weiteren“, „Zusätzlich“, „Nicht zuletzt“, „Zunächst einmal“, „Im nächsten Schritt“, „Schließlich“ / EN: „Furthermore“, „Moreover“, „Additionally“) oder kündigt jede Aufzählung mit Doppelpunkt an („Hier sind die Vorteile:“, „Was uns auszeichnet:“).
- **Erkennung:** ≥2 formale Übergangswörter pro 250 Wörter oder mechanische Listen-Ankündigungen.
- **Korrektur:** Gedankensprünge zulassen; logischen Anschluss über den Inhalt herstellen statt über Klebewörter.

---

## 3. Syntaktische & Rhetorische KI-Muster (2025/2026)

### 3.1 Negativer Parallelismus / Antithesen-Sucht
- **Muster:** Das heute auffälligste KI-Syntaktsignal im Deutschen wie Englischen:
  - „Es geht nicht um X, sondern um Y.“
  - „Das ist kein Luxus, sondern eine Notwendigkeit.“
  - „Nicht nur X, sondern auch Y.“
  - „Kein X – sondern Y.“ / „Weniger X, mehr Y.“
  - EN: „It's not just X — it's Y.“, „Not because X, but because Y.“
- **Erkennung:** ≥2 Vorkommen im Text (oder 1 auffälliges Klischee-Paar in einem Kurztext `<150` Wörter).
- **Korrektur:** Direkt sagen, was etwas *ist*, statt erst rhetorisch abzustreiten, was es *nicht* ist.

### 3.2 Bedeutungsschwangere Partizipial- & Nebensatz-Schwänze
- **Muster:** Abstraktes Satzende, das Bedeutung aufbläst, ohne neue Information zu liefern:
  - „…und unterstreicht damit die zentrale Bedeutung von…“
  - „…was letztlich den Grundstein für nachhaltigen Erfolg legt.“
  - „…und schafft damit Raum für echte Veränderung.“
  - „…und trägt maßgeblich dazu bei…“
  - „…wobei deutlich wird, wie wichtig…“
  - EN: „…fostering a culture of…“, „…underscoring the importance of…“, „…highlighting the need for…“
- **Erkennung:** ≥1 aufgeblähter abstrakter Nachsatz am Satz- oder Absatzende.
- **Korrektur:** Abschneiden! Der Satz endet am konkreten Faktum.

### 3.3 Stakkato-Dramaturgie & Pseudo-Hooks
- **Muster:** Künstliche Spannungsfragen und Ein-Wort-Auflösungen im KI-Social-/Newsletter-Stil:
  - „Das Ergebnis?“, „Die Wahrheit?“, „Der Clou?“, „Und das Beste daran?“, „Klingt vertraut?“, „Die gute Nachricht?“, „Spoiler:“, „Kurz gesagt:“, „Hand aufs Herz:“
  - EN: „The result?“, „The catch?“, „Sound familiar?“, „Here's the kicker:“
- **Erkennung:** ≥1 offensichtlicher Pseudo-Hook in Sachtexten oder ≥2 in Marketingtexten.
- **Korrektur:** Direkt aussagen, was passiert ist. Spannung entsteht durch Inhalt, nicht durch rhetorische Trommelwirbel.

### 3.4 Gleichförmige Satzanfänge & Passiv-Häufung
- **Muster:**
  - ≥3 aufeinanderfolgende Sätze mit gleichem Satzanfang oder gleichem Subjektmuster.
  - Übermäßiges Passiv / unpersönliches „es“ („wird optimiert“, „es empfiehlt sich“, „lässt sich feststellen“): `≥3` pro 200 Wörter.
- **Genre-Ausnahmen:**
  - **Anleitungen / Checklisten:** Wiederholte Imperative sind funktional und kein KI-Signal.
  - **Liedtexte / Rituale / Lyrik:** Refrain- oder gezielte Anapher-Wiederholung ist Stilmittel *(Learning Log #1 & #3)*; nur unmotiviertes Gleichmaß werten.
  - **Technik / Behörde / Wissenschaft:** Fachlich begründetes Vorgangspassiv niedriger gewichten.
- **Korrektur:** Handelnde Personen benennen, Nebensätze/Zeitangaben variieren, aktive Verben wählen.

### 3.5 Synonyme-Rotation (Elegant Variation)
- **Muster:** Krampfhaftes Ausweichen vor Wortwiederholungen: Derselbe Gegenstand heißt in vier Sätzen nacheinander „das Tool“, „die Lösung“, „diese Plattform“, „das Ökosystem“.
- **Erkennung:** ≥3 wechselnde abstrakte Ersatzbegriffe für dasselbe konkrete Objekt innerhalb eines Abschnitts.
- **Korrektur:** Das normale, treffende Wort einfach wiederholen oder ein Pronomen nutzen.

---

## 4. Lexikalische Muster (DE & EN)

### 4.1 Tier 1 — Harte KI-Buzzwords & Übertreibungen (Ziel: 0 Treffer)
- **Deutsch:** *revolutionär, bahnbrechend, einzigartig, Game-Changer / Gamechanger, nahtlos, transformativ, auf das nächste Level, nächstes Level, seinesgleichen sucht, unübertroffen, unvergleichlich, zukunftsweisend (als Werbehülse), unglaublich/erstaunlich/bemerkenswert (als Fülladjektiv).*
- **Englisch:** *delve, tapestry (metaphorisch), beacon, realm, cutting-edge, next-level, state-of-the-art, game-changer, seamless, transformative, testament to, unleash, elevate, embark on a journey.*
- **Korrektur:** Durch messbare Fakten, Vergleiche oder konkrete Wirkung ersetzen.

### 4.2 Tier 2 — Subtile KI-Überschusswörter (Dichte-Signal)
Einzeln völlig normale Wörter — **erst gehäuft (`≥3` Treffer pro 250 Wörter)** ein starkes statistisches KI-Signal:
- **Nomen (DE):** *Herausforderung(en), Landschaft (übertragen), Fundament, Baustein, Schlüsselrolle, Meilenstein, Potenzial, Synergie(n), Katalysator, Geflecht, Balanceakt, Paradigmenwechsel, Facette(n), Kernaspekt, Wechselspiel, Rahmenbedingungen.*
- **Adjektive/Adverbien (DE):** *ganzheitlich, maßgeblich, tiefgreifend, facettenreich, vielschichtig, nachhaltig (übertragen), essenziell, unabdingbar, unverzichtbar, entscheidend, zentral(er/e/es), gezielt(e), nuanciert, lebendig, kraftvoll, zeitlos, mühelos, greifbar, dynamisch, vielfältig, robust, authentisch (als Selbstetikett).*
- **Verben (DE):** *eintauchen (in), beleuchten, verweben, entfesseln, meistern, navigieren (durch), schärfen, unterstreichen, widerspiegeln, prägen.*
- **Englisch (Tier 2):** *holistic, pivotal, intricate, nuanced, multifaceted, landscape, foster, underscore, showcase, vibrant, robust, leverage, streamline, crucial, vital, comprehensive, navigate.*
- **Korrektur:** Konkretes Alltagswort wählen („Problem“ oder „Engpass“ statt „Herausforderung“, „wichtig“ oder Grund nennen statt „entscheidend/maßgeblich“, „prüfen“ statt „beleuchten“).

### 4.3 Hedging-Sprache
- **Muster:** Unbegründete Absicherung in jedem Absatz („könnte“, „möglicherweise“, „in gewisser Weise“, „tendenziell“, „scheint darauf hinzudeuten“).
- **Erkennung:** ≥2 unbegründete Hedge-Phrasen pro Absatz.
- **Genre-Ausnahme:** Bei **wissenschaftlichen, medizinischen, rechtlichen oder prognostischen Texten** ist Hedging fachliche Sorgfalt, kein KI-Signal *(Kalibrierung H4)*. Nur werten, wenn echte Unsicherheit fehlt.
- **Korrektur:** Klar sagen, was man weiß — und offen sagen, was man *nicht* weiß.

### 4.4 Leere Floskeln, Einleitungen & Conclusio-Zwang
- **Verbotene Einstiege & Floskeln:**
  - „In der heutigen (schnelllebigen/digitalen) Welt…“ / „Im digitalen Zeitalter…“
  - „In einer Welt, in der…“
  - „Es ist kein Geheimnis, dass…“ / „Es ist unbestreitbar, dass…“
  - „Es ist wichtig zu beachten / sich vor Augen zu führen…“
  - „Stell dir vor…“ / „Stellen Sie sich vor…“ (als generischer Hook)
  - „Tauchen wir ein in…“ / „Lassen Sie uns eintauchen…“
  - „Das Beste aus beiden Welten“ / „mutig neue Wege gehen“ / „erzählt eine Geschichte“ / „steht der Kunde im Mittelpunkt“ / „Hand in Hand gehen“
  - EN: „In today's fast-paced world…“, „In the ever-evolving landscape…“, „Let's dive in…“, „It's important to note that…“
- **Redundante Einleitung:** Erster Absatz wiederholt nur die Überschrift ohne neuen Inhalt.
- **Conclusio-Zwang:**
  - „Zusammenfassend lässt sich sagen…“, „Insgesamt wird deutlich / zeigt sich…“, „Abschließend lässt sich…“, „Letztendlich…“, „Fest steht:“, „Es ist an der Zeit…“, „Mit diesen Tipps sind Sie bestens gerüstet…“, „Ihr [X] wird es Ihnen danken!“
  - EN: „In conclusion…“, „To summarize…“, „Ultimately…“, „All in all…“
- **Korrektur:** Ersten Absatz oft komplett streichen und mit Absatz 2 beginnen; letzten Absatz weglassen, sobald der letzte konkrete Gedanke steht.

---

## 5. Narrative KI-Muster (Prosa, Szenen, Storytelling)

> Greift voll bei **Narrativ** und anteilig bei **Hybrid**. Bei reinen Fach-/Informationstexten nicht anwenden.

### 5.1 Symbolische Überfrachtung
- **Muster:** Jedes Objekt trägt Bedeutung (Sonne = Hoffnung, Muschel = Vergänglichkeit, Licht = Erinnerung). Kein neutrales Detail.
- **Korrektur:** Funktionslose Beobachtungen einbauen, die nichts „bedeuten“.

### 5.2 Perfekter Dialog
- **Muster:** Jede Dialogzeile ist subtextgeladen, poetisch und thematisch sauber. Keine Unterbrechung, keine Banalität.
- **Korrektur:** Banale, abschweifende oder knappe Zeilen zulassen („Hm“, „Wo ist der Schlüssel?“).

### 5.3 Cinematographische Szenenführung
- **Muster:** Exaktes Kurzfilm-Storyboard (*Establishing Shot → Dialog → Symbol → Klimax → Reflexion → Abgang*).
- **Korrektur:** Mitten im Geschehen starten, Beats auslassen, abrupt enden dürfen.

### 5.4 Emotionale Über-Kalibrierung
- **Muster:** Lückenlos steigende Emotionskurve ohne nüchterne Passage.
- **Korrektur:** Affektiv neutrale Absätze zulassen.

### 5.5 Sentimentaler Schlussbogen
- **Muster:** Letzter Satz bindet alle Fäden zusammen oder biegt ins Universelle („Das hier würde bleiben“, „Manche Erinnerungen verblassen nicht“).
- **Korrektur:** Konkret oder offen enden; dem Leser die Deutung lassen.

### 5.6 Abwesenheit von Rauschen
- **Muster:** Kein Detail ohne dramaturgische Funktion; alles ist auf Wirkung poliert.
- **Korrektur:** Echten Alltagsschutt zulassen (ein Preisaufkleber, eine kaputte Regenrinne, ein unpassendes Detail).

### 5.7 Kommentierte Imperfektion
- **Muster:** KI baut gezielt ein „unperfektes“ Detail ein (schiefes Lametta, krumme Tasse) und erklärt es sofort zur Tugend („aber gerade das machte es perfekt“, „und genau darin lag seine Schönheit“).
- **Korrektur:** Die Unvollkommenheit kommentarlos stehen lassen.

### 5.8 Lyrik & Liedtext (Sonderhinweis)
- **Muster:** Perfekte Paarreime + lückenlose Aufmunterung + feierliche Familien-/Motivationsformeln erzeugen KI-Schlager-Anmutung *(Learning Log #3)*.
- **Ausnahme:** Refrain- und Strukturwiederholungen sind im Lied kein KI-Signal.

---

## 6. Positiv-Muster & Anti-Überkorrektur

### Was menschliche Texte echt wirken lässt (Positiv-Muster)
1. **Spezifik:** Konkrete Zahlen, Namen, Orte, Preise, Zeitpunkte, Eigenheiten („Stand 4, Halle 9“, „30 Sekunden“, „3 von 5“).
2. **Echte Haltung / Kante:** Position beziehen, etwas nervig oder falsch finden, ohne sofort diplomatisch zurückzurudern.
3. **Registertreue Mündlichkeit:** Klingt wie jemand, der in diesem Kanal wirklich schreibt — nicht gestelzt, nicht anbiedernd.
4. **Rhythmuswechsel (Burstiness):** Natürlicher Wechsel aus knappen und ausgreifenden Sätzen.
5. **Unvollkommenheit & Rauschen:** Ein Gedanke endet im Konkreten; ein Nebendetail dient keiner Moral.
6. **Emotionale & sachliche Ehrlichkeit:** Schwächen, Grenzen oder Nichtwissen offen benennen („Keine Ahnung“, „Ein Brett hat einen Wasserfleck“).

### 6.1 Abwesenheit von Positiv-Mustern als Signal
- Bei Texten mit **≥80 Wörtern** und **0 echten Positiv-Mustern**: automatisch **+10% KI-Score** (und besonders kritische Zweitprüfung in der 30–65%-Zone).
- **Ausnahme:** Sehr kurze formelle Sachtexte, Normtexte oder reine Faktenmeldungen (`<80` Wörter oder strikte Protokollform).

### 6.2 Anti-Überkorrektur — Fake-Mündlichkeit vermeiden! (PFLICHT bei Rewrite & Write)
Wenn eine KI versucht „menschlich“ zu klingen, entstehen **Second-Order AI Tells**. Diese sind beim Schreiben und Umschreiben strikt verboten:
- **Keine aufgesetzten Gesprächs-Marker:** Nicht inflationär „Ehrlich gesagt:“, „Ganz ehrlich?“, „Mal Hand aufs Herz:“, „Spoiler:“, „Klingt komisch, ist aber so“, „Kurze Antwort: Nein“ einstreuen.
- **Keine erfundenen Anekdoten oder Fakten:** Niemals „Ich hab das selbst erst gestern erlebt…“ hinzudichten, wenn die Quelle das nicht hergibt! Lieber präziser und konkreter aus dem vorhandenen Stoff schreiben.
- **Kein erzwungenes Semikolon- oder Ausrufezeichen-Feuerwerk:** Semikolons passen in Essays/Fachprosa, nicht in lockere Instagram-Posts oder Kurznachrichten.
- **Keine Glättung echter Emotionen:** Bei persönlichen Briefen/Konflikten *(Learning Log #2)* darf der Humanizer keine berechtigte Härte oder direkte Sprache in therapiehafte Diplomatie umschreiben.
- **Keine Stil-Übernahme:** Immer Rechtschreibung (Standard: moderne deutsche Rechtschreibung, außer Quelle wünscht anderes), Ansprache (Du/Sie) und Stimme der Quelle bewahren.

---

## 7. Genre- & Kanalprofile

### Genres (für Detect-Gewichtung)
| Genre | Erkennungsmerkmale | Fokus | Besonderheiten / Ausnahmen |
|---|---|---|---|
| **Informational** | Blog, Artikel, Ratgeber, Meinung | §1–§4 + §6 | Fach-Hedging bei Wissenschaft/Unsicherheit erlauben |
| **Technical** | Doku, Spec, Brief, Status, Support | §3, §4, §1.2 (Fett-Listen) | Markdown, saubere Listen, Vorgangspassiv & präzise Fachbegriffe sind normal! |
| **Marketing** | Social, Ads, Newsletter, Landingpage | §4.1/4.4, §3.1/3.3, §1.2, §2.2 (Broetry) | CTA erlaubt, aber ohne Pathos/Floskeln |
| **Narrativ** | Geschichte, Szene, Kurzprosa, Tagebuch | §5 (Narrativ) + §6 (Rauschen/Spezifik) | Gedankliche Sprünge, Dialog, Fragmentarität erwünscht |
| **Personal** | E-Mail, Chat, Brief, Grenzsetzung | §4.4, §3.1, §6.2 (Glättung) | Kurztext-Toleranz; emotionale Direktheit schützen |
| **Hybrid** | Storytelling-Marketing, Bericht, Liedtext | Ausgewogen §1–§6 | Bei Liedtexten: Refrainwiederholung ausnehmen |

### Zielkanäle (für Write & Rewrite)
- **Standard (wenn nichts angegeben):** Format, Länge, Du/Sie und Ton der Quelle/Aufgabe übernehmen — **nicht** blind Instagram annehmen!
- **Instagram / Social:** Reiner Plaintext, Leerzeilen-Absätze, Emojis sparsam (nie als Bullet-Ersatz), keine Broetry-Ketten.
- **LinkedIn:** Kein Stakkato-Ein-Satz-Pathos, keine „Das Ergebnis?“-Hooks, klare These statt Moralpredigt.
- **Newsletter / E-Mail:** Kein Markdown, direkte Anrede ohne „Ich hoffe, diese E-Mail findet Sie wohlauf“, konkreter Abschluss.
- **Blog / Fachartikel:** Struktur & Zwischenüberschriften erlaubt, aber variierend statt Schema F.
- **Doku / Product Brief / Support:** Markdown und knappe Listen sind willkommen; Fokus auf aktive, präzise Sprache ohne Buzzwords und ohne Fett-Doppelpunkt-Schablonen.

---

## 8. Scoring-Modell (Widerspruchsfreie SSOT)

Beide Modi rechnen nach derselben transparenten Malus-Formel (alle Werte in Prozentpunkten):

```
Roh-Malus      = Summe der Kategorie-Mali (je Kategorie auf ihr Genre-Cap gedeckelt)
Abwesenheit    = +10, wenn Wortzahl ≥ 80 und 0 echte Positiv-Muster (§6) — sonst 0
Positiv-Bonus  = −(0 bis 15) für echte, nicht-gefakte Positiv-Muster (§6)
KI-Score       = clamp(0, 100, Roh-Malus + Abwesenheit − Positiv-Bonus)
Menschlichkeit = 100 − KI-Score
```

### Kategorie-Caps je Genre (maximale Malus-Punkte pro Block)

| Block | Inhalte | Info / Marketing | Technical / Personal | Narrativ | Hybrid |
|---|---|---:|---:|---:|---:|
| **A. Typografie & Format** | §1.1 Gedankenstriche, §1.2 Format/Markdown/Chatbot-Reste | 15 | 15 | 10 | 12 |
| **B. Struktur & Rhythmus** | §2.1 Triaden/3er-Listen, §2.2 Burstiness/Broetry, §2.3 Spiegelstruktur, §2.4 Übergänge | 20 | 20 | 10 | 18 |
| **C. Syntax & Rhetorik** | §3.1 Neg. Parallelismus, §3.2 Partizipial-Schwänze, §3.3 Pseudo-Hooks, §3.4 Satzanfang/Passiv, §3.5 Synonyme-Rotation | 35 | 30 | 20 | 26 |
| **D. Lexik & Floskeln** | §4.1 Tier-1, §4.2 Tier-2-Dichte, §4.3 Hedging, §4.4 Floskeln/Conclusio, §6.2 Fake-Mündlichkeit | 30 | 30 | 15 | 24 |
| **E. Narrativ / Prosa** | §5.1–§5.7 (Symbolik, Dialog, Storyboard, Über-Kalibrierung, Schluss, Rauschen, Komm. Imperfektion) | 0 | 5 | 45 | 20 |
| **Summe der Caps** | | **100** | **100** | **100** | **100** |

**Aufteilung Deterministisch vs. Semantisch:**
- `scripts/analyze_text.py` misst alle zählbaren Signale aus **A–D** (plus Muster-Hinweise für §5.7 und §6.2) reproduzierbar vor.
- Das LLM ergänzt die rein semantischen Kriterien (§2.3 Spiegelstruktur/Harmonie, §3.5 Synonyme-Rotation, ungelistete leere Metaphern, §5.1–§5.6 Narrativ, Genre-Ausnahmen wie Fach-Hedging, sowie §6 echte Positiv-Muster vs. Fake-Mündlichkeit).
- Doppelzählungen vermeiden: Was der Scanner bereits gezählt hat, nicht ein zweites Mal im Kopf aufschlagen!

### Interpretationsskala (KI-Score)
- **0–15%:** Authentisch menschlich — keine relevanten KI-Signale
- **16–30%:** Überwiegend natürlich — einzelne Auffälligkeiten, optional feinschleifen
- **31–55%:** Deutliche KI-Signale — gezielte Überarbeitung empfohlen
- **56–75%:** Stark KI-geprägt — umfassend umschreiben
- **76–100%:** Lehrbuch-KI — strukturell neu aufbauen

---

## 9. Lernmechanismus (Schlank & Evidenzbasiert)

- **Kein Zwangs-Log bei Routine-Läufen.** In `references/LEARNING_LOG.md` wird nur eingetragen, wenn tatsächlich eine relevante Erkenntnis auftritt:
  1. **Neues KI-Muster** (vom Regelwerk/Scanner übersehen),
  2. **False Positive** (menschlicher Text unnötig bestraft),
  3. **Grenzfall** (KI-Text unter 45% oder menschlicher Text über 25%),
  4. **Mutiertes Muster** (Rewrite erzeugte neue KI-Signale / Fake-Mündlichkeit).
- **Regelanpassung:** Ab `≥3` gleichartigen Einträgen oder nach einem Kalibrierungslauf Regelwerk + `scripts/analyze_text.py` gemeinsam aktualisieren und gegen `references/CALIBRATION_SUITE.md` gegenprüfen.
- **Konservatives Prinzip:** Lieber eine präzise Genre-Ausnahme ergänzen als pauschale Verbote einführen. Keine Änderung ohne Textbeleg.
