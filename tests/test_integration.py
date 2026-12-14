import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base, get_db
from app.models import Calculation


@pytest.fixture
def client():

    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )

    TestingSession = sessionmaker(bind=engine)

    Base.metadata.create_all(bind=engine)

    def override_get_db():

        db = TestingSession()

        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    try:
        yield TestClient(app), TestingSession

    finally:
        app.dependency_overrides.clear()
        Base.metadata.drop_all(bind=engine)
        engine.dispose()


@pytest.mark.parametrize(
    "a,b,operation,expected",
    [
        (2, 3, "power", 8),
        (10, 3, "modulus", 1)
    ]
)
def test_calculation_route(
    client, a, b, operation, expected
):

    api, session = client

    response = api.post(
        "/calculate",
        json={
            "operand1": a,
            "operand2": b,
            "operation": operation
        }
    )

    assert response.status_code == 201
    assert response.json()["result"] == expected

    with session() as db:

        record = db.query(Calculation).first()

        assert record is not None
        assert record.result == expected
        assert record.operation == operation


def test_modulus_by_zero(client):

    api, session = client

    response = api.post(
        "/calculate",
        json={
            "operand1": 10,
            "operand2": 0,
            "operation": "modulus"
        }
    )

    assert response.status_code == 400

    with session() as db:
        assert db.query(Calculation).count() == 0


def test_invalid_operation(client):

    api, _ = client

    response = api.post(
        "/calculate",
        json={
            "operand1": 10,
            "operand2": 2,
            "operation": "invalid"
        }
    )

    assert response.status_code == 422


def test_history(client):

    api, _ = client

    api.post(
        "/calculate",
        json={
            "operand1": 2,
            "operand2": 3,
            "operation": "power"
        }
    )

    response = api.get("/history")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["result"] == 8