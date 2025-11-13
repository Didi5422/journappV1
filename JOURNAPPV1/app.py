import streamlit as st

st.set_page_config(page_title="JOURNAPP", layout="wide")

st.title("🚀 Bienvenue sur JOURNAPP")
st.markdown("""
### Votre journal de trading intelligent 💹  
Connectez-vous, suivez vos trades, analysez vos performances et gérez votre capital facilement.
""")

if st.button("🔐 Aller à la connexion"):
    st.switch_page("pages/1_Connexion.py")
