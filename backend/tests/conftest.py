import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base, get_db
from app.models import (
    Finisher, User, Supplier, Factory,
    Part, PartSource, Toy, BillOfMaterials,
)
from app.security import hash_password


@pytest.fixture
def client():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    TestSession = sessionmaker(bind=engine)
    Base.metadata.create_all(engine)

    with TestSession() as db:
        db.add_all([
            Finisher(finisher_id="F1", finisher_name="Finisher 1",
                     hq_country="Netherlands"),
            Finisher(finisher_id="F2", finisher_name="Finisher 2",
                     hq_country="Germany"),
            Supplier(supplier_id="S1", supplier_name="Supplier 1",
                     hq_country="China"),
            Part(part_id="P1", part_name="Wheel"),
        ])
        db.flush()

        db.add_all([
            User(username="user1", password_hash=hash_password("test123"),
                 finisher_id="F1"),
            User(username="user2", password_hash=hash_password("test123"),
                 finisher_id="F2"),
            Factory(factory_id="FA1", factory_name="Factory 1",
                    supplier_id="S1", country="China"),
            Toy(toy_id="T1", toy_name="Car", finisher_id="F1",
                retail_price_usd=10, units_per_year=100),
            Toy(toy_id="T2", toy_name="Truck", finisher_id="F2",
                retail_price_usd=20, units_per_year=200),
        ])
        db.flush()

        db.add_all([
            PartSource(part_id="P1", factory_id="FA1", unit_cost_usd=2),
            BillOfMaterials(toy_id="T1", finisher_id="F1",
                            part_id="P1", quantity=4),
            BillOfMaterials(toy_id="T2", finisher_id="F2",
                            part_id="P1", quantity=6),
        ])
        db.commit()

    def override_get_db():
        with TestSession() as db:
            yield db

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.pop(get_db, None)
        engine.dispose()