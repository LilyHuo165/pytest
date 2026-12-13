from unittest import result

import allure
import pytest
from common.read_data import data
from operation.user import get_all_product,get_one_product,get_comments, get_one_user, create_article

test_data = data.load_yaml("data/api_test_data.yml")["post_test_data"]


@allure.epic("商品管理")
@allure.feature("商品查询")
@allure.story("用户查询商品")
@allure.title("用户查询全部商品")
@pytest.mark.skip()
@pytest.mark.parametrize("case", test_data)
def test_all_product_info(case):
    result = get_all_product()
    assert result.success == True
    assert result.response.json()[0]["title"] == case["expected_title"]

@allure.epic("商品管理")
@allure.feature("商品查询")
@allure.story("用户查询商品")
@allure.title("用户查询一个特定商品")
@pytest.mark.skip()
@pytest.mark.parametrize("case", test_data)
def test_one_product_info(case):
    result = get_one_product(case["id"])
    assert result.success == True
    assert result.response.json()["title"] == case["expected_title"]

@pytest.mark.skip()
@pytest.mark.parametrize("case", test_data)
def test_query_comment(case):
    result = get_comments(case["postId"])
    assert result.success == True
    assert result.response.json()[0]["name"] == case["expected_name"]

@pytest.mark.skip()
@pytest.mark.parametrize("case", test_data)
def test_get_one_user(case):
    result = get_one_user(case["user_id"])
    assert result.success == True
    assert result.response.json()["id"] == case["user_id"]

@pytest.mark.parametrize("case", test_data)
def test_get_one_user(case):
    result = create_article(case["title"], case["body"], case["userId"])
    assert result.success == True
    assert result.response.json()["userId"] == case["userId"]