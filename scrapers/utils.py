from httpx import AsyncClient


async def fetch(url: str) -> str:
    async with AsyncClient() as client:
        response = await client.get(url)
        response.raise_for_status()
        return response.text
