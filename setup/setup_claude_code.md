# Claude Code einrichten

Claude Code ist ein KI-Assistent, der direkt im Terminal läuft und dir beim Programmieren hilft. Du kannst ihm auf Deutsch oder Englisch Fragen stellen, Aufgaben beschreiben – und er schreibt Code-Vorschläge, erklärt Fehler oder hilft beim Nachdenken.

**Wichtige Regel:** Claude Code macht Vorschläge – du entscheidest. Kopiere nie Code, den du nicht verstehst. Frag nach, bis es klar ist!

---

## 1. Voraussetzungen

Du brauchst:
- **Node.js** (wird für die Installation benötigt): https://nodejs.org → "LTS" Version herunterladen und installieren
- **Python** (vermutlich schon vorhanden): im Terminal prüfen mit `python --version` oder `python3 --version`

---

## 2. Claude Code installieren

Öffne ein Terminal (macOS: Spotlight → "Terminal", Windows: PowerShell) und gib ein:

```bash
npm install -g @anthropic-ai/claude-code
```

Prüfen ob es geklappt hat:

```bash
claude --version
```

---

## 3. API-Key einrichten

Claude Code braucht einen Schlüssel, um mit der KI zu sprechen. Dieser wird dir von deine/r Betreuer/in zur Verfügung gestellt.

So hinterlegst du ihn:

- Editiere ~/.claude/settings.json z.B: mit `vim ~/.claude/settings.json`
- Ersetze den Inhalt der Datei mit folgendem und ersetze den api-key (`xxx`) durch deinen Key. Bei vim startet `i` den Insert/Bearbeitungsmodus:

```yaml
{
   "apiKeyHelper": "echo dummy",
   "releaseChannel": "stable",
   "env": {
      "ANTHROPIC_BASE_URL": "https://api.portkey.ai",
      "ANTHROPIC_CUSTOM_HEADERS": "x-portkey-api-key: xxx",  # hier key ersetzen
      "ANTHROPIC_DEFAULT_SONNET_MODEL": "@vertex-ai/anthropic.claude-sonnet-4-6",
      "ANTHROPIC_DEFAULT_HAIKU_MODEL": "@vertex-ai/anthropic.claude-haiku-4-5@20251001",
      "ANTHROPIC_DEFAULT_OPUS_MODEL": "@vertex-ai/anthropic.claude-opus-4-6",
      "CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS": "1"
   }
}
```
- speicher und schließe die Datei wieder, bei vim mit `:wq`
- prüfe mit `cat ~/.claude/settings.json`, ob du die Datei nun wie gewünscht aussieht

---

## 4. Claude Code starten

Navigiere in deinem Terminal deinen Projektordner und starte Claude Code:

```bash
cd /pfad/zu/deinem/projekt
claude
```

Du siehst jetzt eine Eingabeaufforderung. Tippe deine erste Frage!

---

## 5. Claude Modi

Claude hat 3 verschiedene Modi, um dich bei deiner Arbeit zu unterstützen:

- standard
- accept edits on
- plan mode

Du kannst zwischen ihnen wechseln, indem du SHIFT + TAB auf deiner Tastatur drückst.

---

## 5. Gut fragen – so bekommst du die besten Antworten

Claude Code versteht normale Sprache. Hier ein paar Beispiele, wie du fragen kannst:

**Beim Einstieg:**
> "Ich habe eine CSV-Datei mit Pokémon-Daten geladen. Zeig mir, wie ich die ersten 5 Zeilen ausgebe."

**Wenn etwas nicht funktioniert:**
> "Ich bekomme diesen Fehler: [Fehlermeldung einfügen]. Was bedeutet das und wie fixe ich es?"

**Wenn du etwas nicht verstehst:**
> "Was macht `df.groupby()` genau? Erkläre es mir mit einem einfachen Beispiel."

**Für die UI:**
> "Ich möchte ein Balkendiagramm bauen, das zeigt wie viele Pokémon es pro Typ gibt. Wie mache ich das mit Gradio und Plotly?"

**Nachhaken ist gut:**
> "Das habe ich noch nicht verstanden. Kannst du es anders erklären?"

---

## 7. Beenden

Beende Claude in dem du `/exit` in die Eingabeaufforderung tippst.

---

## 6. Tipps für den Tag

- Fang klein an – lass dir erst zeigen, wie man die Daten lädt, bevor du das Dashboard baust
- Lass Claude Code erklären, was jede Zeile tut, damit du verstehst, was du gerade baust
- Wenn du nicht weiterkommst: Fehler direkt in das Claude-Fenster kopieren
- Speichere deinen Code regelmäßig mit Hilfe von Git! - Bereinige regelmäßig deinen Context, indem du den `/clear` oder `/compact` Befehl von claude nutzt. Dadurch sorgst du dafür, dass Claude sich auf deine letzte Frage fokussiert.
