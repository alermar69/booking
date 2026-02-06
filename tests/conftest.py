import json
from typing import AsyncGenerator

from unittest import mock

mock.patch("fastapi_cache.decorator.cache", lambda *args, **kwargs: lambda f: f).start()

import pytest
from httpx import AsyncClient, ASGITransport

from src.config import settings
from src.database import Base, engine, async_session_maker_null_pool
from src.main import app
from src.models import *  # type: ignore
from src.schemas.hotels import HotelAdd
from src.schemas.rooms import RoomAdd
from src.utils.db_manager import DBManager


@pytest.fixture(scope="session", autouse=True)
async def check_test_mode():
    assert settings.MODE == "TEST"


@pytest.fixture(scope="function")
async def db() -> AsyncGenerator[DBManager, None]:
    async with DBManager(session_factory=async_session_maker_null_pool) as db:
        yield db


# async def get_db_null_pool() -> AsyncGenerator[DBManager, None]:
#     async with DBManager(session_factory=async_session_maker_null_pool) as db:
#         print("ПРИВЕТ Я ПЕРЕЗАПИСАН!")
#         yield db
#
#
# app.dependency_overrides[get_db] = get_db_null_pool


@pytest.fixture(scope="session", autouse=True)
async def setup_database(check_test_mode):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

    with open("tests/mock_hotels.json", encoding="utf-8") as f:
        hotels = json.load(f)
    with open("tests/mock_rooms.json", encoding="utf-8") as f:
        rooms = json.load(f)

    hotels_shema = [HotelAdd.model_validate(hotel) for hotel in hotels]
    rooms_shema = [RoomAdd.model_validate(room) for room in rooms]

    async with DBManager(session_factory=async_session_maker_null_pool) as db_:
        await db_.hotels.add_bulk(hotels_shema)
        await db_.rooms.add_bulk(rooms_shema)
        await db_.commit()


@pytest.fixture(scope="session")
async def ac() -> AsyncGenerator[AsyncClient, None]:
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
    ) as ac:
        yield ac


@pytest.fixture(scope="session", autouse=True)
async def register_user(setup_database, ac):
    await ac.post(
        "/auth/register",
        json={"email": "kot@pes.com", "password": "11"},
    )


@pytest.fixture(scope="session")
async def authenticated_ac(register_user, ac):
    await ac.post(
        "/auth/login",
        json={"email": "kot@pes.com", "password": "11"},
    )

    assert ac.cookies["access_token"]
    yield ac
