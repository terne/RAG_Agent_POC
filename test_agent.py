from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

response = client.post("/chat", json={"question": "What is the company mission?"})
print(response.json())