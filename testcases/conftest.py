import time
import pytest
import os
import allure
import sys

# 获取当前文件所在目录的上一级目录，即项目的根目录
BASE_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_PATH)

from api.user import user
# from common.mysql_operate import db as mysql_db  # 已注释：不再依赖数据库
from common.read_data import data
from common.logger import logger


def get_data(yaml_file_name):
    """
    读取 YAML 文件数据
    :param yaml_file_name: YAML 文件名称
    :return: 解析后的 YAML 数据
    """
    try:
        data_file_path = os.path.join(BASE_PATH, "data", yaml_file_name)
        yaml_data = data.load_yaml(data_file_path)
    except Exception as ex:
        pytest.skip(str(ex))  # 如果读取 YAML 失败，则跳过测试
    else:
        return yaml_data


# 读取基础数据、API 测试数据和场景测试数据
base_data = get_data("base_data.yml")
api_data = get_data("api_test_data.yml")
scenario_data = get_data("scenario_test_data.yml")


@allure.step("前置步骤 ==>> 清理数据")
def step_first():
    """测试前的前置步骤：清理数据"""
    logger.info("******************************")
    logger.info("前置步骤开始 ==>> 清理数据")


@allure.step("后置步骤 ==>> 清理数据")
def step_last():
    """测试后的后置步骤：清理数据"""
    logger.info("后置步骤开始 ==>> 清理数据")


@allure.step("前置步骤 ==>> 管理员用户登录")
def step_login(username, password):
    """
    记录管理员用户登录步骤
    :param username: 管理员用户名
    :param password: 管理员密码
    """
    logger.info("前置步骤 ==>> 管理员 {} 登录，返回信息 为：{}".format(username, password))


@pytest.fixture(scope="session")
def login_fixture():
    """
    测试会话级别的前置步骤：
    - 读取管理员账户信息
    - 执行管理员用户登录
    - 生成登录会话数据
    """
    username = base_data["init_admin_user"]["username"]
    password = base_data["init_admin_user"]["password"]
    header = {
        "Content-Type": "application/x-www-form-urlencoded"
    }
    payload = {
        "username": username,
        "password": password
    }
    loginInfo = user.login(data=payload, headers=header)  # 调用用户登录接口
    step_login(username, password)  # 记录登录步骤
    yield loginInfo.json()  # 生成登录会话数据


# 以下数据库相关 fixture 已整体移除：
# - db_conn
# - insert_delete_user
# - delete_register_user
# - update_user_telephone
# 如后续测试文件仍引用这些 fixture，需要同步删掉函数参数，或单独加 pytest.skip。