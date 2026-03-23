import gradio as gr
import pandas as pd
import plotly.express as px

DATEN = pd.DataFrame(
    {
        "Frucht": ["Äpfel", "Bananen", "Kirschen", "Datteln", "Erdbeeren"],
        "Menge": [30, 45, 20, 35, 50],
        "Kalorien": [72, 120, 95, 180, 45],
        "Vitamin_C": [12, 9, 22, 3, 58],
    }
)

FRUCHT_BILD = "https://picsum.photos/id/102/640/400"


def zeige_dashboard(name, diagramm_typ):
    begruessung = f"# Hallo {name}!" if name.strip() else "# Hello World!"

    if diagramm_typ == "Keins":
        return begruessung, gr.update(visible=False)

    if diagramm_typ == "Balkendiagramm":
        fig = px.bar(DATEN, x="Frucht", y="Menge", color="Frucht", title="Lieblingsfrüchte")
    else:
        fig = px.pie(DATEN, names="Frucht", values="Menge", title="Lieblingsfrüchte")

    return begruessung, gr.update(value=fig, visible=True)


def berechne_naehrwerte(min_vorrat, ausgewaehlte_fruechte):
    if not ausgewaehlte_fruechte:
        ausgewaehlte_fruechte = DATEN["Frucht"].tolist()

    gefiltert = DATEN[
        (DATEN["Menge"] >= min_vorrat) & (DATEN["Frucht"].isin(ausgewaehlte_fruechte))
    ]

    if gefiltert.empty:
        return None, None

    fig_kalorien = px.bar(
        gefiltert, x="Frucht", y="Kalorien", color="Frucht", title="Kalorien pro 100g"
    )
    fig_scatter = px.scatter(
        gefiltert,
        x="Kalorien",
        y="Vitamin_C",
        text="Frucht",
        size="Menge",
        title="Kalorien vs. Vitamin C",
        labels={"Kalorien": "Kalorien (pro 100g)", "Vitamin_C": "Vitamin C (mg)"},
    )
    return fig_kalorien, fig_scatter


def toggle_entdecken(sichtbar, min_vorrat, fruechte):
    neuer_zustand = not sichtbar
    fig_kalorien, fig_scatter = berechne_naehrwerte(min_vorrat, fruechte)
    return gr.update(visible=neuer_zustand), neuer_zustand, fig_kalorien, fig_scatter


with gr.Blocks() as demo:
    with gr.Row():
        name_eingabe = gr.Textbox(label="Name", placeholder="Gib deinen Namen hier ein...")
        diagramm_auswahl = gr.Dropdown(
            choices=["Keins", "Balkendiagramm", "Kreisdiagramm"],
            value="Keins",
            label="Diagramm-Typ",
        )

    begruessung_output = gr.Markdown("# Hello World!")
    plot_output = gr.Plot(visible=False)

    entdecken_btn = gr.Button("🔍 Entdecken!", variant="primary")
    entdecker_sichtbar = gr.State(False)

    with gr.Column(visible=False) as entdecker_bereich:
        gr.Markdown("## Nährwert-Analyse")

        with gr.Row():
            min_vorrat = gr.Slider(
                minimum=0, maximum=50, value=0, step=5, label="Mindestanzahl im Vorrat"
            )
            frucht_auswahl = gr.CheckboxGroup(
                choices=DATEN["Frucht"].tolist(),
                value=DATEN["Frucht"].tolist(),
                label="Früchte auswählen",
            )

        gr.HTML(
            f'<img src="{FRUCHT_BILD}" style="width:80%; height:400px; object-fit:cover; border-radius:40px;">'
        )

        with gr.Row():
            plot_kalorien = gr.Plot()
            plot_scatter = gr.Plot()

    eingaben = [name_eingabe, diagramm_auswahl]
    ausgaben = [begruessung_output, plot_output]

    name_eingabe.change(fn=zeige_dashboard, inputs=eingaben, outputs=ausgaben)
    diagramm_auswahl.change(fn=zeige_dashboard, inputs=eingaben, outputs=ausgaben)
    demo.load(fn=zeige_dashboard, inputs=eingaben, outputs=ausgaben)

    entdecken_btn.click(
        fn=toggle_entdecken,
        inputs=[entdecker_sichtbar, min_vorrat, frucht_auswahl],
        outputs=[entdecker_bereich, entdecker_sichtbar, plot_kalorien, plot_scatter],
    )
    min_vorrat.change(
        fn=berechne_naehrwerte,
        inputs=[min_vorrat, frucht_auswahl],
        outputs=[plot_kalorien, plot_scatter],
    )
    frucht_auswahl.change(
        fn=berechne_naehrwerte,
        inputs=[min_vorrat, frucht_auswahl],
        outputs=[plot_kalorien, plot_scatter],
    )

demo.launch()
