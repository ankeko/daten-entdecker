import pandas as pd
import plotly.express as px
import streamlit as st

DATEN = pd.DataFrame(
    {
        "Frucht": ["Äpfel", "Bananen", "Kirschen", "Datteln", "Erdbeeren"],
        "Menge": [30, 45, 20, 35, 50],
        "Kalorien": [72, 120, 95, 180, 45],
        "Vitamin_C": [12, 9, 22, 3, 58],
    }
)

FRUCHT_BILD = "https://picsum.photos/id/102/640/400"

name = st.text_input("Name", placeholder="Gib deinen Namen hier ein...")
st.title(f"Hallo {name}!" if name.strip() else "Hello World!")

diagramm_typ = st.radio("Diagramm-Typ", ["Keins", "Balkendiagramm", "Kreisdiagramm"])

if diagramm_typ != "Keins":
    if diagramm_typ == "Balkendiagramm":
        fig = px.bar(DATEN, x="Frucht", y="Menge", color="Frucht", title="Lieblingsfrüchte")
    else:
        fig = px.pie(DATEN, names="Frucht", values="Menge", title="Lieblingsfrüchte")

    st.plotly_chart(fig)

if "entdecken" not in st.session_state:
    st.session_state.entdecken = False

if st.button("🔍 Entdecken!"):
    st.session_state.entdecken = not st.session_state.entdecken

if st.session_state.entdecken:
    st.markdown("## Nährwert-Analyse")

    col1, col2 = st.columns(2)
    with col1:
        min_vorrat = st.slider("Mindestanzahl im Vorrat", 0, 50, 0, 5)
    with col2:
        ausgewaehlte = st.multiselect(
            "Früchte auswählen",
            options=DATEN["Frucht"].tolist(),
            default=DATEN["Frucht"].tolist(),
        )

    st.image(FRUCHT_BILD, caption="Frische Früchte", use_container_width=True)

    gefiltert = DATEN[DATEN["Menge"] >= min_vorrat]
    if ausgewaehlte:
        gefiltert = gefiltert[gefiltert["Frucht"].isin(ausgewaehlte)]

    if not gefiltert.empty:
        col1, col2 = st.columns(2)
        with col1:
            fig_kalorien = px.bar(
                gefiltert, x="Frucht", y="Kalorien", color="Frucht", title="Kalorien pro 100g"
            )
            st.plotly_chart(fig_kalorien)
        with col2:
            fig_scatter = px.scatter(
                gefiltert,
                x="Kalorien",
                y="Vitamin_C",
                text="Frucht",
                size="Menge",
                title="Kalorien vs. Vitamin C",
                labels={"Kalorien": "Kalorien (pro 100g)", "Vitamin_C": "Vitamin C (mg)"},
            )
            st.plotly_chart(fig_scatter)
    else:
        st.info("Keine Früchte entsprechen dem Filter.")
