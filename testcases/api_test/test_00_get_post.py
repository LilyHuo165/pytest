def test_get_post(rest_client):
    r = rest_client.get("/posts/1")
    assert r.status_code == 200