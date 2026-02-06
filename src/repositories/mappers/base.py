from typing import TypeVar

from pydantic import BaseModel

from src.database import Base

DBModelType = TypeVar("DBModelType", bound=Base)
ShemaType = TypeVar("ShemaType", bound=BaseModel)


class DataMapper:
    db_model: DBModelType = None
    shema: ShemaType = None

    @classmethod
    def map_to_domain_entity(cls, data: DBModelType) -> ShemaType:
        return cls.shema.model_validate(data, from_attributes=True)

    @classmethod
    def map_to_persistence_entity(cls, data: ShemaType) -> DBModelType:
        return cls.db_model(**data.model_dump())
