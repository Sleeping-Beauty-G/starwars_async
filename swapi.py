import aiohttp

BASE_URL = "https://www.swapi.tech/api/people/"

async def fetch_person(session, person_id):
    url = f"{BASE_URL}{person_id}"

    async with session.get(url) as response:
        if response.status != 200:
            return None

        data = await response.json()
        props = data["result"]["properties"]

        return {
            "id": int(data["result"]["uid"]),
            "name": props["name"],
            "birth_year": props["birth_year"],
            "eye_color": props["eye_color"],
            "gender": props["gender"],
            "hair_color": props["hair_color"],
            "homeworld": props["homeworld"],
            "mass": props["mass"],
            "skin_color": props["skin_color"]
        }