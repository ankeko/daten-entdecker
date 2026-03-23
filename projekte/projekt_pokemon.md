# Projekt: Pokémon Daten-Explorer

**Ziel:** Du erkundest einen Datensatz mit allen 800 Pokémon, findest interessante Muster – und baust am Ende ein interaktives Dashboard, das deine Erkenntnisse zeigt.

**Zeitplan:** ~6 Stunden

---

## Bevor du anfängst

Stelle sicher, dass du beide Setup-Dokumente durchgearbeitet hast:

- [Python-Umgebung einrichten](../instructions/setup_umgebung.md)
- [Claude Code einrichten](../instructions/setup_claude_code.md)

---

## Der Datensatz

Der Datensatz enthält alle 800 Pokémon mit ihren Kampfwerten, Typen und Generationen.

### Herunterladen – ganz einfach per Code

Du brauchst nichts manuell herunterzuladen. Füge einfach diese Zeile in deinen Python-Code ein:

```python
import pandas as pd

url = "https://gist.githubusercontent.com/armgilles/194bcff35001e7eb53a2a8b441e8b2c6/raw/pokemon.csv"
df = pd.read_csv(url)

print(df.head())       # Erste 5 Zeilen anzeigen
print(df.columns)      # Alle Spalten anzeigen
print(df.shape)        # Wie viele Zeilen und Spalten?
```

### Was ist im Datensatz?

| Spalte | Bedeutung |
|--------|-----------|
| `Name` | Name des Pokémon |
| `Type 1` | Haupttyp (z.B. Fire, Water) |
| `Type 2` | Zweiter Typ (kann leer sein) |
| `HP` | Lebenspunkte |
| `Attack` | Angriffswert |
| `Defense` | Verteidigungswert |
| `Sp. Atk` | Spezialangriff |
| `Sp. Def` | Spezialverteidigung |
| `Speed` | Geschwindigkeit |
| `Total` | Summe aller Werte (Gesamtstärke) |
| `Generation` | Aus welcher Spielgeneration (1–6) |
| `Legendary` | Ist es ein legendäres Pokémon? (True/False) |

---

## Erste Erkundungsfragen

Fang mit diesen Fragen an – sie sind einsteigerfreundlich und helfen dir, den Datensatz zu verstehen. Nutze Claude Code wenn du nicht weißt, wie du sie beantwortest!

1. **Welcher Pokémon-Typ ist am häufigsten?**
   Tipp: Schau dir die Spalte `Type 1` an. Wie kannst du zählen, wie viele Pokémon es pro Typ gibt?

2. **Welches Pokémon hat den höchsten Angriffswert? Und welches die niedrigsten HP?**
   Tipp: Mit `df.sort_values()` kannst du eine Spalte sortieren.

3. **Wie viele Pokémon sind legendär?**
   Tipp: Filtere den Datensatz nach `Legendary == True`.

4. **Gibt es einen Zusammenhang zwischen Angriff und Verteidigung?**
   Tipp: Ein Scatter-Plot mit `plotly.express.scatter()` macht das sichtbar. Gibt es Pokémon, die in beidem stark sind?

5. **Welche Generation hat die im Durchschnitt stärksten Pokémon (höchster `Total`-Wert)?**
   Tipp: `df.groupby("Generation")["Total"].mean()` gibt dir den Durchschnitt pro Generation.

---

## Herausforderungen

Wenn du die Erkundungsfragen bearbeitet hast, versuche dich an diesen kniffligeren Aufgaben:

### Herausforderung 1: Die stärkste Typ-Kombination

Welche Kombination aus `Type 1` und `Type 2` hat im Durchschnitt den höchsten `Total`-Wert?

Hinweise:
- Erstelle eine neue Spalte `Typen` die `Type 1` und `Type 2` zusammenfasst (z.B. "Fire/Water")
- Gruppiere nach dieser neuen Spalte und berechne den Durchschnitt von `Total`
- Zeige die Top 10 Kombinationen

### Herausforderung 2: Der Dream-Team-Builder

Schreibe eine Funktion, die auf Basis von Regeln ein "Traumteam" aus 6 Pokémon vorschlägt:
- Alle 6 sollen unterschiedliche `Type 1` haben (maximale Typenvielfalt)
- Zusammen sollen sie möglichst hohe Gesamtwerte haben
- Zeige das Team als Tabelle im Dashboard an

> **Tipp:** Frag Claude Code: *"Wie wähle ich aus einem DataFrame eine Teilmenge aus, bei der jede Kategorie nur einmal vorkommt?"*

---

## Leitpunkte für dein Dashboard

Dein Dashboard soll jemanden ansprechen, der Pokémon kennt und etwas über die Daten lernen will. Baue es schrittweise auf:

### Must-have (Basis)

- **Balkendiagramm:** Wie viele Pokémon gibt es pro Typ? (Spalte `Type 1`)
- **Top-10-Tabelle:** Die 10 stärksten Pokémon nach `Total`-Wert
- **Filter:** Nutzer kann einen Typ auswählen → Tabelle zeigt nur Pokémon dieses Typs

### Schön zu haben (wenn Zeit bleibt)

- **Scatter-Plot:** Angriff vs. Verteidigung, Punkte nach Typ eingefärbt
- **Vergleich:** Legendäre vs. nicht-legendäre Pokémon in einem Diagramm
- **Generationen-Vergleich:** Durchschnittlicher `Total`-Wert pro Generation als Balkendiagramm

### Beispiel-Struktur für Gradio

```python
import gradio as gr
import plotly.express as px
import pandas as pd

# Daten laden
url = "https://gist.githubusercontent.com/armgilles/194bcff35001e7eb53a2a8b441e8b2c6/raw/pokemon.csv"
df = pd.read_csv(url)
typen = sorted(df["Type 1"].unique().tolist())

def zeige_typ(typ):
    gefiltert = df[df["Type 1"] == typ]
    chart = px.scatter(gefiltert, x="Attack", y="Defense",
                       hover_name="Name", title=f"Pokémon vom Typ {typ}")
    tabelle = gefiltert[["Name", "HP", "Attack", "Defense", "Total"]].head(10)
    return chart, tabelle

with gr.Blocks() as demo:
    gr.Markdown("# Pokémon Explorer")

    with gr.Row():
        typ_auswahl = gr.Dropdown(choices=typen, label="Typ auswählen")

    with gr.Row():
        plot_output = gr.Plot()
        tabelle_output = gr.DataFrame()

    typ_auswahl.change(fn=zeige_typ, inputs=typ_auswahl,
                       outputs=[plot_output, tabelle_output])

demo.launch()
```

> Nutze diesen Code als Startpunkt und baue ihn aus. Frag Claude Code, wenn du weitere Elemente hinzufügen möchtest!

---

## Viel Spaß!

Pokémon-Daten sind perfekt zum Üben: überschaubar, klar strukturiert, und es gibt immer noch eine interessante Frage mehr zu stellen. Wenn du fertig bist, kannst du dein Dashboard mit `gradio deploy` öffentlich machen und den Link teilen.
