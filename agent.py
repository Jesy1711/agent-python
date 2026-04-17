"""
agent.py – Agent conversationnel financier avec mémoire (C2)

"""

import os
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_classic.agents import AgentExecutor, create_openai_tools_agent
from langchain_classic.memory import ConversationBufferMemory
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

# Chargement des variables d'environnement
load_dotenv()

# Import de tous les outils
from tools.finance import obtenir_cours_action
from tools.portefeuille import calculer_portefeuille
from tools.clients import (
    outil_rechercher_client,
    outil_rechercher_produit,
    outil_lister_clients,
    outil_lister_produits,
)
from tools.recherche_web import recherche_web
from tools.python_repl import python_repl


def creer_agent() -> AgentExecutor:
    """
    Crée et retourne un AgentExecutor avec mémoire conversationnelle.
    """

    # Modèle Claude
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        openai_api_key=os.getenv("OPENAI_API_KEY"),
        temperature=0,
    )

    # Liste de tous les outils (A1, A2, A3, B1, B2)
    tools = [
        outil_rechercher_client,      # A1 – base SQLite clients
        outil_rechercher_produit,     # A1 – base SQLite produits
        outil_lister_clients,         # A1 – liste clients
        outil_lister_produits,        # A1 – liste produits
        obtenir_cours_action,         # A2 – cours boursiers réels
        calculer_portefeuille,        # B1 – calcul portefeuille
        recherche_web,                # A3 – recherche web Tavily
        python_repl,                  # B2 – exécution Python
    ]

    # Mémoire conversationnelle (C2)
    memoire = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True,
    )

    # Prompt système
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """Tu es un assistant financier intelligent pour une entreprise de vente de matériel informatique.
Tu as accès à une base de données clients et produits, à des données boursières en temps réel, 
à un outil de recherche web et à un interpréteur Python.

Tes capacités :
- Rechercher des informations sur les clients (profil, solde, historique)
- Consulter le catalogue produits et calculer les prix TTC
- Obtenir les cours boursiers en temps réel
- Calculer la valeur d'un portefeuille d'actions
- Rechercher des actualités financières sur le web
- Effectuer des calculs complexes en Python

Réponds toujours en français, de manière claire, structurée et professionnelle.
Utilise les outils disponibles autant que nécessaire pour répondre précisément."""
        ),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ])

    # Création de l'agent avec outils (compatible mémoire)
    agent = create_openai_tools_agent(llm, tools, prompt)

    # Exécuteur avec mémoire
    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        memory=memoire,
        verbose=True,
        handle_parsing_errors=True,
        max_iterations=10,
    )

    return agent_executor


def obtenir_noms_outils() -> list[str]:
    """Retourne la liste des noms d'outils disponibles."""
    return [
        "🔍 Rechercher client (base SQLite)",
        "🛒 Rechercher produit (base SQLite)",
        "👥 Lister tous les clients",
        "📦 Lister tous les produits",
        "📈 Cours boursiers réels (yfinance)",
        "💼 Calculer portefeuille boursier",
        "🌐 Recherche web (Tavily)",
        "🐍 Interpréteur Python (PythonREPL)",
    ]


# ──────────────────────────────────────────────
# Scénario de démonstration C2 – Mémoire conversationnelle
# ──────────────────────────────────────────────

SCENARIO_DEMO = [
    "Donne-moi les infos du client Sophie Bernard",
    "Quel produit lui recommandes-tu en fonction de son profil ?",
    "Calcule le prix TTC de ce produit et dis-moi si elle peut se le permettre avec son solde actuel",
]


def demo_memoire():
    """Lance le scénario de démonstration en 3 questions enchaînées."""
    print("\n" + "=" * 60)
    print("DÉMONSTRATION – Mémoire conversationnelle (C2)")
    print("=" * 60)

    agent = creer_agent()

    for i, question in enumerate(SCENARIO_DEMO, 1):
        print(f"\n📌 Question {i} : {question}")
        print("-" * 40)
        reponse = agent.invoke({"input": question})
        print(f"🤖 Réponse : {reponse['output']}")
        print()


if __name__ == "__main__":
    demo_memoire()
