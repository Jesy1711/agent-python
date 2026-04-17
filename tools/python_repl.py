"""
tools/python_repl.py – Intégration de PythonREPLTool (B2)
Permet à l'agent d'écrire et d'exécuter du code Python pour des calculs complexes.

ATTENTION SÉCURITÉ : Cet outil exécute du code Python arbitraire dans le processus courant.
Risques identifiés :
  - Accès au système de fichiers (lecture/écriture/suppression)
  - Accès aux variables d'environnement (clés API, mots de passe)
  - Exécution de commandes shell via os.system() ou subprocess
  - Boucles infinies pouvant bloquer le serveur
  - Imports de bibliothèques malveillantes
Ne JAMAIS utiliser en production sans sandbox isolé (Docker, seccomp, etc.).
En développement, s'assurer que le contexte d'exécution est limité et surveillé.
"""

from langchain_experimental.tools import PythonREPLTool

python_repl = PythonREPLTool()

python_repl.description = (
    "Exécute du code Python pour des calculs complexes ou traitements de données "
    "non couverts par les autres outils : tri et classement d'un portefeuille, "
    "statistiques financières (moyenne, écart-type, corrélation), simulations, "
    "conversions, formatage de données. "
    "Entrée : code Python valide sous forme de chaîne. "
    "Exemple : 'import statistics; data=[10,20,30]; print(statistics.mean(data))'"
)
