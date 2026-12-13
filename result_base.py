class ResultBase:
    def __init__(self):
        self.success = False      # 是否成功
        self.msg = ""             # 返回消息
        self.error = ""           # 错误信息
        self.response = None      # 完整响应对象