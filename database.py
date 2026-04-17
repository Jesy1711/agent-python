"""
database.py – Accès à la base de données SQLite (A1)
Remplace les dictionnaires CLIENTS et PRODUITS par des requêtes SQL.
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "database.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def rechercher_client(nom: str) -> dict | None:
    """Recherche un client par son nom (insensible à la casse)."""
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM clients WHERE LOWER(nom) = LOWER(?)", (nom,)
        ).fetchone()
    return dict(row) if row else None


def rechercher_produit(nom: str) -> dict | None:
    """Recherche un produit par son nom (insensible à la casse)."""
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM produits WHERE LOWER(nom) = LOWER(?)", (nom,)
        ).fetchone()
    return dict(row) if row else None


def lister_clients() -> list[dict]:
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM clients").fetchall()
    return [dict(r) for r in rows]


def lister_produits() -> list[dict]:
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM produits").fetchall()
    return [dict(r) for r in rows]
