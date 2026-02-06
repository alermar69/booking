from fastapi import APIRouter, HTTPException

from src.api.dependencies import DBDep, UserIdDep
from src.schemas.bookings import BookingAddRequest, BookingAdd

router = APIRouter(prefix="/bookings", tags=["Бронирования"])


@router.post("")
async def add_bookings(
    db: DBDep,
    user_id: UserIdDep,
    booking_data: BookingAddRequest,
):
    room = await db.rooms.get_one_or_none(id=booking_data.room_id)
    if not room:
        raise HTTPException(status_code=404, detail="Такой комнаты не существует")

    hotel = await db.hotels.get_one_or_none(id=room.hotel_id)

    _booking_data = BookingAdd(
        **booking_data.model_dump(),
        user_id=user_id,
        price=room.price,
    )

    booking = await db.bookings.add_booking(
        booking_data=_booking_data,
        hotel_id=hotel.id,
    )
    await db.commit()

    return booking


@router.get("")
async def get_bookings(
    db: DBDep,
):
    return await db.bookings.get_all()


@router.get("/me")
async def get_bookings_me(
    db: DBDep,
    user_id: UserIdDep,
):
    return await db.bookings.get_filtered(user_id=user_id)
