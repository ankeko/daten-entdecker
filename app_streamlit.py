import streamlit as st
import plotly.express as px
import pandas as pd

DATEN = pd.DataFrame(
    {
        "Frucht": ["Äpfel", "Bananen", "Kirschen", "Datteln", "Erdbeeren"],
        "Menge": [30, 45, 20, 35, 50],
    }
)

name = st.text_input("Name", placeholder="Gib deinen Namen hier ein...")
st.title(f"Hallo {name}!" if name.strip() else "Hello World!")

diagramm_typ = st.radio("Diagramm-Typ", ["Keins", "Balkendiagramm", "Kreisdiagramm"])

if diagramm_typ != "Keins":
    if diagramm_typ == "Balkendiagramm":
        fig = px.bar(DATEN, x="Frucht", y="Menge", color="Frucht", title="Lieblingsfrüchte")
    else:
        fig = px.pie(DATEN, names="Frucht", values="Menge", title="Lieblingsfrüchte")

    st.plotly_chart(fig)
