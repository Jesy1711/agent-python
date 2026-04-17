"""
tools/portefeuille.py – Calcul de portefeuille boursier (B1)
Calcule la valeur totale d'un portefeuille via yfinance.
"""

import yfinance as yf
from langchain.tools import tool


@tool
def calculer_portefeuille(positions: str) -> str:
    """
    Calcule la valeur totale d'un portefeuille boursier.
    Entrée : liste d'actions au format SYMBOLE:QUANTITE séparés par |
    Exemple : 'AAPL:10|MSFT:5|TSLA:3'
    Retourne la valeur de chaque ligne, la valeur totale et la variation globale du jour.
    """
    if not positions or not positions.strip():
        return "❌ Format attendu : SYMBOLE:QUANTITE|SYMBOLE:QUANTITE (ex: AAPL:10|MSFT:5)"

    lignes = positions.strip().split("|")
    resultats = []
    valeur_totale = 0.0
    variation_totale = 0.0
    erreurs = []

    for ligne in lignes:
        ligne = ligne.strip()
        if ":" not in ligne:
            erreurs.append(f"Format invalide : '{ligne}' (attendu SYMBOLE:QUANTITE)")
            continue

        parts = ligne.split(":", 1)
        symbole = parts[0].strip().upper()
        try:
            quantite = float(parts[1].strip())
        except ValueError:
            erreurs.append(f"Quantité invalide pour '{symbole}'")
            continue

        try:
            ticker = yf.Ticker(symbole)
            info = ticker.fast_info
            cours = info.last_price
            ouverture = info.open or cours

            if not cours:
                erreurs.append(f"Données indisponibles pour '{symbole}'")
                continue

            valeur_ligne = cours * quantite
            variation_jour = (cours - ouverture) * quantite
            variation_pct = ((cours - ouverture) / ouverture * 100) if ouverture else 0
            devise = info.currency or "USD"
            signe = "📈" if variation_jour >= 0 else "📉"

            valeur_totale += valeur_ligne
            variation_totale += variation_jour

            resultats.append(
                f"  {signe} {symbole} × {quantite:.0f} "
                f"= {valeur_ligne:,.2f} {devise} "
                f"({variation_jour:+,.2f} / {variation_pct:+.2f}% aujourd'hui)"
            )
        except Exception as e:
            erreurs.append(f"Erreur pour '{symbole}' : {e}")

    if not resultats:
        return "❌ Aucune position valide trouvée.\n" + "\n".join(erreurs)

    signe_total = "📈" if variation_totale >= 0 else "📉"
    rapport = "📊 **Valeur du portefeuille**\n"
    rapport += "\n".join(resultats)
    rapport += f"\n\n{signe_total} **Valeur totale : {valeur_totale:,.2f}**"
    rapport += f"\n  Variation du jour : {variation_totale:+,.2f}"

    if erreurs:
        rapport += "\n\n⚠️ Avertissements :\n" + "\n".join(f"  - {e}" for e in erreurs)

    return rapport
