from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


# 1. Happy path - shorten URL
def test_shorten_success():
    response = client.post("/shorten", json={
        "long_url": "https://example.com"
    })
    assert response.status_code == 200
    assert "short_url" in response.json()


# 2. Invalid URL input (validation)
def test_shorten_invalid_url():
    response = client.post("/shorten", json={
        "long_url": "invalid-url"
    })
    assert response.status_code == 422


# 3. Stats for non-existing short code
def test_stats_not_found():
    response = client.get("/stats/invalid123")
    assert response.status_code == 404


# 4. Redirect works
def test_redirect_success():
    res = client.post("/shorten", json={
        "long_url": "https://example.com"
    })
    short_url = res.json()["short_url"]
    code = short_url.split("/")[-1]

    response = client.get(f"/{code}", follow_redirects=False)
    assert response.status_code in (301, 302, 307)

# 5. Click count increments
def test_click_count_increment():
    res = client.post("/shorten", json={
        "long_url": "https://example.com"
    })
    code = res.json()["short_url"].split("/")[-1]

    # hit twice
    client.get(f"/{code}", follow_redirects=False)
    client.get(f"/{code}", follow_redirects=False)

    stats = client.get(f"/stats/{code}")
    assert stats.status_code == 200
    assert stats.json()["clicks"] == 2


# 6. Same URL creates different short codes (current behavior)
def test_duplicate_url_creates_new_code():
    res1 = client.post("/shorten", json={
        "long_url": "https://example.com"
    })
    res2 = client.post("/shorten", json={
        "long_url": "https://example.com"
    })

    code1 = res1.json()["short_url"]
    code2 = res2.json()["short_url"]

    assert code1 != code2


# 7. Very long URL
def test_very_long_url():
    long_url = "https://example.com/" + "a" * 500
    response = client.post("/shorten", json={
        "long_url": long_url
    })
    assert response.status_code == 200


# 8. Missing field in request
def test_missing_long_url():
    response = client.post("/shorten", json={})
    assert response.status_code == 422


# 9. Special characters in URL
def test_url_with_query_params():
    response = client.post("/shorten", json={
        "long_url": "https://example.com/search?q=fastapi&sort=asc"
    })
    assert response.status_code == 200


# 10. Redirect invalid code
def test_redirect_invalid_code():
    response = client.get("/invalidcode", follow_redirects=False)
    assert response.status_code == 404