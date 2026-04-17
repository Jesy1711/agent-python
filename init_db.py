"""
init_db.py – Initialise la base de données SQLite (A1)
Crée les tables clients et produits, puis insère les données initiales.
Exécuter une seule fois : python init_db.py
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "database.db")

CLIENTS = [
    {
        "nom": "Alice Dupont",
        "email": "alice.dupont@email.com",
        "telephone": "06 12 34 56 78",
        "statut": "VIP",
        "solde": 15200.50,
        "historique": "Achat Laptop Pro, Achat Souris Ergonomique",
    },
    {
        "nom": "Bob Martin",
        "email": "bob.martin@email.com",
        "telephone": "07 98 76 54 32",
        "statut": "Standard",
        "solde": 850.00,
        "historique": "Achat Clavier Mécanique",
    },
    {
        "nom": "Sophie Bernard",
        "email": "sophie.bernard@email.com",
        "telephone": "06 55 44 33 22",
        "statut": "VIP",
        "solde": 28900.00,
        "historique": "Achat Station de travail, Achat Écran 4K",
    },
    {
        "nom": "Marc Leroy",
        "email": "marc.leroy@email.com",
        "telephone": "07 11 22 33 44",
        "statut": "Premium",
        "solde": 4300.75,
        "historique": "Achat Tablette graphique",
    },
]

PRODUITS = [
    {
        "nom": "Laptop Pro",
        "categorie": "Informatique",
        "prix_ht": 1200.00,
        "tva": 20.0,
        "stock": 15,
        "description": "Ordinateur portable haute performance 16 pouces",
    },
    {
        "nom": "Souris Ergonomique",
        "categorie": "Périphériques",
        "prix_ht": 45.00,
        "tva": 20.0,
        "stock": 80,
        "description": "Souris sans fil ergonomique pour un confort optimal",
    },
    {
        "nom": "Clavier Mécanique",
        "categorie": "Périphériques",
        "prix_ht": 130.00,
        "tva": 20.0,
        "stock": 40,
        "description": "Clavier mécanique rétroéclairé switches Cherry MX",
    },
    {
        "nom": "Station de travail",
        "categorie": "Informatique",
        "prix_ht": 2500.00,
        "tva": 20.0,
        "stock": 5,
        "description": "Station de travail professionnelle pour graphistes et ingénieurs",
    },
    {
        "nom": "Écran 4K",
        "categorie": "Affichage",
        "prix_ht": 620.00,
        "tva": 20.0,
        "stock": 20,
        "description": "Moniteur 4K 27 pouces, 144 Hz, dalle IPS",
    },
    {
        "nom": "Tablette graphique",
        "categorie": "Création",
        "prix_ht": 380.00,
        "tva": 20.0,
        "stock": 12,
        "description": "Tablette graphique professionnelle avec stylet haute précision",
    },
]


def init_db():
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
        print(f"Ancienne base supprimée : {DB_PATH}")

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE clients (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            nom       TEXT NOT NULL,
            email     TEXT,
            telephone TEXT,
            statut    TEXT,
            solde     REAL,
            historique TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE produits (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            nom         TEXT NOT NULL,
            categorie   TEXT,
            prix_ht     REAL,
            tva         REAL,
            stock       INTEGER,
            description TEXT
        )
    """)

    cur.executemany(
        "INSERT INTO clients (nom, email, telephone, statut, solde, historique) "
        "VALUES (:nom, :email, :telephone, :statut, :solde, :historique)",
        CLIENTS,
    )

    cur.executemany(
        "INSERT INTO produits (nom, categorie, prix_ht, tva, stock, description) "
        "VALUES (:nom, :categorie, :prix_ht, :tva, :stock, :description)",
        PRODUITS,
    )

    conn.commit()
    conn.close()
    print(f"Base initialisée avec succès : {DB_PATH}")
    print(f"  → {len(CLIENTS)} clients insérés")
    print(f"  → {len(PRODUITS)} produits insérés")


if __name__ == "__main__":
    init_db()
