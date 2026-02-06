from pydantic import BaseModel, ConfigDict


class HotelAdd(BaseModel):
    title: str
    location: str


class Hotel(HotelAdd):
    id: int

    model_config = ConfigDict(from_attributes=True)


class HotelPatch(BaseModel):
    title: str | None = None
    location: str | None = None


openapi_examples_hotels = {
    "1": {
        "summary": "Сочи",
        "value": {
            "title": "Отель Сочи 5 звезд у моря",
            "location": "sochi_u_moray",
        },
    },
    "2": {
        "summary": "Дубай",
        "value": {
            "title": "Отель Дубай у фонтана",
            "location": "dubai_fountain",
        },
    },
}
