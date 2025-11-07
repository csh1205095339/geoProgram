import unittest
from service.kimi_service import KimiService
# from service.wenxin_service import WenxinService  # 假设你有这个类
# from service.service import SomeService  # 假设你有这个类

class TestKimiService(unittest.TestCase):
    def setUp(self):
        self.kimi_service = KimiService()
        # 可以在这里设置其他服务的实例
        # self.wenxin_service = WenxinService()
        # self.some_service = SomeService()

    def test_chat(self):
        message = "Hello"
        response = list(self.kimi_service.chat(message))
        # 检查响应格式
        self.assertTrue(response[0].startswith('{"code":200,"message":'))
        print(response)
        self.assertTrue(response[-1].endswith('}'))

    # 可以添加更多测试方法来测试其他服务
    # def test_wenxin_service(self):
    #     ...

if __name__ == "__main__":
    unittest.main()