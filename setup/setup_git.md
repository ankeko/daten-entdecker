# Git – Versionsgeschichte für deinen Code

Git speichert jeden Zwischenstand deines Projekts. Du kannst jederzeit nachschauen, was du wann geändert hast – oder eine ältere Version wiederherstellen.

---

## Die wichtigsten Befehle

```bash
git status          # Was hat sich verändert?
git add app.py      # Datei für den nächsten Commit vormerken
git add .           # Alle Änderungen vormerken
git commit -m "..."  # Änderungen mit Nachricht speichern
git log --oneline   # Alle bisherigen Commits anzeigen
```

**Typischer Ablauf:**

```bash
git status            # Was ist neu?
git add app.py        # Datei vormerken
git commit -m "feat: Scatter-Plot für Pokémon-Typen hinzugefügt"
```

---

## Conventional Commits – Nachrichten mit System

Eine Commit-Nachricht beginnt immer mit einem **Typ**, damit alle auf einen Blick sehen, was sich geändert hat:

| Typ | Bedeutung | Beispiel |
|-----|-----------|---------|
| `feat` | Neue Funktion | `feat: Filter nach Pokémon-Typ` |
| `fix` | Fehler behoben | `fix: Absturz bei leerem Dropdown` |
| `refactor` | Code aufgeräumt, Verhalten gleich | `refactor: Hilfsfunktion ausgelagert` |
| `style` | Nur Formatierung, kein Logik-Change | `style: Einrückung korrigiert` |
| `docs` | Dokumentation | `docs: README ergänzt` |
| `chore` | Werkzeug / Konfiguration | `chore: ruff konfiguriert` |

**Format:**
```
<typ>: <kurze Beschreibung im Präsens>
```

Gut: `feat: Balkendiagramm für Spotify-Streams ergänzt`
Weniger gut: `änderungen`, `update`, `fix stuff`

---

## Pre-commit Hooks – automatische Codeprüfung

Beim Committen läuft automatisch **ruff**, das deinen Code auf häufige Fehler und schlechte Formatierung prüft.

### Einmalig einrichten

```bash
uv run pre-commit install
```

Ab jetzt prüft ruff jeden Commit automatisch. Falls es Probleme findet, bricht der Commit ab und zeigt dir, was zu korrigieren ist.

### Manuell prüfen (ohne Commit)

```bash
pre-commit run --all-files
```

### Was prüft ruff?

- Nicht benutzte Imports (`import os` aber `os` nie verwendet)
- Offensichtliche Fehler (z.B. Variable falsch geschrieben)
- Einheitliche Formatierung (Einrückung, Leerzeilen, Anführungszeichen)

---

## Spickzettel

```
Situation                  Befehl
─────────────────────────────────────────────────────
Was hat sich geändert?     git status
Änderungen anzeigen        git diff
Datei vormerken            git add dateiname.py
Alles vormerken            git add .
Commit erstellen           git commit -m "feat: ..."
Verlauf anzeigen           git log --oneline
```
