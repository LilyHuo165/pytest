import requests
import allure
import json as complexjson

class RestClient():

    def __init__(self, api_root_url):
        self.api_root_url = api_root_url
        self.session = requests.session()

    def get(self, url, **kwargs):
        return self.request(url, "GET", **kwargs)

    def post(self, url, data=None, json=None, **kwargs):
        return self.request(url, "POST", data, json, **kwargs)

    def put(self, url, data=None, **kwargs):
        return self.request(url, "PUT", data, **kwargs)

    def delete(self, url, **kwargs):
        return self.request(url, "DELETE", **kwargs)

    def patch(self, url, data=None, **kwargs):
        return self.request(url, "PATCH", data, **kwargs)

    def request(self, url, method, data=None, json=None, **kwargs):
        url = self.api_root_url + url
        headers = dict(**kwargs).get("headers")
        params = dict(**kwargs).get("params")
        files = dict(**kwargs).get("files")
        cookies = dict(**kwargs).get("cookies")
        self.request_log(url, method, data, json, params, headers, files, cookies)
        if method == "GET":
            return self.session.get(url, **kwargs)
        if method == "POST":
            return requests.post(url, data, json, **kwargs)
        if method == "PUT":
            if json:
                # PUT 和 PATCH 中没有提供直接使用json参数的方法，因此需要用data来传入
                data = complexjson.dumps(json)
            return self.session.put(url, data, **kwargs)
        if method == "DELETE":
            return self.session.delete(url, **kwargs)
        if method == "PATCH":
            if json:
                data = complexjson.dumps(json)
            return self.session.patch(url, data, **kwargs)

    def request_log(self, url, method, data=None, json=None, params=None, headers=None, files=None, cookies=None,**kwargsjiushi):
        with allure.step("接口请求信息"):
            allure.attach(url, "请求地址", allure.attachment_type.TEXT)
            allure.attach(method, "请求方式", allure.attachment_type.TEXT)
            allure.attach(complexjson.dumps(headers, indent=4, ensure_ascii=False), "请求头",allure.attachment_type.JSON)
            allure.attach(complexjson.dumps(params, indent=4, ensure_ascii=False), "params 参数",allure.attachment_type.JSON)
            allure.attach(complexjson.dumps(data, indent=4, ensure_ascii=False), "data 参数",allure.attachment_type.JSON)
            allure.attach(complexjson.dumps(json, indent=4, ensure_ascii=False), "json 参数",allure.attachment_type.JSON)
            allure.attach(str(files), "files 参数", allure.attachment_type.TEXT)
            allure.attach(complexjson.dumps(cookies, indent=4, ensure_ascii=False), "cookies 参数",allure.attachment_type.JSON)
