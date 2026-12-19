from fastapi import FastAPI, HTTPException, Query
from app.providers.football_data import FootballDataProvider
from app.analysis.scoring import score_match, decision

app = FastAPI(title="ASTRA FOOTBALL AI", version="1.0.0",
              description="Evidence-first football analysis API. PASS is valid output.")

@app.get("/health")
async def health():
    return {"status": "ok", "service": "ASTRA FOOTBALL AI", "version": "1.0.0"}

@app.get("/fixtures/{competition}")
async def fixtures(competition: str = "PL"):
    try:
        payload = await FootballDataProvider().fixtures(competition.upper())
        matches = payload.get("matches", [])
        return {"competition": competition.upper(), "count": len(matches), "matches": matches}
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc))
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Fixture provider error: {exc}")

@app.get("/analyze/{competition}")
async def analyze(competition: str = "PL",
                  min_score: int = Query(70, ge=0, le=100)):
    try:
        payload = await FootballDataProvider().fixtures(competition.upper())
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc))
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Fixture provider error: {exc}")

    results = []
    for match in payload.get("matches", []):
        breakdown = score_match(match)
        results.append({
            "match_id": match.get("id"),
            "home": match.get("homeTeam", {}).get("name"),
            "away": match.get("awayTeam", {}).get("name"),
            "utc_date": match.get("utcDate"),
            "score": breakdown.total,
            "score_breakdown": breakdown.__dict__,
            "decision": decision(breakdown),
            "reason": "PASS: validated form, odds and/or contextual data are not yet integrated."
        })
    results.sort(key=lambda item: item["score"], reverse=True)
    return {
        "competition": competition.upper(),
        "matches_analyzed": len(results),
        "minimum_score_screen": min_score,
        "odds_screen": {"min": 1.80, "max": 2.20, "status": "not connected"},
        "results": results,
        "notice": "No betting pick is issued without sufficient verified data."
    }
