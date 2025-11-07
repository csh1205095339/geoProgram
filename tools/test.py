import requests
import json
from tools import get_baidu_sign, get_jt, get_d0, time, get_j

timestamp = int(time.time() * 1000)
sign_src_obj = {"d0": get_d0(timestamp),
                "ua": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
                "baiduid": "AD6E825C9D0817D283EE3577D0165FE4:FG=1", "platform": "MacIntel", "d23": 0, "d1": "", "d2": 0,
                "hf": "", "hfe": "", "h0": "", "d78": 64199, "d420": 0, "clientTs": timestamp, "version": "1.4.0.3",
                "extra": "", "odkp": 0}
sign_src_str = json.dumps(sign_src_obj, separators=(',', ':'))

sign = get_baidu_sign(sign_src_str, timestamp)
#     # jt_src_obj = '{"i":"2","tn":"1762437436055","tj":"1762437397760","tp":"1762437194615","to":"0","v":"1.16.1.1","j":"25RYy8zswjv43p0S8qAalv0xnLg+2TEEuvvMBAuX6+SLAjnIu8QmjHOnYRLSL8VNPl+ZG7wgG1E+YuBdwccLUpqCf4yINZk/0dJiiYsx6cBbWV8NMu6ju44fSEnmB6/qc8OS3gc7qOveHtsJl9DaiQ32VlR8F40uPFYfe3L5eOZX1M9HMFCmT9eNLweZbUfha+pcUdlmBm5ihrq/b1dmK8MwVFIMiF9g5ffmYgFjIliubQtrHiOXm7DluNxaqU+CI48s3NzYRqzCCUA9smGW7jD7ToFRtAy3enTBsXe5h+4kR6BVNKIEGxD9+lyd2hIWExQsmTn/zJUjD3Jz3MJ47+SagYJa42VqgOzBAhyyBeCeEbtr7kCJOpW0rhuLZH87|Sx3dgsbblZ8erMQE1im1eUz7uCLYENvpwyJeep64N54=|10|d530406d22d02de36f627cf7452dfae1"}'
jt_src_obj = {
    "i": "0",
    "tn": str(timestamp),
    "tj": str(timestamp),
    "tp": str(timestamp - 20000),
    "to": "0",
    "v": "1.16.1.1",
    "j": get_j(str(timestamp))
}
print(jt_src_obj)
# 使用 separators 参数去掉空格
jt_src_str = json.dumps(jt_src_obj, separators=(',', ':'))
jt = get_jt(jt_src_str)
print("sign: ", sign)
print("jt: ", jt)
headers = {
    "Accept": "text/event-stream,application/json, text/event-stream",
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Acs-Token": sign,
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
cookies = {
    "BAIDUID": "AD6E825C9D0817D283EE3577D0165FE4:FG=1",
    "BAIDUID_BFESS": "AD6E825C9D0817D283EE3577D0165FE4:FG=1",
}
url = "https://yiyan.baidu.com/eb/chat/conversation/v2"
data = {
    # "sign": sign,
    # "sign": "1762484406832_1762504383689_7q3PmKHoj1qfheFOiwyJEqHOHtYBQV4PZP5H3xUrkgAx5ahq3+D/32t4ODBBN5gckeDWwYgHo1rOVT/7fpKpnOFasmYLLtoqtCQgRhxNQGJSydwdKa9x7/8PP9T6m+yWvGva1pS4OUmqDaAvhOCBRq2QUXZvy7jIZzokng+yi/fXZmhfjyCun7rxW8F/EkrkjvMIGEj0ArJMglszMj3WZgYE8lbeSNAo25VpbW9vIXdtVa1ABS3Sy9GZeQzZRUvyJk2JLGqQdLifgyel8YAGsDB++kN789LqfxodveSd+Nho/xO3H4b9vmT4F1nNhUmgopmLBC8mfJ8cjvoZisaoxb6wCf+bovzFTkPevLrK5nCdUGlANzr7YuwnYkBmtCMDQRpeOxa8SACCUqEmW1aOIkC6E3TSq6JLOkCi6baxZk/Vgz5Ezt8bKQwy5JlriDYZLgSkSnV5Z58HyYbkrxIRXMdaZ4zg6KzeXtqyqRfbWC0=",
    "timestamp": timestamp + 75,
    "deviceType": "pc",
    # "jt": jt,
    # "jt": "31$CODED--v30eyJrIj4iNiI0Iix5IkciQEdHREhESUlPS1BOTSJJIkFqIjwiNTw8OT05Pj5EQEVDQiI+IjYzIlEiSlFRTlJOUzM1Ojw5NSIzIit5IkYiPiI8IjYiTiJHRUlPSExKTiJLImsiPSI2P2g9bDtsPm90cERGQ0VKSXp5SVEpfDI/QD1zOzEyK24taHY3bGx1cTE9cy4tQnxGTU1KTkpPT1VRVjQzfF8ieW90bXgtLWgiIn0=",
    "text": "test",
    "sessionId": "",
    "sessionName": "test",
    "pluginIds": "",
    "from": "dialogInput",
    "type": 10,
    "deepThought": False,
    "deepThoughtStatus": 0,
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
response = requests.post(url, headers=headers, cookies=cookies, data=data)

print(response.text)
print(response)
