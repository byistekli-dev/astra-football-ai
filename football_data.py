import httpx
from app.config import settings

class FootballDataProvider:
    async def fixtures(self, competition: str = "PL"):
        if not settings.football_data_token:
            raise RuntimeError("FOOTBALL_DATA_TOKEN is not configured")
        url = f"{settings.football_data_base_url}/competitions/{competition}/matches"
        headers = {"X-Auth-Token": settings.football_data_token}
        async with httpx.AsyncClient(timeout=20) as client:
            response = await client.get(url, headers=headers)
            response.raise_for_status()
            return response.json()
