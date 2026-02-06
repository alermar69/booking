from pydantic import BaseModel, ConfigDict

from src.schemas.facilities import Facility


class RoomAddRequest(BaseModel):

    title: str
    description: str | None = None
    price: int
    quantity: int
    facilities_ids: list[int] = []


class RoomAdd(BaseModel):
    hotel_id: int
    title: str
    description: str | None = None
    price: int
    quantity: int


class Room(RoomAddRequest):
    id: int
    hotel_id: int

    model_config = ConfigDict(from_attributes=True)


class RoomWithRels(Room):
    facilities: list[Facility]


class RoomPatchRequest(BaseModel):
    title: str | None = None
    description: str | None = None
    price: int | None = None
    quantity: int | None = None
    facilities_ids: list[int] | None = None


class RoomPatch(RoomPatchRequest):
    hotel_id: int | None = None


openapi_examples_rooms = {
    "1": {
        "summary": "Люкс",
        "value": {
            "title": "люкс",
            "description": "супер номер",
            "price": 240,
            "quantity": 2,
            "facilities_ids": [],
        },
    },
    "2": {
        "summary": "Стандарт",
        "value": {
            "title": "стандарт",
            "description": "номер",
            "price": 80,
            "quantity": 3,
            "facilities_ids": [],
        },
    },
}
