# ASTRA FOOTBALL AI

Football match analysis API — V1 foundation.

## Features
- Pre-match fixture retrieval from football-data.org
- Transparent 100-point screening rubric
- One strongest candidate per match, or PASS
- Configurable odds screening range (default 1.80–2.20)
- No fabricated live stats: live analysis returns insufficient-data unless a verified live-data provider is configured

## Setup
1. Copy `.env.example` to `.env`
2. Add your football-data.org token as `FOOTBALL_DATA_TOKEN`
3. Install: `pip install -r requirements.txt`
4. Run: `uvicorn app.main:app --reload`
5. Open: http://127.0.0.1:8000/docs

The free football-data.org tier has competition and request limitations. The app does not claim bookmaker odds or live event statistics unless a provider is explicitly integrated.
