def test_demo():
    assert 1 == 1

def test_db(db_conn):
    result = db_conn.select_db("SELECT 1")
    assert result[0]["1"] == 1

def test_api(login_fixture):
    r = login_fixture.get("/ping")
    assert r.status_code == 200
