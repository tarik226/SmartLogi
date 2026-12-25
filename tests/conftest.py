
import pytest

from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import Session

from fastapi.testclient import TestClient

from app.core.config import settings
from app.core.database import Base, get_db

from app.main import app


# Import all models to register them in Base.metadata
import app.modules.expediteurs.models
import app.modules.destinataires.models
import app.modules.livreurs.models
import app.modules.zones.models
import app.modules.colis.models


# --------------------------------------------------
# 1. TEST DATABASE ENGINE
# --------------------------------------------------

@pytest.fixture(scope="session")
def test_engine():

    database_url = settings.TEST_DATABASE_URL

    # Safety check: prevent using the development DB
    database_name = make_url(database_url).database

    if not database_name or "test" not in database_name.lower():
        raise RuntimeError(
            "TEST_DATABASE_URL must point to a test database!"
        )

    engine = create_engine(
        database_url,
        pool_pre_ping=True
    )

    Base.metadata.create_all(bind=engine)

    yield engine

    Base.metadata.drop_all(bind=engine)
    engine.dispose()


# --------------------------------------------------
# 2. DATABASE SESSION
# --------------------------------------------------

@pytest.fixture(scope="function")
def db_session(test_engine):

    connection = test_engine.connect()

    transaction = connection.begin()

    session = Session(
        bind=connection,
        autoflush=False,
        expire_on_commit=False,
        join_transaction_mode="create_savepoint"
    )

    yield session

    session.close()
    transaction.rollback()
    connection.close()


# --------------------------------------------------
# 3. FASTAPI TEST CLIENT
# --------------------------------------------------

@pytest.fixture(scope="function")
def client(db_session):

    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


# --------------------------------------------------
# 4. AUTHENTICATION HEADERS
# --------------------------------------------------

@pytest.fixture
def auth_headers():
    return {
        "Authorization": "Bearer YOUR_TEST_TOKEN"
    }
