import requests
from requests import Response

def wrapper_kimi_body(t):
    body_bytes = t.encode('utf-8')

    # 创建一个长度为 5 的 bytearray
    bytes_array = bytearray(5)

    # 获取字符串长度
    length = len(body_bytes)

    # 将长度转换为字节并填充后四个字节
    bytes_array[1:] = length.to_bytes(4, byteorder='big')

    return bytes(bytes_array) + body_bytes

class KimiService():
    def __init__(self):
        pass
    def handle_response(self, response) -> Response:
        if response.status_code == 200:
            return response
        else:
            raise Exception(f"Request failed with status code {response.status_code}: {response.text}")

    def chat(self, message: str) -> Response:
        # Implement the chat logic specific to KimiService
        headers = {
            "accept": "*/*",
            "accept-language": "zh-CN,zh;q=0.9",
            "authorization": "Bearer eyJhbGciOiJIUzUxMiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJ1c2VyLWNlbnRlciIsImV4cCI6MTc2NDg0MjA4NSwiaWF0IjoxNzYyMjUwMDg1LCJqdGkiOiJkNDRzcXA5dG9vbWZvbnB1cjkzMCIsInR5cCI6ImFjY2VzcyIsImFwcF9pZCI6ImtpbWkiLCJzdWIiOiJjb2V2bzVoa3FxNHR0cm1kZjBuMCIsInNwYWNlX2lkIjoiY29ldm81aGtxcTR0dHJtZGYwbTAiLCJhYnN0cmFjdF91c2VyX2lkIjoiY29ldm81aGtxcTR0dHJtZGYwbGciLCJzc2lkIjoiMTczMTQzMzk0NTY0Njc5NTY0OSIsImRldmljZV9pZCI6Ijc1Njg4MDU2NDkyMjQ3NDk4MjgiLCJyZWdpb24iOiJjbiIsIm1lbWJlcnNoaXAiOnsibGV2ZWwiOjEwfX0.o0wWF_ea6JDfRcFLhsbkZaQfRGXqiN-KzPEH7iIDbiCpIw2xaPkokK2s7JDQgQItrpoARXM-w6KhNGy84M9arQ",
            "cache-control": "no-cache",
            "connect-protocol-version": "1",
            "content-type": "application/connect+json",
            "origin": "https://www.kimi.com",
            "pragma": "no-cache",
            "priority": "u=1, i",
            "r-timezone": "Asia/Shanghai",
            "referer": "https://www.kimi.com/",
            "sec-ch-ua": "\"Chromium\";v=\"142\", \"Google Chrome\";v=\"142\", \"Not_A Brand\";v=\"99\"",
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": "\"macOS\"",
            "sec-fetch-dest": "empty",
            "sec-fetch-mode": "cors",
            "sec-fetch-site": "same-origin",
            "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
            "x-language": "zh-CN",
            "x-msh-device-id": "7568805649224749828",
            "x-msh-platform": "web",
            "x-msh-session-id": "1730303647660558054",
            "x-traffic-id": "coevo5hkqq4ttrmdf0n0"
        }
        url = "https://www.kimi.com/apiv2/kimi.gateway.chat.v1.ChatService/Chat"
        # 构造自定义头部
        body = '{"scenario":"SCENARIO_K2","tools":[{"type":"TOOL_TYPE_SEARCH","search":{}}],"message":{"role":"user","blocks":[{"message_id":"","text":{"content":"' + message + '"}}],"scenario":"SCENARIO_K2"},"options":{"thinking":false}}'
        data = wrapper_kimi_body(body)
        response = requests.post(url, headers=headers, data=data, verify=False)
        response = self.handle_response(response)
        # with open("../Kimi/kimi.txt", "wb") as f:
        #     f.write(response.content)
        return response


if __name__ == '__main__':
    kimi_service = KimiService()
    response = kimi_service.chat("中文测试")
    print(response.text)