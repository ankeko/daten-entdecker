# Projekt: Spotify Top-Songs Explorer

**Ziel:** Du erkundest die meistgehörten Spotify-Songs des Jahres 2023, entdeckst Muster in Musik-Eigenschaften – und baust ein Dashboard, das zeigt was erfolgreiche Songs ausmacht.

**Zeitplan:** ~6 Stunden

---

## Bevor du anfängst

Stelle sicher, dass du beide Setup-Dokumente durchgearbeitet hast:

- [Python-Umgebung einrichten](../instructions/setup_umgebung.md)
- [Claude Code einrichten](../instructions/setup_claude_code.md)

---

## Der Datensatz

Der Datensatz enthält die ~950 meistgestreamten Songs auf Spotify im Jahr 2023 – mit musikalischen Eigenschaften wie Tanzbarkeit, Energie, Stimmung und mehr.

### Herunterladen

Der Datensatz liegt als CSV-Datei vor. Lege die Datei `spotify-2023.csv` in deinen Projektordner und lade sie so:

```python
import pandas as pd

df = pd.read_csv("spotify-2023.csv", encoding="latin-1")

print(df.head())       # Erste 5 Zeilen
print(df.columns)      # Alle Spalten
print(df.shape)        # Wie viele Songs und Spalten?
```

> **Hinweis:** Der Parameter `encoding="latin-1"` ist wichtig, weil der Datensatz Sonderzeichen enthält (z.B. in Künstlernamen).

> **Datei besorgen:** Deine Mentorin stellt dir die CSV-Datei bereit. Sie stammt vom Datensatz ["Most Streamed Spotify Songs 2023"](https://www.kaggle.com/datasets/nelgiriyewithana/top-spotify-songs-2023) auf Kaggle.

### Was ist im Datensatz?

| Spalte | Bedeutung |
|--------|-----------|
| `track_name` | Titel des Songs |
| `artist(s)_name` | Künstlername(n) |
| `streams` | Anzahl der Streams gesamt |
| `released_year` | Erscheinungsjahr |
| `bpm` | Beats per Minute (Tempo) |
| `danceability_%` | Wie tanzbar ist der Song? (0–100) |
| `valence_%` | Stimmung: niedrig = melancholisch, hoch = fröhlich (0–100) |
| `energy_%` | Energie/Intensität des Songs (0–100) |
| `acousticness_%` | Wie akustisch (unverstärkt) klingt der Song? (0–100) |
| `instrumentalness_%` | Wie viel Gesang hat der Song? (niedriger Wert = viel Gesang) |
| `key` | Tonart (C, D, E, F, G, A, B) |
| `mode` | Tongeschlecht (Major = fröhlich, Minor = moll) |

---

## Erste Erkundungsfragen

Diese Fragen helfen dir, den Datensatz kennenzulernen. Nutze Claude Code wenn du nicht weißt wie!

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

### Beispiel-Struktur für Gradio

```python
import gradio as gr
import plotly.express as px
import pandas as pd

df = pd.read_csv("spotify-2023.csv", encoding="latin-1")

# Streams als Zahl sicherstellen
df["streams"] = pd.to_numeric(df["streams"], errors="coerce")

def zeige_scatter(farbe_nach):
    fig = px.scatter(
        df, x="danceability_%", y="energy_%",
        color=farbe_nach if farbe_nach != "Keine" else None,
        hover_name="track_name",
        hover_data=["artist(s)_name", "streams"],
        title="Tanzbarkeit vs. Energie",
        labels={"danceability_%": "Tanzbarkeit", "energy_%": "Energie"}
    )
    return fig

with gr.Blocks() as demo:
    gr.Markdown("# Spotify Top Songs 2023")

    with gr.Row():
        farb_auswahl = gr.Dropdown(
            choices=["Keine", "mode", "key"],
            value="Keine",
            label="Einfärben nach"
        )

    scatter = gr.Plot()
    farb_auswahl.change(fn=zeige_scatter, inputs=farb_auswahl, outputs=scatter)

    # Top-10 Tabelle
    gr.Markdown("## Top 10 Songs nach Streams")
    top10 = df.nlargest(10, "streams")[["track_name", "artist(s)_name", "streams"]]
    gr.DataFrame(value=top10)

demo.launch()
```

---

## Viel Spaß!

Musik und Daten – eine spannende Kombination. Du wirst überrascht sein, wie viel Mathematik hinter einem erfolgreichen Song steckt. Wenn du fertig bist, kannst du dein Dashboard mit `gradio deploy` öffentlich machen.
