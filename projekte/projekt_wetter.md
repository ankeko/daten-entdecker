# Projekt: Klimadaten-Explorer

**Ziel:** Du lädst echte historische Wetterdaten herunter, untersuchst wie sich das Klima in deutschen Städten verändert hat – und baust ein Dashboard, das zeigt ob und wie stark es wärmer wird.

**Zeitplan:** ~6 Stunden

---

## Bevor du anfängst

Stelle sicher, dass du beide Setup-Dokumente durchgearbeitet hast:

- [Python-Umgebung einrichten](../instructions/setup_umgebung.md)
- [Claude Code einrichten](../instructions/setup_claude_code.md)

Zusätzlich brauchst du ein weiteres Paket:

```bash
pip install requests
```

---

## Der Datensatz

Du nutzt echte historische Wetterdaten von **Open-Meteo** – einem kostenlosen, offenen Wetterdienst. Kein Account, kein API-Key nötig – du rufst einfach eine URL auf und bekommst die Daten.

### Daten herunterladen

```python
import requests
import pandas as pd

def lade_wetterdaten(stadt, latitude, longitude, start="1990-01-01", end="2024-12-31"):
    url = "https://archive-api.open-meteo.com/v1/archive"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": start,
        "end_date": end,
        "daily": ["temperature_2m_max", "temperature_2m_min", "precipitation_sum"],
        "timezone": "Europe/Berlin"
    }
    response = requests.get(url, params=params)
    daten = response.json()

    df = pd.DataFrame(daten["daily"])
    df["date"] = pd.to_datetime(df["time"])
    df["stadt"] = stadt
    df["jahr"] = df["date"].dt.year
    df["monat"] = df["date"].dt.month
    return df

# Berlin laden (Koordinaten: 52.52°N, 13.41°O)
berlin = lade_wetterdaten("Berlin", latitude=52.52, longitude=13.41)

print(berlin.head())
print(berlin.columns)
print(berlin.shape)   # Wie viele Tage hat der Datensatz?
```

### Weitere Städte (Koordinaten zum Ausprobieren)

| Stadt | Latitude | Longitude |
|-------|----------|-----------|
| Berlin | 52.52 | 13.41 |
| München | 48.14 | 11.58 |
| Hamburg | 53.55 | 10.00 |
| Köln | 50.94 | 6.96 |
| Frankfurt | 50.11 | 8.68 |

### Was bekommst du?

| Spalte | Bedeutung |
|--------|-----------|
| `time` | Datum (YYYY-MM-DD) |
| `temperature_2m_max` | Maximale Tagestemperatur in °C |
| `temperature_2m_min` | Minimale Tagestemperatur in °C |
| `precipitation_sum` | Niederschlag in mm |
| `date` | Datum als Python-Datum-Objekt |
| `jahr` | Nur das Jahr |
| `monat` | Nur der Monat (1–12) |

---

## Erste Erkundungsfragen

Diese Fragen helfen dir, die Daten kennenzulernen:

1. **In welchem Monat ist es in Berlin am wärmsten? Am kältesten?**
   Tipp: Gruppiere nach `monat` und berechne den Durchschnitt von `temperature_2m_max`. Zeige das als Balkendiagramm.

2. **Wie viele Hitzetage (Tage mit mehr als 30°C) gab es pro Jahr?**
   Tipp: Filtere zuerst alle Zeilen wo `temperature_2m_max > 30`. Dann zähle pro Jahr.

3. **In welchem Jahr hat es in Berlin am meisten geregnet?**
   Tipp: Summiere `precipitation_sum` pro Jahr.

4. **Gab es einen Unterschied zwischen Sommer 2003 und Sommer 2023?**
   Tipp: Filtere jeweils die Monate Juni–August der Jahre 2003 und 2023 und vergleiche die Durchschnittstemperaturen. Der Sommer 2003 war übrigens der heißeste seit Aufzeichnung!

5. **Welcher Tag war der absolute Rekord-Hitzetag in Berlin seit 1990?**
   Tipp: `df.nlargest(1, "temperature_2m_max")`

---

## Herausforderungen

### Herausforderung 1: Erwärmt sich Berlin wirklich?

Zeige mit einer **Trendlinie**, ob die Jahresdurchschnittstemperatur in Berlin über die letzten 35 Jahre gestiegen ist.

Schritte:
1. Berechne für jedes Jahr den Durchschnitt der Maximaltemperaturen
2. Zeichne die Jahreswerte als Liniendiagramm
3. Füge eine Trendlinie hinzu

In Plotly geht das so:

```python
import plotly.express as px

jahres_avg = berlin.groupby("jahr")["temperature_2m_max"].mean().reset_index()

fig = px.scatter(
    jahres_avg, x="jahr", y="temperature_2m_max",
    trendline="ols",   # OLS = Ordinary Least Squares = lineare Regression
    title="Temperaturtrend Berlin 1990–2024",
    labels={"temperature_2m_max": "Ø Maximaltemperatur (°C)", "jahr": "Jahr"}
)
fig.show()
```

> **Tipp:** Frag Claude Code: *"Was bedeutet 'lineare Regression' und was sagt mir die Steigung der Trendlinie?"*

### Herausforderung 2: Städtevergleich

Lade Daten für zwei Städte (z.B. Berlin und München) und vergleiche sie in deinem Dashboard:

- Haben beide den gleichen Temperaturtrend?
- Wo regnet es mehr?
- Lass den Nutzer im Dashboard selbst zwei Städte auswählen und vergleichen!

---

## Leitpunkte für dein Dashboard

Dein Dashboard soll zeigen: "Was verraten uns 35 Jahre Wetterdaten über den Klimawandel?"

### Must-have (Basis)

- **Monatlicher Temperaturverlauf:** Balkendiagramm der Durchschnittstemperaturen pro Monat
- **Hitzetage pro Jahr:** Balkendiagramm – steigt die Zahl der Hitzetage?
- **Temperaturtrend:** Scatter-Plot mit Trendlinie über alle Jahre

### Schön zu haben (wenn Zeit bleibt)

- **Jahres-Slider:** Nutzer wählt einen Zeitraum (z.B. 2000–2024)
- **Stadtauswahl:** Dropdown mit mehreren Städten
- **Niederschlag:** Zweiter Tab oder Abschnitt mit Regendaten

### Beispiel-Struktur für Gradio

```python
import gradio as gr
import plotly.express as px
import pandas as pd
import requests

STAEDTE = {
    "Berlin": (52.52, 13.41),
    "München": (48.14, 11.58),
    "Hamburg": (53.55, 10.00),
}

def lade_wetterdaten(stadt, latitude, longitude):
    url = "https://archive-api.open-meteo.com/v1/archive"
    params = {
        "latitude": latitude, "longitude": longitude,
        "start_date": "1990-01-01", "end_date": "2024-12-31",
        "daily": ["temperature_2m_max", "precipitation_sum"],
        "timezone": "Europe/Berlin"
    }
    r = requests.get(url, params=params).json()
    df = pd.DataFrame(r["daily"])
    df["date"] = pd.to_datetime(df["time"])
    df["jahr"] = df["date"].dt.year
    df["stadt"] = stadt
    return df

def zeige_trend(stadtname):
    lat, lon = STAEDTE[stadtname]
    df = lade_wetterdaten(stadtname, lat, lon)
    jahres_avg = df.groupby("jahr")["temperature_2m_max"].mean().reset_index()
    fig = px.scatter(
        jahres_avg, x="jahr", y="temperature_2m_max",
        trendline="ols",
        title=f"Temperaturtrend {stadtname} 1990–2024"
    )
    return fig

with gr.Blocks() as demo:
    gr.Markdown("# Klimadaten Explorer")
    stadt = gr.Dropdown(choices=list(STAEDTE.keys()), value="Berlin", label="Stadt")
    trend_plot = gr.Plot()
    stadt.change(fn=zeige_trend, inputs=stadt, outputs=trend_plot)
    demo.load(fn=zeige_trend, inputs=stadt, outputs=trend_plot)

demo.launch()
```

> **Hinweis:** Das Laden der Daten dauert beim ersten Mal ein paar Sekunden (echter API-Aufruf). Das ist normal!

---

## Viel Spaß!

Du arbeitest hier mit echten Messdaten des Deutschen Wetterdienstes und anderer Quellen – genauso wie Klimaforscher. Was du entdeckst, ist keine Simulation: es ist die Realität. Wenn du fertig bist, kannst du dein Dashboard mit `gradio deploy` öffentlich machen.
