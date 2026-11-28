import os
import json
from datetime import datetime, timezone
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import firebase_admin
from firebase_admin import credentials, firestore

firebase_key_json = os.environ.get("FIREBASE_CREDENTIALS")
if not firebase_key_json:
    raise RuntimeError("Brak zmiennej środowiskowej FIREBASE_CREDENTIALS")

cred_dict = json.loads(firebase_key_json)
cred = credentials.Certificate(cred_dict)
firebase_admin.initialize_app(cred)

db = firestore.client()

app = FastAPI(title="Microbit Gra API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ScoreIn(BaseModel):
    id: str
    wynik: int

@app.get("/")
def health_check():
    return {"status": "API działa poprawnie"}

@app.post("/api/scores")
def add_score(data: ScoreIn):
    try:
        doc_ref = db.collection("scores").document()
        doc_ref.set({
            "id": data.id,
            "wynik": data.wynik,
            "created_at": datetime.now(timezone.utc).isoformat()
        })
        return {"status": "zapisano", "id": data.id, "wynik": data.wynik}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/leaderboard")
def get_leaderboard():
    try:
        docs = (
            db.collection("scores")
            .order_by("wynik", direction=firestore.Query.DESCENDING)
            .limit(10)
            .stream()
        )
        results = []
        for doc in docs:
            item = doc.to_dict()
            results.append({
                "id": item.get("id"),
                "wynik": item.get("wynik"),
                "created_at": item.get("created_at")
            })
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
