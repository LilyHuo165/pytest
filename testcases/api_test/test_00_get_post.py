import pytest

pytestmark = pytest.mark.skip(reason="当前接口环境不匹配，暂时跳过该模块")
pytestmark = pytest.mark.skip(reason="暂时跳过该模块所有用例")
def test_get_post(rest_client):
    r = rest_client.get("/posts/1")
    assert r.status_code == 200