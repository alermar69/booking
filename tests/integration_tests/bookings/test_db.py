from datetime import date

from src.schemas.bookings import BookingAdd


async def test_booking_crud(db):
    user = (await db.users.get_all())[0]
    room = (await db.rooms.get_all())[0]
    booking_data = BookingAdd(
        room_id=room.id,
        date_from=date.fromisoformat("2023-12-12"),
        date_to=date.fromisoformat("2024-01-01"),
        user_id=user.id,
        price=100,
    )
    new_booking = await db.bookings.add(booking_data)
    await db.commit()
    print(f"{new_booking=}")
    assert new_booking is not None

    # ---------------------------------------------------------------------
    booking = await db.bookings.get_one_or_none(id=new_booking.id)
    assert booking
    assert booking.id == new_booking.id
    assert booking.room_id == new_booking.room_id

    # ---------------------------------------------------------------------
    update_booking_data = BookingAdd(
        room_id=room.id,
        date_from=date.fromisoformat("2023-12-12"),
        date_to=date.fromisoformat("2024-01-25"),
        user_id=user.id,
        price=100,
    )
    await db.bookings.edit(update_booking_data, id=new_booking.id)
    await db.commit()
    booking = await db.bookings.get_one_or_none(id=new_booking.id)
    assert booking
    assert booking.date_to == date(year=2024, month=1, day=25)

    # ---------------------------------------------------------------------
    await db.bookings.delete(id=new_booking.id)
    booking = await db.bookings.get_one_or_none(id=new_booking.id)
    assert booking is None
