from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import math
import hashlib

app = FastAPI()

# CORS for your extension
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # tighten to your domain if you prefer
    allow_credentials=False,
    allow_methods=["GET","POST","OPTIONS"],
    allow_headers=["*"],
)

class Matchup(BaseModel):
    homeTeamName: str
    awayTeamName: str

def score_from_name(name: str, base: float = 108.0, spread: float = 12.0) -> float:
    """
    Deterministic 'prediction' from a string.
    Replace with real model later. Keeps outputs stable per team name.
    """
    h = int(hashlib.sha256(name.encode("utf-8")).hexdigest(), 16)
    # map to [-1,1]
    z = ((h % 10000) / 5000.0) - 1.0
    return round(base + spread * z, 1)

def win_prob(home: float, away: float) -> float:
    # simple logistic on score diff
    diff = home - away
    return 1.0 / (1.0 + math.exp(-diff / 6.0))

@app.post("/predict")
def predict(m: Matchup):
    home = score_from_name(m.homeTeamName)
    away = score_from_name(m.awayTeamName)
    p = win_prob(home, away)
    return {
        "home": home,
        "away": away,
        "winProbHome": round(p, 3)
    }

@app.get("/health")
def health():
    return {"ok": True}
