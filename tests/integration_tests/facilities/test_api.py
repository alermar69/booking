async def test_get_facilities(ac):
    response = await ac.get("/facilities")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


async def test_post_facilities(ac):
    facility_title = "Массаж"

    response = await ac.post(
        "/facilities",
        json={
            "title": facility_title,
        },
    )

    res = response.json()

    assert response.status_code == 200
    assert isinstance(res, dict)
    assert res["data"]["title"] == facility_title


async def test_get_bookings(authenticated_ac):
    response = await authenticated_ac.get("/bookings/me")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
