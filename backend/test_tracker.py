from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from backend.main import app
from backend.database import Base, get_db
from backend import tracker

# Setup test DB
SQLALCHEMY_DATABASE_URL = "sqlite:///./test_applications.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[tracker.get_db] = override_get_db

client = TestClient(app)

def setup_module(module):
    Base.metadata.create_all(bind=engine)

def teardown_module(module):
    Base.metadata.drop_all(bind=engine)

def test_create_application():
    response = client.post(
        "/applications/",
        json={"role": "Software Engineer", "company": "Tech Corp", "status": "Applied"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["role"] == "Software Engineer"
    assert "id" in data

def test_read_applications():
    response = client.get("/applications/")
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_update_application():
    # First create
    res = client.post(
        "/applications/",
        json={"role": "Dev", "company": "Soft", "status": "Applied"}
    )
    app_id = res.json()["id"]
    
    # Update
    response = client.put(
        f"/applications/{app_id}",
        json={"role": "Senior Dev", "company": "Soft", "status": "Interviewing"}
    )
    assert response.status_code == 200
    assert response.json()["status"] == "Interviewing"

def test_delete_application():
    # Create
    res = client.post(
        "/applications/",
        json={"role": "To Delete", "company": "Delete Co"}
    )
    app_id = res.json()["id"]
    
    # Delete
    response = client.delete(f"/applications/{app_id}")
    assert response.status_code == 200
    
    # Verify gone
    get_res = client.get(f"/applications/{app_id}")
    assert get_res.status_code == 404
