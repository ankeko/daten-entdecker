import gradio as gr
import plotly.express as px
import pandas as pd

DATEN = pd.DataFrame(
    {
        "Frucht": ["Äpfel", "Bananen", "Kirschen", "Datteln", "Erdbeeren"],
        "Menge": [30, 45, 20, 35, 50],
    }
)


def zeige_dashboard(name, diagramm_typ):
    begruessung = f"# Hallo {name}!" if name.strip() else "# Hello World!"

    if diagramm_typ == "Keins":
        return begruessung, gr.update(visible=False)

    if diagramm_typ == "Balkendiagramm":
        fig = px.bar(DATEN, x="Frucht", y="Menge", color="Frucht", title="Lieblingsfrüchte")
    else:
        fig = px.pie(DATEN, names="Frucht", values="Menge", title="Lieblingsfrüchte")

    return begruessung, gr.update(value=fig, visible=True)


with gr.Blocks() as demo:
    gr.Markdown("Gib deinen Namen ein und wähle einen Diagramm-Typ!")

    with gr.Row():
        name_eingabe = gr.Textbox(label="Dein Name", placeholder="z.B. Tim")
        diagramm_auswahl = gr.Dropdown(
            choices=["Keins", "Balkendiagramm", "Kreisdiagramm"],
            value="Keins",
            label="Diagramm-Typ",
        )

    begruessung_output = gr.Markdown()
    plot_output = gr.Plot()

    eingaben = [name_eingabe, diagramm_auswahl]
    ausgaben = [begruessung_output, plot_output]

    name_eingabe.change(fn=zeige_dashboard, inputs=eingaben, outputs=ausgaben)
    diagramm_auswahl.change(fn=zeige_dashboard, inputs=eingaben, outputs=ausgaben)
    demo.load(fn=zeige_dashboard, inputs=eingaben, outputs=ausgaben)

demo.launch()
