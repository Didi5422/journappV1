import streamlit as st
from database import get_user, add_user

st.set_page_config(page_title="Connexion", layout="centered")
st.title("🔐 Connexion à JOURNAPP")

# --- SECTION : Connexion ---
st.subheader("Se connecter")

username = st.text_input("Nom d'utilisateur")
password = st.text_input("Mot de passe", type="password")

if st.button("✅ Connexion"):
    user = get_user(username, password)
    if user:
        st.session_state["connecte"] = True
        st.session_state["username"] = username
        st.success(f"Bienvenue, {username} !")
        st.switch_page("pages/2_Journal_de_Trading.py")
    else:
        st.error("❌ Nom d'utilisateur ou mot de passe incorrect")

st.markdown("---")

# --- SECTION : Créer un compte ---
st.subheader("Créer un nouveau compte")

new_username = st.text_input("🆕 Nom d'utilisateur (nouveau)", key="new_username")
new_password = st.text_input("🔑 Mot de passe (nouveau)", type="password", key="new_password")
new_capital = st.number_input("💰 Capital initial ($)", min_value=0.0, step=10.0, key="new_capital")

if st.button("📝 Créer le compte"):
    if new_username and new_password:
        add_user(new_username, new_password, new_capital)
        st.success("✅ Compte créé avec succès ! Vous pouvez maintenant vous connecter.")
    else:
        st.warning("Veuillez remplir tous les champs.")
