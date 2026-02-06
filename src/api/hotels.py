from datetime import date

from faker import Faker
from fastapi import APIRouter, Body, Query
from fastapi_cache.decorator import cache
from sqlalchemy import insert

from src.api.dependencies import DBDep, PaginationDep
from src.models import HotelsOrm
from src.schemas.hotels import HotelAdd, HotelPatch, openapi_examples_hotels

router = APIRouter(
    prefix="/hotels",
    tags=["Отели"],
)


@router.get("")
@cache(expire=10)
async def get_hotels(
    db: DBDep,
    pagination: PaginationDep,
    title: str | None = Query(None, description="Название отеля"),
    location: str | None = Query(None, description="Адрес отеля"),
    date_from: date = Query(examples=["2025-08-01"]),
    date_to: date = Query(examples=["2025-08-10"]),
):
    per_page = pagination.per_page or 5

    # return await db.hotels.get_all(
    #     location=location,
    #     title=title,
    #     limit=per_page or 5,
    #     offset=(pagination.page - 1) * per_page,
    # )

    return await db.hotels.get_filtered_by_time(
        date_from=date_from,
        date_to=date_to,
        location=location,
        title=title,
        limit=per_page or 5,
        offset=(pagination.page - 1) * per_page,
    )


@router.get("/{hotel_id}")
async def get_hotel(
    db: DBDep,
    hotel_id: int,
):
    return await db.hotels.get_one_or_none(id=hotel_id)


@router.put("/{hotel_id}")
async def update_hotel(
    db: DBDep,
    hotel_id: int,
    hotel_data: HotelAdd,
):
    await db.hotels.edit(data=hotel_data, id=hotel_id)
    await db.commit()
    return {"status": "ok"}


@router.delete("/{hotel_id}")
async def delete_hotel(
    db: DBDep,
    hotel_id: int,
):
    await db.hotels.delete(id=hotel_id)
    await db.commit()
    return {"status": "ok"}


@router.patch(
    "/{hotel_id}",
    summary="Частичное обновление данных об отеле",
    description="<h3>Тут мы частично обновляем данные об отеле: можно отправить name, а можно title</h3>",
)
async def patch_hotel(
    db: DBDep,
    hotel_id: int,
    hotel_data: HotelPatch,
):
    await db.hotels.edit(data=hotel_data, exclude_unset=True, id=hotel_id)
    await db.commit()
    return {"status": "ok"}


@router.post("")
async def create_hotel(
    db: DBDep,
    hotel_data: HotelAdd = Body(openapi_examples=openapi_examples_hotels),
):
    hotel = await db.hotels.add(hotel_data)
    await db.commit()

    return {"status": "ok", "data": hotel}


@router.post("/create_fake_hotels")
async def create_fake_hotels(
    db: DBDep,
):
    fake = Faker("ru-RU")
    values_hotels = [
        {"title": fake.company(), "location": fake.address()} for i in range(20)
    ]

    add_hotel_stmt = insert(HotelsOrm).values(values_hotels)
    await db.session.execute(add_hotel_stmt)
    await db.commit()
