import streamlit as st
from database import get_user_capital, update_user_capital

st.set_page_config(page_title="Profil utilisateur")

if "connecte" not in st.session_state or not st.session_state["connecte"]:
    st.switch_page("pages/1_Connexion.py")

st.title("👤 Profil utilisateur")

username = st.session_state["username"]
capital = get_user_capital(username)

st.subheader(f"Bienvenue, {username} !")
st.metric("💰 Capital actuel", f"{capital:.2f} $")

nouveau_capital = st.number_input("Modifier le capital ($)", value=capital, step=10.0)
if st.button("💾 Mettre à jour le capital"):
    update_user_capital(username, nouveau_capital)
    st.success(f"Capital mis à jour à {nouveau_capital:.2f} $")
