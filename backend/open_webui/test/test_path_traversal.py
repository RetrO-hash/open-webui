from fastapi.testclient import TestClient
from open_webui.main import app

client = TestClient(app)

def test_cache_endpoint_path_traversal():
    response = client.get("/cache/../cache_bypass/secrets.txt")
    assert response.status_code == 404
