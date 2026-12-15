import pytest
def test_demo():
    assert 1 == 1

@pytest.mark.skip(reason="演示用例依赖旧环境/数据库，CI 中跳过")
def test_db(db_conn):
    result = db_conn.select_db("SELECT 1")
    assert result[0]["1"] == 1

@pytest.mark.skip(reason="演示用例依赖旧环境/数据库，CI 中跳过")
def test_api(login_fixture):
    r = login_fixture.get("/ping")
    assert r.status_code == 200
