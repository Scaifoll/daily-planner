import unittest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base
from app.main import app
from app.routes import get_db


class TasksTest(unittest.TestCase):
    def setUp(self):
        engine = create_engine("sqlite://", connect_args={"check_same_thread": False},
                               poolclass=StaticPool)
        self.addCleanup(engine.dispose)
        Base.metadata.create_all(engine)
        session = sessionmaker(bind=engine)

        def memory_db():
            with session() as db:
                yield db

        app.dependency_overrides[get_db] = memory_db
        self.addCleanup(app.dependency_overrides.pop, get_db)
        self.client = self.enterContext(TestClient(app))

    def test_round_trip(self):
        created = self.client.post("/tasks/", json={"title": "Deploy"}).json()
        self.assertFalse(created["is_done"])
        url = f"/tasks/{created['id']}"
        self.assertEqual(self.client.get("/tasks/").json(), [created])
        result = self.client.put(url, json={"title": "Deploy", "is_done": True})
        self.assertTrue(result.json()["is_done"])
        self.assertEqual(self.client.get(url).json(), result.json())
        self.assertEqual(self.client.delete(url).status_code, 200)
        self.assertEqual(self.client.get(url).status_code, 404)

    def test_unknown_task(self):
        self.assertEqual(self.client.put("/tasks/7", json={"title": "X", "is_done": False}).status_code, 404)
        self.assertEqual(self.client.delete("/tasks/7").status_code, 404)
        self.assertEqual(self.client.post("/tasks/", json={}).status_code, 422)
