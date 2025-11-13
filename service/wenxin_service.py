import requests
from tools import generate_random_string
from .service import Service
import json
import time

class WenxinService(Service):
    def __init__(self):
        super().__init__()

    def chat(self, message: str, thinking_enabled: int, search_enabled: int):
        timestamp = int(time.time()*1000)
        headers = {
            "Accept": "text/event-stream,application/json, text/event-stream",
            "Accept-Language": "zh-CN,zh;q=0.9",
            "Acs-Token": "400",
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "Content-Type": "application/json",
            "Device-Type": "pc",
            "Origin": "https://yiyan.baidu.com",
            "Pragma": "no-cache",
            "Referer": "https://yiyan.baidu.com/",
            "Sec-Fetch-Dest": "empty",
            "Sec-Fetch-Mode": "cors",
            "Sec-Fetch-Site": "same-origin",
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
            "sec-ch-ua": "\"Chromium\";v=\"142\", \"Google Chrome\";v=\"142\", \"Not_A Brand\";v=\"99\"",
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": "\"macOS\""
        }
        BAIDUID = generate_random_string(32)
        cookies = {
            # "BAIDUID": "27314908231773EEB8B115A2C1FA0796:FG=1",
            # "BAIDUID_BFESS": "27314908231773EEB8B115A2C1FA0798:FG=1",
            # "BAIDUID_BFESS": "27314908231773EEB8B115A2C1FA0798:FG=1",
            #   "BAIDUID_BFESS": "27314908231773EEB8B115A2C1FA0798:FG=1",
                "BAIDUID_BFESS": BAIDUID + ":FG=1",
            # "ppfuid": "FOCoIC3q5fKa8fgJnwzbE0LGziLN3VHbX8wfShDP6RCsfXQp/69CStRUAcn/QmhIlFDxPrAc/s5tJmCocrihdwitHd04Lvs3Nfz26Zt2holplnIKVacidp8Sue4dMTyfg65BJnOFhn1HthtSiwtygiD7piS4vjG/W9dLb1VAdqNi1Ip/WIBaxFs0gxk7zc+0O0V6uxgO+hV7+7wZFfXG0MSpuMmh7GsZ4C7fF/kTgmtcuZ/juF5Wn+aixEMrAfIO7ZtR5vI9p8K5Jd6viUvlFS11/qL/sj+ODYBt+0c1j9A1v2iwj13daM+9aWJ5GJCQu/SUbF5jV5AUyz/jBiIgKVObaDCHgWJZH3ZrTGYHmi7XJB9z3y2o8Kqxep5XBCsu9T7kB7PjMcMtI00HuRpKlnrzoVy1GoWNOpkE9RTIMk8CfdmhxR0fyy9voHR0WBJdnvNXIEW2pwj4BXINSNFrPAXojHMuvpqt4rPNuup6ssCIGhYqrYfhHGZqJNx2uWmglAIQEZY21OyYDgpfKN3zxRn6ONqHK83MkBENWBMWSAwea/+1VSNUTGfIG+NKu2s+g28sOzjnLUnUE9KukMAMTPZYfT79sbFYuntY0Ry6GX3OsRAJVdXPXKlPRQiighN2h3utZNfUsAGL2WWa3tubT9td9rGfOenGkLOGCRladXTg1IKPDQ9z3/DiqHtAIbmyu3emEg6nEYu6lQuvYr6/UJpAq7e+CnVRC2DzwICP6cu9A5mNm34ZPuoRV+zY3FkhG3JjlFR+ocCYlaev7WebhxbJBAnJyZB+xgJ5SkFXnBR3AO74bFNN5rblc9DGuRaQdRGSluqM4FuAgHCvdnqfGnnbe3vsHq3LuF7pombT65cZ4bKBCRu2dsFAAPHSSDWQbjBLGdDlcq8h7KkeUErRZFyutwgoMp5Aa/ZkjblrEvOpMWjPK1dxjRgytTXoPkUyJD0TN4N6riaz/raCx9XY8uGSrC2mzZjEiFrSbrYu8h4dokJOLXm2Ozz8mc5VVn2aFT0Tpn4Esny1RdMs51KBUSUHSqbPo2PPJzEor12m6lThR7YgmlfLt7kntJD5XeM7GEQw3OLo5dsSUeQDd6vDnkb72/TMYcbPW48WuSnSgMDL820G6v5sII3fbIl1IswRGEQw3OLo5dsSUeQDd6vDntVllC1+aCCc8K28RWpYmU0S24R9DDZVx3j3+tLLpw3BRuF/lI7yGQ5dEntCEMtnVZ7KDco/Z231ko5FwebBvP0U5ZZ2QvNYYVj4McvsdmZl2ssb09Yk1KUaxhNd9iuw6w==",
            # "BDUSS": "Y0OGRxSTNHTEJlWHBGV3NUeElJZE03enRDM25PZkhoSDhPSlhybnBqTlNPakZwRVFBQUFBJCQAAAAAAAAAAAEAAABV4NtKQmlsaWJhbGHPxMzsAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAFKtCWlSrQlpdV",
            # "BDUSS_BFESS": "Y0OGRxSTNHTEJlWHBGV3NUeElJZE03enRDM25PZkhoSDhPSlhybnBqTlNPakZwRVFBQUFBJCQAAAAAAAAAAAEAAABV4NtKQmlsaWJhbGHPxMzsAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAFKtCWlSrQlpdV",
            # "RT": "\"z=1&dm=baidu.com&si=519ed34f-4419-4613-9bbc-653542e69f0d&ss=mhk8i68i&sl=b&tt=3tjl&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ld=u3ke\""
        }
        # url = "https://ernie.baidu.com/eb/chat/conversation/v2"
        url = "https://yiyan.baidu.com/eb/chat/conversation/v2"
        deepThought = True
        deepThoughtStatus = 1
        if thinking_enabled:
            deepThought = True
            deepThoughtStatus = 1
        else:
            deepThought = False
            deepThoughtStatus = 0

        data = {
            "sign": 400,
            "timestamp": timestamp,
            "deviceType": "pc",
            "text": f'{message}\n',
            "sessionId": "",
            "sessionName": f'{message}\n',
            "pluginIds": "",
            "from": "dialogInput",
            "type": 10,
            "deepThought": deepThought,
            "deepThoughtStatus": deepThoughtStatus,
            "model": "EB45T",
            "newAppSessionId": "",
            "file_ids": [],
            "assistantId": "",
            "enableNewTextCreationGoal": False,
            "isSlowThought": False,
            "parentChatId": "0",
            "isNewYiyan": True
        }
        data = json.dumps(data, separators=(',', ':'))
        # 发送 POST 请求
        response = requests.post(url, data=data, headers=headers, cookies=cookies, stream=True)
        response.raise_for_status()
        # yield '{"code":200,"message":'
        # for chunk in response.iter_content(chunk_size=1024):
        #     if chunk:
        #         yield chunk
        # yield '}'
        extra_file_name = ""
        if thinking_enabled:
            extra_file_name += "_thinking"
        # 构造自定义头部
        if search_enabled:
            extra_file_name += "_search"
        # write_data = b""
        yield b'{"code":200,"message":'
        for chunk in response.iter_content(chunk_size=1024):
            if chunk:
                # write_data += chunk
                yield chunk
        yield b'}'
        # with open("../wenxinyiyan/wenxinyiyan" + extra_file_name + ".txt", "wb") as f:
        #     f.write(write_data)
        # # 检查响应状态码
        # while count < times:
        #     # 发送 POST 请求
        #     response = requests.post(url, data=data, headers=headers, cookies=cookies, stream=True)
            # if response.status_code == 200:
            #     print("===========================================================================================================")
            #     # 逐行读取数据
            #     for line in response.iter_lines():
            #         if line:
            #             # 将字节解码为字符串
            #             decoded_line = line.decode('utf-8')
            #             print(decoded_line)
            #     print("===========================================================================================================")
            # else:
            #     print(f"请求失败，状态码: {response.status_code}")
            # count += 1
            # print(count)
            # time.sleep(80)