"""
api.py – API REST avec FastAPI (D1)
Expose l'agent via des endpoints HTTP.
Lance avec : uvicorn api:app --reload
"""

import os
import sys
from contextlib import asynccontextmanager
from datetime import datetime
from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

sys.path.insert(0, os.path.dirname(__file__))

# ── Modèles Pydantic ──────────────────────────────────────

class QueryRequest(BaseModel):
    question: str
    session_id: Optional[str] = "default"


class QueryResponse(BaseModel):
    session_id: str
    question: str
    reponse: str
    timestamp: str
    succes: bool
    erreur: Optional[str] = None


class PortefeuilleRequest(BaseModel):
    positions: str  # Format : "AAPL:10|MSFT:5|TSLA:3"


class ResetResponse(BaseModel):
    session_id: str
    message: str
    succes: bool


# ── Stockage des sessions ─────────────────────────────────
sessions: dict = {}


def get_or_create_agent(session_id: str):
    """Retourne l'agent existant ou en crée un nouveau pour la session."""
    if session_id not in sessions:
        from agent import creer_agent
        sessions[session_id] = {
            "agent": creer_agent(),
            "created_at": datetime.utcnow().isoformat(),
        }
    return sessions[session_id]["agent"]


# ── Démarrage de l'app ────────────────────────────────────

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialise la base de données au démarrage."""
    from init_db import init_db
    import os
    if not os.path.exists("database.db"):
        init_db()
    yield


app = FastAPI(
    title="Agent Financier IA – API REST",
    description="API REST pour interroger l'agent conversationnel financier (D1)",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── Endpoints ─────────────────────────────────────────────

@app.get("/")
def root():
    """Endpoint de santé."""
    return {
        "status": "ok",
        "service": "Agent Financier IA",
        "version": "1.0.0",
        "endpoints": [
            "POST /api/agent/query",
            "POST /api/agent/reset/{session_id}",
            "GET  /api/sessions",
            "GET  /api/clients",
            "GET  /api/produits",
            "POST /api/portefeuille",
        ],
    }


@app.post("/api/agent/query", response_model=QueryResponse)
def query_agent(body: QueryRequest):
    """
    Envoie une question à l'agent et retourne sa réponse.
    L'historique est conservé par session_id.
    """
    if not body.question.strip():
        raise HTTPException(status_code=400, detail="La question ne peut pas être vide.")

    agent = get_or_create_agent(body.session_id)

    try:
        result = agent.invoke({"input": body.question})
        reponse = result.get("output", "Pas de réponse.")
        return QueryResponse(
            session_id=body.session_id,
            question=body.question,
            reponse=reponse,
            timestamp=datetime.utcnow().isoformat(),
            succes=True,
        )
    except Exception as e:
        return QueryResponse(
            session_id=body.session_id,
            question=body.question,
            reponse="",
            timestamp=datetime.utcnow().isoformat(),
            succes=False,
            erreur=str(e),
        )


@app.post("/api/agent/reset/{session_id}", response_model=ResetResponse)
def reset_session(session_id: str):
    """Réinitialise la mémoire conversationnelle d'une session."""
    if session_id in sessions:
        del sessions[session_id]
        message = f"Session '{session_id}' réinitialisée."
    else:
        message = f"Session '{session_id}' inexistante (rien à faire)."
    return ResetResponse(session_id=session_id, message=message, succes=True)


@app.get("/api/sessions")
def list_sessions():
    """Liste les sessions actives."""
    return {
        "sessions": [
            {"session_id": sid, "created_at": data["created_at"]}
            for sid, data in sessions.items()
        ],
        "total": len(sessions),
    }


@app.get("/api/clients")
def get_clients():
    """Retourne tous les clients depuis la base SQLite."""
    from database import lister_clients
    return {"clients": lister_clients()}


@app.get("/api/clients/{nom}")
def get_client(nom: str):
    """Retourne un client par son nom."""
    from database import rechercher_client
    client = rechercher_client(nom)
    if not client:
        raise HTTPException(status_code=404, detail=f"Client '{nom}' introuvable.")
    return client


@app.get("/api/produits")
def get_produits():
    """Retourne tous les produits depuis la base SQLite."""
    from database import lister_produits
    return {"produits": lister_produits()}


@app.post("/api/portefeuille")
def calculer_portefeuille_api(body: PortefeuilleRequest):
    """
    Calcule la valeur d'un portefeuille boursier.
    Body : { "positions": "AAPL:10|MSFT:5|TSLA:3" }
    """
    from tools.portefeuille import calculer_portefeuille
    resultat = calculer_portefeuille.invoke(body.positions)
    return {"resultat": resultat, "positions": body.positions}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("api:app", host="0.0.0.0", port=8000, reload=True)
