import pytest
from testcases.conftest import api_data
from core.rest_client import RestClient

# 会话级scope="session"，所以 pytest 只在整个测试会话开始时执行一次这个 fixture，并把返回的对象缓存起来，所有测试共享同一个实例。用于客户端、数据库连接、配置加载
# 测试函数中创建的实例都是对这个实例的引用，删除不影响这个原实例，但是可以被引用实例改变
@pytest.fixture(scope="session")
def rest_client():
    base_url = "https://jsonplaceholder.typicode.com"
    return RestClient(base_url)

# 函数级scope="function"，pytest 在每个测试会话开始时都执行一次这个 fixture，用于测试数据、临时对象、隔离环境。
# 根据当前正在执行的测试函数名，从 `api_data` （data文件夹中提前写好的和函数名字一致的测试数据）里取出对应的测试数据并返回
# 这里的request 是 pytest 内置的 request 对象，pytest 在运行测试时自动注入，用来让 fixture 获取“当前测试函数的各种元信息”。
@pytest.fixture(scope="function")
def testcase_data(request):
    testcase_name = request.function.__name__
    return api_data.get(testcase_name)

