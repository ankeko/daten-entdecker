# Projekt: Klimadaten-Explorer

**Ziel:** Du lädst echte historische Wetterdaten herunter, untersuchst wie sich das Klima in deutschen Städten verändert hat – und baust ein Dashboard, das zeigt ob und wie stark es wärmer wird.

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

Mit diesem Code als Basis kannst du dein Wetter-Dashboard Schritt für Schritt aufbauen.
Suche dir eins der beiden Frameworks aus und kopiere die entsprechende Datei als Startpunkt für dein Pokémon-Dashboard.
Frag Claude Code, wenn du nicht weißt, wie du bestimmte Elemente hinzufügen kannst!

---

## Der Datensatz

Du nutzt echte historische Wetterdaten von **Open-Meteo** – einem kostenlosen, offenen Wetterdienst. Kein Account, kein API-Key nötig – du rufst einfach eine URL auf und bekommst die Daten.

### Daten herunterladen

```python
import requests
import pandas as pd

def lade_wetterdaten(stadt, latitude, longitude, start="1990-01-01", end="2025-12-31"):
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

# Münster laden (Koordinaten: 51.57°N, 7.37°O)
muenster = lade_wetterdaten("Muenster", latitude=51.57, longitude=7.37)

print(muenster.head())
print(muenster.columns)
print(muenster.shape)   # Wie viele Tage hat der Datensatz?

muenster.to_csv("data/wetter_muenster.csv", index=False)
```

> **Hinweis:** Lade dir den Datensatz mit dem Skript oben direkt von der URL und speichere ihn dir lokal, damit du später schneller darauf zugreifen kannst.
Nutze dafür `df.to_csv("data/wetter_muenster.csv", index=False)`.
Danach kannst du die lokale Datei mit `pd.read_csv("data/wetter_muenster.csv")` in deinem Dashboard laden, ohne jedes Mal die Daten aus dem Internet zu holen.

> **Hinweis:** Für weitere Vergleiche kannst du die Daten für andere Städte mit den entsprechenden Koordinaten laden. Einfach die Funktion `lade_wetterdaten()` mit den neuen Koordinaten aufrufen
> und die Daten lokal unter dem Stadtnamen speichern.

### Weitere Städte (Koordinaten zum Ausprobieren)

| Stadt | Latitude | Longitude |
|-------|----------|-----------|
| Berlin | 52.52 | 13.41 |
| München | 48.14 | 11.58 |
| Hamburg | 53.55 | 10.00 |
| Köln | 50.94 | 6.96 |
| Frankfurt | 50.11 | 8.68 |

### Was ist im Datensatz?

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

Fang mit diesen Fragen an – sie helfen dir, den Datensatz zu verstehen.

1. **In welchem Monat ist es in Münster am wärmsten? Am kältesten?**
   Tipp: Gruppiere nach `monat` und berechne den Durchschnitt von `temperature_2m_max`. Zeige das als Balkendiagramm.

2. **Wie viele Hitzetage (Tage mit mehr als 30°C) gab es pro Jahr?**
   Tipp: Filtere zuerst alle Zeilen wo `temperature_2m_max > 30`. Dann zähle pro Jahr.

3. **In welchem Jahr hat es in Münster am meisten geregnet?**
   Tipp: Summiere `precipitation_sum` pro Jahr.

4. **Gab es einen Unterschied zwischen Sommer 2003 und Sommer 2023?**
   Tipp: Filtere jeweils die Monate Juni–August der Jahre 2003 und 2023 und vergleiche die Durchschnittstemperaturen. Der Sommer 2003 war übrigens der heißeste seit Aufzeichnung!

5. **Welcher Tag war der absolute Rekord-Hitzetag in Münster seit 1990?**
   Tipp: `df.nlargest(1, "temperature_2m_max")`

---

## Herausforderungen

Wenn du die Erkundungsfragen bearbeitet hast, versuche dich an diesen kniffligeren Aufgaben:

### Herausforderung 1: Erwärmt sich Münster wirklich?

Zeige mit einer **Trendlinie**, ob die Jahresdurchschnittstemperatur in Münster über die letzten 35 Jahre gestiegen ist.

Schritte:
1. Berechne für jedes Jahr den Durchschnitt der Maximaltemperaturen
2. Zeichne die Jahreswerte als Liniendiagramm
3. Füge eine Trendlinie hinzu

In Plotly geht das so:

```python
import plotly.express as px

jahres_avg = muenster.groupby("jahr")["temperature_2m_max"].mean().reset_index()

fig = px.scatter(
    jahres_avg, x="jahr", y="temperature_2m_max",
    trendline="ols",   # OLS = Ordinary Least Squares = lineare Regression
    title="Temperaturtrend Münster 1990–2024",
    labels={"temperature_2m_max": "Ø Maximaltemperatur (°C)", "jahr": "Jahr"}
)
fig.show()
```

> **Tipp:** Frag Claude Code: *"Was bedeutet 'lineare Regression' und was sagt mir die Steigung der Trendlinie?"*

### Herausforderung 2: Städtevergleich

Lade Daten für zwei Städte (z.B. Münster und Berlin) und vergleiche sie in deinem Dashboard:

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

---

Wenn du fertig bist, kannst du dein Dashboard mit `gradio deploy` öffentlich machen.
## Viel Spaß!
