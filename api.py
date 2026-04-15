from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
from agent import creer_agent
import sqlite3

load_dotenv()

app = FastAPI(title="Agent LangChain API")

agent = creer_agent()

class Query(BaseModel):
    question: str

@app.post("/api/agent/query")
async def query_agent(query: Query):
    """
    Endpoint principal — reçoit une question en langage naturel
    et retourne une réponse structurée en JSON.
    """
    try:
        result = agent.invoke({"input": query.question})
        return {
            "success": True,
            "question": query.question,
            "answer": result["output"]
        }
    except Exception as e:
        return {
            "success": False,
            "question": query.question,
            "answer": f"Erreur : {str(e)}"
        }

@app.get("/api/portfolio")
async def get_portfolio():
    """
    Retourne directement les positions du portefeuille depuis la base de données.
    """
    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute("SELECT symbole, quantite, prix_achat, date_achat FROM positions ORDER BY symbole")
        rows = cursor.fetchall()
        conn.close()
        positions = [
            {
                "symbole": row[0],
                "quantite": row[1],
                "prix_achat": row[2],
                "date_achat": row[3],
                "valeur_achat": round(row[1] * row[2], 2)
            }
            for row in rows
        ]
        return {"success": True, "positions": positions, "count": len(positions)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    return {"message": "Agent LangChain API — fonctionne correctement"}