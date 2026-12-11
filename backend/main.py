from fastapi import FastAPI
from src.loader import load_data
from src.metrics import run_all_metrics
from src.ranking import get_top_undervalued
from fastapi import HTTPException

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "MLB Player Value API"}

@app.get("/api/seasons")
def get_seasons() -> list[int]:
    return sorted(load_data()["year"].unique().tolist())

@app.get("/api/rankings/{year}")
def get_rankings(year: int):
    df = load_data()
    season_data = df.loc[df["year"] == year].copy()
    if season_data.empty: 
        raise HTTPException(status_code=404, detail=f"{year} season not found")
    
    metrics = run_all_metrics(season_data)
    
    undervalued = get_top_undervalued(metrics)
    if undervalued.empty:
        return []
    
    return undervalued[["name", "year", "salary", "ops", "value_score"]].to_dict(orient="records")
    