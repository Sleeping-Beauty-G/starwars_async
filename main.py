import asyncio
import aiohttp

from models import Base, Person
from database import engine, Session
from swapi import fetch_person


async def main():

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with aiohttp.ClientSession() as session:

        tasks = [fetch_person(session, i) for i in range(1, 90)]
        people = await asyncio.gather(*tasks)

        async with Session() as db:
            for person in people:
                if person is None:
                    continue

                db.add(Person(**person))

            await db.commit()


if __name__ == "__main__":
    asyncio.run(main())