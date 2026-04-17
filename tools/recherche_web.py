"""
tools/recherche_web.py – Recherche web via TavilySearch (A3)
Permet à l'agent de répondre à des questions ouvertes sur l'actualité financière.
"""

import os
from langchain_community.tools.tavily_search import TavilySearchResults

# Récupère la clé API depuis les variables d'environnement
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

# Création de l'outil de recherche web
recherche_web = TavilySearchResults(
    max_results=5,
    description=(
        "Effectue une recherche web en temps réel pour répondre à des questions ouvertes : "
        "actualités financières, résultats trimestriels d'entreprises, informations récentes "
        "sur des sociétés, événements économiques, cours non couverts par les autres outils. "
        "Exemples : 'actualités Apple aujourd'hui', 'résultats trimestriels LVMH', "
        "'taux BCE 2025'. Entrée : une question ou un sujet de recherche en langage naturel."
    ),
)
