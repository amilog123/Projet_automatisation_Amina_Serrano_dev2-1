import streamlit as st
from dotenv import load_dotenv
from agent import creer_agent

load_dotenv()

st.set_page_config(page_title="Agent LangChain", page_icon="🤖")
st.title("🤖 Agent LangChain")

# Sidebar avec les outils disponibles
with st.sidebar:
    st.header("🛠️ Outils disponibles")
    st.markdown("""
    - 🗄️ Base de données clients/produits
    - 📈 Cours boursiers réels (yfinance)
    - 🌍 Recherche web (Tavily)
    - 💼 Calcul de portefeuille
    - 🧮 Calculs financiers (TVA, prêt, intérêts)
    - 💱 Conversion de devises
    - 📝 Analyse de texte
    - 🎯 Recommandation de produits
    - 🐍 Exécution Python
    """)
    if st.button("🔄 Réinitialiser la conversation"):
        st.session_state.messages = []
        st.session_state.agent = creer_agent()
        st.rerun()

# Initialisation de l'agent et de l'historique
if "agent" not in st.session_state:
    with st.spinner("Initialisation de l'agent..."):
        st.session_state.agent = creer_agent()

if "messages" not in st.session_state:
    st.session_state.messages = []

# Affichage de l'historique
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Champ de saisie
if question := st.chat_input("Posez votre question..."):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Réflexion en cours..."):
            result = st.session_state.agent.invoke({"input": question})
            reponse = result["output"]
        st.markdown(reponse)

    st.session_state.messages.append({"role": "assistant", "content": reponse})