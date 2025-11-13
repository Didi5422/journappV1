import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
from database import DB_PATH

st.set_page_config(page_title="Analyse BI", layout="wide")

if "connecte" not in st.session_state or not st.session_state["connecte"]:
    st.switch_page("pages/1_Connexion.py")

st.title("📊 Tableau de bord d'analyse BI")

username = st.session_state["username"]
conn = sqlite3.connect(DB_PATH)
df = pd.read_sql_query(f"SELECT * FROM trades WHERE username='{username}'", conn)
conn.close()

if df.empty:
    st.warning("Aucun trade enregistré pour le moment.")
else:
    df["date"] = pd.to_datetime(df["date"])
    st.metric("💰 Capital actuel", f"{df['capital_apres_trade'].iloc[-1]:.2f} $")

    # Choix de la période d'analyse
    filtre = st.selectbox("📆 Période d'analyse", ["Semaine", "Mois", "Année"])
    if filtre == "Semaine":
        df["periode"] = df["date"].dt.strftime("%Y-%U")
    elif filtre == "Mois":
        df["periode"] = df["date"].dt.strftime("%Y-%m")
    else:
        df["periode"] = df["date"].dt.year

    # Diagramme évolution du capital
    st.subheader("📈 Évolution du capital dans le temps")
    fig = px.bar(df, x="periode", y="capital_apres_trade", title="Évolution du capital", text_auto=True)
    st.plotly_chart(fig, use_container_width=True)

    # Résultats par paire
    st.subheader("💹 Performance par paire")
    fig2 = px.bar(df, x="pair", y="resultat", color="type", barmode="group")
    st.plotly_chart(fig2, use_container_width=True)

    # Setup les plus fréquents
    st.subheader("🧩 Répartition des setups")
    fig3 = px.pie(df, names="setup", title="Répartition des setups utilisés")
    st.plotly_chart(fig3, use_container_width=True)
