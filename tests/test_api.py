import unittest

from httpx import ASGITransport, AsyncClient

from backend.main import app


class TestRootEndpoint(unittest.IsolatedAsyncioTestCase):
    async def test_root_returns_api_message(self):
        async with AsyncClient(
            transport=ASGITransport(app=app),
            base_url="http://testserver",
        ) as client:
            response = await client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "MLB Player Value API"})


class TestRankingsEndpoint(unittest.IsolatedAsyncioTestCase):
    async def test_rankings_returns_players_for_supported_year(self):
        year = 2015
        async with AsyncClient(
            transport=ASGITransport(app=app),
            base_url="http://testserver",
        ) as client:
            response = await client.get(f"/api/rankings/{year}")

        self.assertEqual(response.status_code, 200)
        rankings = response.json()
        self.assertTrue(rankings)
        self.assertLessEqual(len(rankings), 10)
        for player in rankings:
            self.assertEqual(player.keys(), {"name", "year", "salary", "ops", "value_score"})
            self.assertEqual(player["year"], year)

    async def test_rankings_returns_404_for_unsupported_year(self):
        async with AsyncClient(
            transport=ASGITransport(app=app),
            base_url="http://testserver",
        ) as client:
            response = await client.get("/api/rankings/1900")

        self.assertEqual(response.status_code, 404)
