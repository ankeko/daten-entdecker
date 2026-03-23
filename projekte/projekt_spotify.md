# Projekt: Spotify Top-Songs Explorer

**Ziel:** Du erkundest die meistgehörten Spotify-Songs des Jahres 2023, entdeckst Muster in Musik-Eigenschaften – und baust ein Dashboard, das zeigt was erfolgreiche Songs ausmacht.

**Zeitplan:** ~6 Stunden

---

## Bevor du anfängst

Stelle sicher, dass du beide Setup-Dokumente durchgearbeitet hast:

- [Python-Umgebung einrichten](../instructions/setup_umgebung.md)
- [Claude Code einrichten](../instructions/setup_claude_code.md)

### Startpunkt: Dein erstes Dashboard

Bevor du mit Pokémon-Daten loslegst, schau dir die Starter-App an – sie zeigt dir, wie Gradio und Streamlit grundsätzlich funktionieren:

- **Gradio:** [`../app_gradio.py`](../app_gradio.py) → starten mit `python app_gradio.py`
- **Streamlit:** [`../app_streamlit.py`](../app_streamlit.py) → starten mit `streamlit run app_streamlit.py`

Mit `make gradio` oder `make streamlit` kannst du die Apps auch direkt über Make starten und in deinem Browser öffnen.

Mit diesem Code als Basis kannst du dein Spotify-Dashboard Schritt für Schritt aufbauen.
Suche dir eins der beiden Frameworks aus und kopiere die entsprechende Datei als Startpunkt für dein Pokémon-Dashboard.
Frag Claude Code, wenn du nicht weißt, wie du bestimmte Elemente hinzufügen kannst!

---

## Der Datensatz

Der Datensatz enthält die ~950 meistgestreamten Songs auf Spotify im Jahr 2023 – mit musikalischen Eigenschaften wie Tanzbarkeit, Energie, Stimmung und mehr.

### Herunterladen

Du brauchst nichts manuell herunterzuladen. Füge einfach diese Zeile in deinen Python-Code ein:

```python
import kagglehub
import pandas as pd

# Download latest version
path = kagglehub.dataset_download("nelgiriyewithana/top-spotify-songs-2023")
print("Path to dataset files:", path)

# Lade die CSV-Datei
df = pd.read_csv(f"{path}/spotify-2023.csv", encoding="latin-1")

print(df.head())       # Erste 5 Zeilen
print(df.columns)      # Alle Spalten
print(df.shape)        # Wie viele Songs und Spalten?

df.to_csv("data/spotify_2023.csv", index=False)
```

> **Hinweis:** Der Parameter `encoding="latin-1"` ist wichtig, weil der Datensatz Sonderzeichen enthält (z.B. in Künstlernamen).

> **Hinweis**: Lade dir den Datensatz mit Hilfe des Codes oben von Kaggle herunter und speichere ihn dir lokal, damit du später schneller darauf zugreifen kannst.
Nutze dafür `df.to_csv("data/spotify_2023.csv", index=False)`.
Danach kannst du die lokale Datei mit `pd.read_csv("data/spotify_2023.csv")` in deinem Dashboard laden, ohne jedes Mal die Daten aus dem Internet zu holen.

### Was ist im Datensatz?

| Spalte | Bedeutung |
|--------|-----------|
| `track_name` | Titel des Songs |
| `artist(s)_name` | Künstlername(n) |
| `artist_count` | Anzahl der Künstler, die an dem Song beteiligt sind |
| `released_year` | Erscheinungsjahr |
| `released_month` | Erscheinungsmonat (1–12) |
| `released_day` | Erscheinungstag (1–31) |
| `in_spotify_playlists` | Anzahl der Spotify-Playlists, in denen der Song enthalten ist |
| `in_spotify_charts` | Platzierung in Spotify-Charts (Anzahl der Länder) |
| `streams` | Gesamtanzahl der Streams auf Spotify |
| `in_apple_playlists` | Anzahl der Apple Music-Playlists, in denen der Song enthalten ist |
| `in_apple_charts` | Platzierung in Apple Music-Charts (Anzahl der Länder) |
| `in_deezer_playlists` | Anzahl der Deezer-Playlists, in denen der Song enthalten ist |
| `in_deezer_charts` | Platzierung in Deezer-Charts (Anzahl der Länder) |
| `in_shazam_charts` | Platzierung in Shazam-Charts (Anzahl der Länder) |
| `bpm` | Beats per Minute – Tempo des Songs |
| `key` | Tonart (C, D, E, F, G, A, B) |
| `mode` | Tongeschlecht (Major = Dur/fröhlich, Minor = Moll/nachdenklich) |
| `danceability_%` | Wie tanzbar ist der Song? (0–100) |
| `valence_%` | Stimmung: niedrig = melancholisch, hoch = fröhlich (0–100) |
| `energy_%` | Energie/Intensität des Songs (0–100) |
| `acousticness_%` | Wie akustisch (unverstärkt) klingt der Song? (0–100) |
| `instrumentalness_%` | Anteil an Instrumentalmusik – niedriger Wert = viel Gesang (0–100) |
| `liveness_%` | Klingt der Song wie eine Live-Aufnahme? (0–100) |
| `speechiness_%` | Wie viel gesprochenes Wort enthält der Song? (0–100, hoch = viel Sprache/Rap) |

---

## Erste Erkundungsfragen

Fang mit diesen Fragen an – sie helfen dir, den Datensatz zu verstehen.

1. **Welche Künstler haben die meisten Songs in den Top-Charts?**
   Tipp: Schau dir `artist(s)_name` an. Welche Funktion zählt, wie oft jeder Name vorkommt?

2. **Was sind die 10 Songs mit den meisten Streams?**
   Tipp: Sortiere den Datensatz nach der Spalte `streams` absteigend. Achtung: Prüfe vorher, ob die Spalte als Zahl oder Text geladen wurde – und falls Text: wie wandelst du sie um?

3. **Welche Tonarten (`key`) kommen am häufigsten vor?**
   Tipp: Ähnlich wie Frage 1 – zähle wie oft jede Tonart vorkommt und zeige es als Balkendiagramm.

4. **Gibt es einen Zusammenhang zwischen Tanzbarkeit und Energie?**
   Tipp: Mache einen Scatter-Plot mit `danceability_%` auf der X-Achse und `energy_%` auf der Y-Achse. Was fällt dir auf?

5. **Sind Songs aus bestimmten Jahren tanzbar als andere?**
   Tipp: Gruppiere nach `released_year` und berechne den Durchschnitt von `danceability_%`.

---

## Herausforderungen

Wenn du die Erkundungsfragen bearbeitet hast, versuche dich an diesen kniffligeren Aufgaben:

### Herausforderung 1: Der Mood-Finder

Kategorisiere jeden Song in eine von vier Stimmungen – basierend auf `valence_%` und `energy_%`:

| Stimmung | Valence | Energy |
|----------|---------|--------|
| Fröhlich | hoch (≥50) | hoch (≥50) |
| Euphorisch/Aufgedreht | niedrig (<50) | hoch (≥50) |
| Melancholisch | niedrig (<50) | niedrig (<50) |
| Entspannt/Chill | hoch (≥50) | niedrig (<50) |

Zeige im Dashboard:
- Wie viele Songs fallen in jede Kategorie?
- Welche Songs sind in jeder Kategorie am meisten gestreamt?

> **Tipp:** Frag Claude Code: *"Wie erstelle ich in pandas eine neue Spalte basierend auf Bedingungen in zwei anderen Spalten?"*

### Herausforderung 2: Was macht einen Hit aus?

Vergleiche die Top-100-Songs (nach Streams) mit den restlichen Songs. Unterscheiden sie sich in den Audio-Features?

Stelle Hypothesen auf: z.B. "Hits sind tanzbarere?" – und überprüfe sie mit Daten!

---

## Leitpunkte für dein Dashboard

Dein Dashboard soll Musik-Fans ansprechen und zeigen, was hinter den Stream-Zahlen steckt.

### Must-have (Basis)

- **Top-10-Songs-Tabelle:** Titel, Künstler, Stream-Anzahl
- **Balkendiagramm:** Beliebteste Tonarten oder meistvertretene Künstler
- **Scatter-Plot:** Tanzbarkeit vs. Energie (jeder Punkt = ein Song)

### Schön zu haben (wenn Zeit bleibt)

- **Mood-Karte:** Songs nach Stimmung eingefärbt auf dem Scatter-Plot
- **Filter:** Nutzer gibt einen Künstler ein → Dashboard zeigt nur seine Songs
- **Jahres-Slider:** Nur Songs aus einem bestimmten Erscheinungsjahr anzeigen

---

Wenn du fertig bist, kannst du dein Dashboard mit `gradio deploy` öffentlich machen.

## Viel Spaß!
