"""
tools/clients.py – Outils de gestion des clients et produits (base SQLite A1)
"""

from langchain.tools import tool
from database import rechercher_client, rechercher_produit, lister_clients, lister_produits


@tool
def outil_rechercher_client(nom: str) -> str:
    """
    Recherche un client dans la base de données par son nom.
    Retourne ses informations : email, téléphone, statut, solde et historique d'achats.
    """
    client = rechercher_client(nom)
    if not client:
        return f"❌ Client '{nom}' introuvable dans la base de données."
    return (
        f"👤 **{client['nom']}**\n"
        f"  Email : {client['email']}\n"
        f"  Téléphone : {client['telephone']}\n"
        f"  Statut : {client['statut']}\n"
        f"  Solde : {client['solde']:,.2f} €\n"
        f"  Historique : {client['historique']}"
    )


@tool
def outil_rechercher_produit(nom: str) -> str:
    """
    Recherche un produit dans la base de données par son nom.
    Retourne ses informations : catégorie, prix HT, TVA, stock et description.
    """
    produit = rechercher_produit(nom)
    if not produit:
        return f"❌ Produit '{nom}' introuvable dans la base de données."
    prix_ttc = produit["prix_ht"] * (1 + produit["tva"] / 100)
    return (
        f"🛒 **{produit['nom']}**\n"
        f"  Catégorie : {produit['categorie']}\n"
        f"  Prix HT : {produit['prix_ht']:,.2f} €\n"
        f"  TVA : {produit['tva']}%\n"
        f"  Prix TTC : {prix_ttc:,.2f} €\n"
        f"  Stock : {produit['stock']} unités\n"
        f"  Description : {produit['description']}"
    )


@tool
def outil_lister_clients(_: str = "") -> str:
    """
    Liste tous les clients enregistrés dans la base de données.
    Utile pour avoir une vue d'ensemble de la clientèle.
    """
    clients = lister_clients()
    if not clients:
        return "Aucun client dans la base."
    lignes = [f"  • {c['nom']} ({c['statut']}) – solde : {c['solde']:,.2f} €" for c in clients]
    return f"👥 **{len(clients)} clients** :\n" + "\n".join(lignes)


@tool
def outil_lister_produits(_: str = "") -> str:
    """
    Liste tous les produits disponibles dans le catalogue.
    Utile pour voir ce que l'on peut proposer à un client.
    """
    produits = lister_produits()
    if not produits:
        return "Aucun produit dans le catalogue."
    lignes = [
        f"  • {p['nom']} ({p['categorie']}) – {p['prix_ht'] * (1 + p['tva']/100):,.2f} € TTC, stock : {p['stock']}"
        for p in produits
    ]
    return f"📦 **{len(produits)} produits** :\n" + "\n".join(lignes)
