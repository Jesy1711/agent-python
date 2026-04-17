"""
tools/finance.py – Cours boursiers réels via yfinance (A2)
Remplace les variations aléatoires par de vraies données de marché.
"""

import yfinance as yf
from langchain.tools import tool


@tool
def obtenir_cours_action(symbole: str) -> str:
    """
    Retourne le cours boursier réel d'une action via yfinance.
    Entrée : symbole boursier (ex: AAPL, LVMH.PA, TSLA, MSFT).
    Retourne le cours actuel, la variation du jour et le volume.
    """
    symbole = symbole.strip().upper()
    try:
        ticker = yf.Ticker(symbole)
        info = ticker.fast_info

        cours = info.last_price
        if cours is None or cours == 0:
            return f"❌ Symbole '{symbole}' introuvable ou données indisponibles."

        ouverture = info.open
        variation = cours - ouverture if ouverture else 0
        variation_pct = (variation / ouverture * 100) if ouverture else 0
        volume = info.three_month_average_volume or 0

        signe = "📈" if variation >= 0 else "📉"
        return (
            f"{signe} **{symbole}**\n"
            f"  Cours actuel : {cours:.2f} {info.currency or 'USD'}\n"
            f"  Variation du jour : {variation:+.2f} ({variation_pct:+.2f}%)\n"
            f"  Volume moyen (3 mois) : {int(volume):,}"
        )
    except Exception as e:
        return f"❌ Erreur lors de la récupération du cours de '{symbole}' : {e}"
