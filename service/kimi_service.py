import requests
from tools import wrapper_kimi_body
from .service import Service


class KimiService(Service):
    def __init__(self):
        super().__init__()

    def chat(self, message: str, thinking_enabled: int=1, search_enabled: int=0):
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
        thinking = "true" if thinking_enabled else "false"

        extra_file_name = ""
        if thinking_enabled:
            extra_file_name += "_thinking"
        # 构造自定义头部
        if search_enabled :
            extra_file_name += "_search"
            body = '{"scenario":"SCENARIO_K2","tools":[{"type":"TOOL_TYPE_SEARCH","search":{}}],"message":{"role":"user","blocks":[{"message_id":"","text":{"content":"' + message + '"}}],"scenario":"SCENARIO_K2"},"options":{"thinking":' + thinking + '}}'
        else:
            body = '{"scenario":"SCENARIO_K2","message":{"role":"user","blocks":[{"message_id":"","text":{"content":"' + message + '"}}],"scenario":"SCENARIO_K2"},"options":{"thinking":' + thinking + '}}'
        data = wrapper_kimi_body(body)
        response = requests.post(url, headers=headers, data=data, stream=True)
        response.raise_for_status()
        yield '{"code":200,"message":'
        for chunk in response.iter_content(chunk_size=1024):
            if chunk:
                yield chunk
        yield '}'
        # ============================================================
        # write_data = b""
        # yield '{"code":200,"message":'
        # for chunk in response.iter_content(chunk_size=1024):
        #     if chunk:
        #         write_data += chunk
        #         yield chunk
        # yield '}'
        #
        # with open("../Kimi/kimi" + extra_file_name + ".txt", "wb") as f:
        #     f.write(write_data)

