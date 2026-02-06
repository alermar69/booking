from src.models import HotelsOrm, RoomsOrm, UsersOrm, BookingsOrm, FacilitiesOrm
from src.repositories.mappers.base import DataMapper
from src.schemas.bookings import Booking
from src.schemas.facilities import Facility
from src.schemas.hotels import Hotel
from src.schemas.rooms import Room, RoomWithRels
from src.schemas.users import User


class HotelDataMapper(DataMapper):
    db_model = HotelsOrm
    shema = Hotel


class RoomDataMapper(DataMapper):
    db_model = RoomsOrm
    shema = Room


class RoomDataWithRelsMapper(DataMapper):
    db_model = RoomsOrm
    shema = RoomWithRels


class UserDataMapper(DataMapper):
    db_model = UsersOrm
    shema = User


class BookingDataMapper(DataMapper):
    db_model = BookingsOrm
    shema = Booking


class FacilityDataMapper(DataMapper):
    db_model = FacilitiesOrm
    shema = Facility
