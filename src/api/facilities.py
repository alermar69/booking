from fastapi import APIRouter, Body
from fastapi_cache.decorator import cache

from src.api.dependencies import DBDep
from src.schemas.facilities import FacilityAdd
from src.tasks.tasks import test_task

router = APIRouter(prefix="/facilities", tags=["Удобства"])


@router.get("")
@cache(expire=10)
async def get_facilities(db: DBDep):
    return await db.facilities.get_all()

    # facilities_from_cache = await redis_manager.get("facilities")
    # print(f"{facilities_from_cache=}")
    # if facilities_from_cache:
    #     return facilities_from_cache
    # facilities = await db.facilities.get_all()
    # facilities_schemas: list[dict] = [f.model_dump() for f in facilities]
    # facilities_json = json.dumps(facilities_schemas)
    # await redis_manager.set("facilities", facilities_json)
    # return facilities


@router.post("")
async def create_facilities(
    db: DBDep,
    facility_data: FacilityAdd = Body(),
) -> dict:
    facility = await db.facilities.add(facility_data)
    await db.session.commit()

    test_task.delay()

    return {
        "data": facility,
    }
