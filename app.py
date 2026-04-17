"""
app.py – Interface web Streamlit (C1)
Lance avec : streamlit run app.py
"""

import streamlit as st
import sys
import os

# Assure que le dossier racine est dans le path Python
sys.path.insert(0, os.path.dirname(__file__))

# ── Configuration de la page ──────────────────────────────
st.set_page_config(
    page_title="Agent Financier IA",
    page_icon="💹",
    layout="wide",
)

# ── Initialisation de l'agent en session ─────────────────
if "agent" not in st.session_state:
    with st.spinner("Chargement de l'agent..."):
        from agent import creer_agent, obtenir_noms_outils
        st.session_state.agent = creer_agent()
        st.session_state.outils = obtenir_noms_outils()

if "historique" not in st.session_state:
    st.session_state.historique = []

# ── Sidebar – Outils disponibles ─────────────────────────
with st.sidebar:
    st.title("🛠️ Outils disponibles")
    st.markdown("L'agent peut utiliser les outils suivants :")
    for outil in st.session_state.outils:
        st.markdown(f"- {outil}")

    st.divider()

    if st.button("🗑️ Réinitialiser la conversation", use_container_width=True):
        st.session_state.historique = []
        from agent import creer_agent
        st.session_state.agent = creer_agent()
        st.success("Conversation réinitialisée !")
        st.rerun()

    st.divider()
    st.caption("💡 **Exemples de questions :**")
    exemples = [
        "Infos sur le client Alice Dupont",
        "Cours de l'action AAPL",
        "Calcule mon portefeuille : AAPL:10|MSFT:5",
        "Actualités financières Apple",
        "Liste tous les produits",
        "Recommande un produit à Sophie Bernard",
    ]
    for ex in exemples:
        if st.button(ex, use_container_width=True, key=f"ex_{ex}"):
            st.session_state.question_rapide = ex
            st.rerun()

# ── Zone principale ───────────────────────────────────────
st.title("💹 Agent Financier IA")
st.caption("Posez vos questions sur les clients, produits, marchés boursiers et actualités financières.")

# Affichage de l'historique
for msg in st.session_state.historique:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Gestion des questions rapides depuis la sidebar
question_initiale = st.session_state.pop("question_rapide", None)

# Champ de saisie
question = st.chat_input("Posez votre question ici...") or question_initiale

if question:
    # Affiche la question de l'utilisateur
    with st.chat_message("user"):
        st.markdown(question)
    st.session_state.historique.append({"role": "user", "content": question})

    # Appel à l'agent
    with st.chat_message("assistant"):
        with st.spinner("L'agent réfléchit..."):
            try:
                result = st.session_state.agent.invoke({"input": question})
                reponse = result.get("output", "Pas de réponse.")
            except Exception as e:
                reponse = f"❌ Erreur : {e}"
        st.markdown(reponse)

    st.session_state.historique.append({"role": "assistant", "content": reponse})
