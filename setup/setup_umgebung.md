# Python-Umgebung einrichten

---

## 1. uv installieren

`uv` ist ein modernes Werkzeug, das Python-Umgebungen und Pakete verwaltet – schneller und einfacher als das klassische `pip`.

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Danach Terminal neu starten, dann prüfen ob es geklappt hat:

```bash
uv --version
```

---

## 2. Projektordner anlegen

```bash
mkdir praktikum
cd praktikum
```

---

## 3. Virtuelle Umgebung anlegen

Eine virtuelle Umgebung hält dein Projekt sauber – installierte Pakete bleiben hier und beeinflussen nichts anderes auf deinem Computer.

```bash
uv venv
```

Aktivieren:

```bash
# macOS / Linux:
source .venv/bin/activate

# Windows:
.venv\Scripts\activate
```

Du siehst jetzt `(.venv)` am Anfang deiner Terminal-Zeile – das ist gut!

---

## 4. Pakete installieren

```bash
uv sync
```

`uv sync` liest die `pyproject.toml` und installiert alle Pakete, die dort eingetragen sind.

Was diese Pakete können:

| Paket | Wozu |
|-------|------|
| `pandas` | Daten laden, filtern, analysieren |
| `plotly` | Interaktive Charts und Diagramme |
| `gradio` | Das Dashboard / die UI bauen |
| `requests` | Daten aus dem Internet laden (z.B. APIs) |

**Neues Paket hinzufügen?**

```bash
uv add seaborn
```

`uv add` fügt das Paket zur `pyproject.toml` hinzu *und* installiert es sofort.

---

## 5. Erster Test – funktioniert alles?

Erstelle eine Datei `test.py` und füge folgendes ein:

```python
import pandas as pd
import plotly.express as px
import gradio as gr

print("Alles installiert!")
```

Ausführen:

```bash
python test.py
```

Wenn du `Alles installiert!` siehst – perfekt, du kannst loslegen!

---

## 6. Gradio: Dein Dashboard-Framework

Gradio ist das Framework, mit dem du dein Dashboard baust. Es ist **Open Source** und kostenlos.

### Warum Gradio?

- Sehr einfach zu lernen – wenige Zeilen Code reichen für eine echte UI
- Läuft im Browser, sieht professionell aus
- Du kannst am Ende des Tages eine **öffentliche Web-Adresse** erstellen, die du jemandem schicken kannst

### Hello World mit Gradio

```python
import gradio as gr

def berechne(name):
    return f"Hallo {name}, dein Dashboard startet gleich!"

demo = gr.Interface(fn=berechne, inputs="text", outputs="text")
demo.launch()
```

Ausführen mit `python hello.py` – dann öffnet sich automatisch ein Browser-Fenster.

### Für Dashboards: gr.Blocks()

Für komplexere Layouts (mehrere Diagramme, Filter, Tabellen) nutzt du `gr.Blocks()`:

```python
import gradio as gr
import plotly.express as px
import pandas as pd

df = pd.DataFrame({"Typ": ["Feuer", "Wasser", "Pflanze"], "Anzahl": [12, 15, 10]})

with gr.Blocks() as demo:
    gr.Markdown("# Mein Dashboard")
    plot = gr.Plot(value=px.bar(df, x="Typ", y="Anzahl"))

demo.launch()
```

---

## 7. Dashboard als Webapp veröffentlichen (optional, am Ende des Tages)

Wenn du möchtest, dass dein Dashboard auch von zuhause erreichbar ist:

**Schritt 1:** Kostenlosen Account auf https://huggingface.co erstellen

**Schritt 2:** Im Terminal:
```bash
uv add huggingface_hub
gradio deploy
```

**Schritt 3:** Den Link, den du bekommst, an Freunde oder Familie schicken!

---

## Hinweis für die Mentorin

Falls Gradio Probleme macht, ist Streamlit eine bewährte Alternative (du kennst es bereits):

```bash
uv add streamlit
streamlit run app.py
```

Die Logik und Konzepte sind sehr ähnlich – ein Umstieg ist schnell gemacht.
