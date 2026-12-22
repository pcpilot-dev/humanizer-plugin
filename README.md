# Humanizer — ChatGPT & Codex Plugin (v2.0.0)

Erkennt KI-generierte Texte zuverlässig (DE & EN), befreit bestehende Texte vom KI-Anschein und hilft dabei, neue Texte von Grund auf natürlich zu schreiben (*Write-Clean-First*).

Kombiniert zwei Schichten:
1. **Deterministischer Scanner** (`skills/humanizer/scripts/analyze_text.py`, reines Python 3 ohne externe Pakete) für messbare Signale (Burstiness, Gedankenstriche, Negativ-Parallelismen, Stakkato-Hooks, Partizipial-Schwänze, Tier-1/Tier-2-Überschusswörter, Broetry, Fett-Doppelpunkt-Listen, Fake-Mündlichkeit).
2. **Semantische & Genre-Prüfung** (`skills/humanizer/references/HUMANIZER_RULES.md`) für Struktur, Synonyme-Rotation, narrative KI-Muster, Genre-Ausnahmen und echte menschliche Positiv-Muster.

---

## Nutzung in ChatGPT (Web-App)

### Option A: Persönliches ChatGPT-Konto (per Skill-Upload, 30 Sekunden)
1. Aktuelles Skill-Archiv herunterladen:
   [`humanizer-skill.zip` (neueste Version)](https://github.com/pcpilot-dev/humanizer-plugin/releases/latest/download/humanizer-skill.zip)
2. In ChatGPT links auf **`@ Plugins`** → Tab **`Skills`** klicken.
3. **`Hinzufügen` / `Erstellen`** → **`Vom Computer hochladen`** wählen und `humanizer-skill.zip` hochladen.
4. Ab sofort in jedem Chat mit `@humanizer` aufrufen:
   - *„@humanizer KI-Check: [Text]“* → **Detect-Modus** (KI-Score, Menschlichkeits-Score, Top-3-Hebel)
   - *„@humanizer mach diesen Text menschlich: [Text]“* → **Rewrite-Modus** (mit Vorher-/Nachher-Scan)
   - *„@humanizer schreib mir ohne KI-Anschein eine E-Mail zu …“* → **Write-Modus** (*Write-Clean-First*)

> **Updates:** Wenn eine neue Version erscheint, einfach erneut `humanizer-skill.zip` über denselben Link laden und den Skill aktualisieren.

### Option B: ChatGPT Business / Enterprise / Edu (Automatische Updates)
- Dieses Repository (`https://github.com/pcpilot-dev/humanizer-plugin`) einmal in der **Admin Console** als Plugin-Marketplace eintragen.
- ChatGPT synchronisiert neue Versionen aus `main` automatisch für alle Mitglieder.

### Option C: ChatGPT-Projekt (Alternative ohne Skill-Upload)
1. Neues **Projekt** „Humanizer“ anlegen.
2. `skills/humanizer/references/HUMANIZER_RULES.md` und `skills/humanizer/scripts/analyze_text.py` als Projektdateien hochladen.
3. Den Inhalt von `skills/humanizer/SKILL.md` in die Projekt-Anweisungen kopieren.

---

## Nutzung in Codex / lokalen Agenten

```bash
git clone https://github.com/pcpilot-dev/humanizer-plugin.git
codex plugin marketplace add "$(pwd)/humanizer-plugin"
codex plugin add humanizer
```
