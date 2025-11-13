import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime
from database import DB_PATH, get_user_capital, update_user_capital

st.set_page_config(page_title="Journal de Trading")

if "connecte" not in st.session_state or not st.session_state["connecte"]:
    st.switch_page("pages/1_Connexion.py")

st.title("📘 Journal de Trading")

username = st.session_state["username"]
capital = get_user_capital(username)

# --- Formulaire pour ajouter un trade ---
with st.expander("➕ Ajouter un nouveau trade", expanded=True):
    with st.form("form_trade"):
        date_trade = st.date_input("📅 Date du trade", datetime.now().date())
        pair = st.text_input("💱 Paire de devise (ex: XAUUSD, EURUSD...)")
        type_trade = st.selectbox("🎯 Type de trade", ["Achat", "Vente"])
        somme_risque = st.number_input("💵 Somme risquée ($)", min_value=0.0, step=1.0)
        resultat = st.number_input("📈 Résultat du trade ($)", step=1.0, value=0.0)
        setup = st.text_input("🧩 Setup (ex: Breakout, Wyckoff...)")
        commentaire = st.text_area("🗒️ Commentaire")

        submit = st.form_submit_button("✅ Enregistrer le trade")

    if submit:
        nouveau_capital = capital + resultat
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO trades (username, date, pair, type, somme_risque, resultat, capital_apres_trade, setup, commentaire)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (username, date_trade, pair, type_trade, somme_risque, resultat, nouveau_capital, setup, commentaire))
        conn.commit()
        conn.close()
        update_user_capital(username, nouveau_capital)
        st.success(f"✅ Trade ajouté ! Nouveau capital : {nouveau_capital:.2f} $")

# --- Historique des trades ---
st.markdown("---")
st.subheader("📜 Historique des trades")

conn = sqlite3.connect(DB_PATH)
df = pd.read_sql_query(f"SELECT * FROM trades WHERE username='{username}'", conn)
conn.close()

if not df.empty:
    st.dataframe(df, use_container_width=True)

    st.markdown("### ✏️ Modifier les données manuellement")
    edited_df = st.data_editor(df, use_container_width=True, num_rows="dynamic")

    if st.button("💾 Sauvegarder les modifications"):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM trades WHERE username=?", (username,))
        for _, row in edited_df.iterrows():
            cursor.execute("""
                INSERT INTO trades (username, date, pair, type, somme_risque, resultat, capital_apres_trade, setup, commentaire)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (username, row["date"], row["pair"], row["type"], row["somme_risque"],
                  row["resultat"], row["capital_apres_trade"], row["setup"], row["commentaire"]))
        conn.commit()
        conn.close()
        st.success("✅ Historique mis à jour !")
else:
    st.info("Aucun trade enregistré pour l’instant.")
