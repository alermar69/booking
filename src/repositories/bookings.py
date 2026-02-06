from datetime import date
from http.client import HTTPException

from sqlalchemy import select

from src.models import BookingsOrm
from src.repositories.base import BaseRepository
from src.repositories.mappers.mappers import BookingDataMapper
from src.repositories.utils import rooms_ids_for_bookings
from src.schemas.bookings import BookingAdd


class BookingsRepository(BaseRepository):
    model = BookingsOrm
    mapper = BookingDataMapper

    async def get_bookings_with_today_checkin(self):
        query = select(BookingsOrm).filter(BookingsOrm.date_from == date.today())
        res = await self.session.execute(query)
        return [
            self.mapper.map_to_domain_entity(booking) for booking in res.scalars().all()
        ]

    async def add_booking(
        self,
        hotel_id: int,
        booking_data: BookingAdd,
    ):
        rooms_ids_to_get = rooms_ids_for_bookings(
            booking_data.date_from, booking_data.date_to, hotel_id
        )

        rooms_ids_to_book_res = await self.session.execute(rooms_ids_to_get)
        rooms_ids_to_book: list[int] = rooms_ids_to_book_res.scalars().all()

        if booking_data.room_id in rooms_ids_to_book:
            new_booking = await self.add(booking_data)
            return new_booking
        else:
            raise HTTPException(500)
