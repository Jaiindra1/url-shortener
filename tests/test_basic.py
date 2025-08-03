# tests/test_basic.py

import pytest
from app.main import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health_check(client):
    response = client.get('/')
    assert response.status_code == 200

def test_shorten_url(client):
    res = client.post("/api/shorten", json={"url": "https://example.com"})
    assert res.status_code == 201
    data = res.get_json()
    assert "short_code" in data
    assert "short_url" in data

def test_invalid_url(client):
    res = client.post("/api/shorten", json={"url": "invalid"})
    assert res.status_code == 400

def test_redirect(client):
    res = client.post("/api/shorten", json={"url": "https://example.com"})
    code = res.get_json()["short_code"]
    redirect_res = client.get(f"/{code}", follow_redirects=False)
    assert redirect_res.status_code == 302

def test_analytics(client):
    res = client.post("/api/shorten", json={"url": "https://example.com"})
    code = res.get_json()["short_code"]
    client.get(f"/{code}")
    stats_res = client.get(f"/api/stats/{code}")
    stats = stats_res.get_json()
    assert stats["clicks"] == 1
    assert stats["url"] == "https://example.com"
