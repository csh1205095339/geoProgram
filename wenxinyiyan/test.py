import requests
import json
from tools import get_baidu_sign, get_jt, get_d0, time, get_j

timestamp = int(time.time() * 1000)
# sign_src_str = '{"d0":"2d8c2iaohok1j9et5dkt","ua":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36","baiduid":"AD6E825C9D0817D283EE3577D0165FE4:FG=1","platform":"MacIntel","d23":0,"d1":"","d2":1,"hf":"","hfe":"","h0":"","d78":60855,"d420":0,"clientTs":1762510681757,"version":"1.4.0.3","extra":"","odkp":0}'
# sign = get_baidu_sign(sign_src_str, timestamp)
# print(sign)
baiduid = "27314908231773EEB8B115A2C1FA0796:FG=1"
baiduid = "11111111111111111111111111111111:FG=1"
sign_src_obj = {"d0": get_d0(timestamp),
                "ua": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
                "baiduid": baiduid, "platform": "MacIntel", "d23": 0, "d1": "", "d2": 1,
                "hf": "", "hfe": "", "h0": "", "d78": 64199, "d420": 0, "clientTs": timestamp, "version": "1.4.0.3",
                "extra": "", "odkp": 0}
sign_src_str = json.dumps(sign_src_obj, separators=(',', ':'))
print(sign_src_str)
# sign_src_str = '{"d0":"0agqpjgpfqc1j9rb17nt","ua":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36","baiduid":"27314908231773EEB8B115A2C1FA0796:FG=1","platform":"MacIntel","d23":0,"d1":"","d2":1,"hf":"","hfe":"","h0":"","d78":49954,"d420":0,"clientTs":1762927877885,"version":"1.4.0.3","extra":"","odkp":0}'
# timestamp = 1762927877885
#
sign = get_baidu_sign(sign_src_str, timestamp)
print(sign)
# exit()
# jt_src_obj = '{"i":"2","tn":"1762437436055","tj":"1762437397760","tp":"1762437194615","to":"0","v":"1.16.1.1","j":"25RYy8zswjv43p0S8qAalv0xnLg+2TEEuvvMBAuX6+SLAjnIu8QmjHOnYRLSL8VNPl+ZG7wgG1E+YuBdwccLUpqCf4yINZk/0dJiiYsx6cBbWV8NMu6ju44fSEnmB6/qc8OS3gc7qOveHtsJl9DaiQ32VlR8F40uPFYfe3L5eOZX1M9HMFCmT9eNLweZbUfha+pcUdlmBm5ihrq/b1dmK8MwVFIMiF9g5ffmYgFjIliubQtrHiOXm7DluNxaqU+CI48s3NzYRqzCCUA9smGW7jD7ToFRtAy3enTBsXe5h+4kR6BVNKIEGxD9+lyd2hIWExQsmTn/zJUjD3Jz3MJ47+SagYJa42VqgOzBAhyyBeCeEbtr7kCJOpW0rhuLZH87|Sx3dgsbblZ8erMQE1im1eUz7uCLYENvpwyJeep64N54=|10|d530406d22d02de36f627cf7452dfae1"}'
jt_src_obj = {
    "i": "0",
    "tn": str(timestamp),
    "tj": str(timestamp),
    "tp": str(timestamp - 20000),
    "to": "0",
    "v": "1.16.1.1",
    "j": get_j(str(timestamp))
}
# print(jt_src_obj)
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
    # "BAIDUID": "27314908231773EEB8B115A2C1FA0796:FG=1",
    # "PSTM": "1762244720",
    # "BIDUPSID": "11DB9842FC6136A13B099546A2AAC48F",
    # "BDORZ": "B490B5EBF6F3CD402E515D22BCDA1598",
    # "H_WISE_SIDS_BFESS": "63148_64007_65361_65592_65622_65759_65780_65793_65962_65965_65989_65994_66109_65866_66142_66215_66198_66311_66359_66327_66352_66290_66260",
    "BDUSS": "XFvdUtQQ0VJV2ExTXRDc1FXWWFmOUdWZjc1WldVZXFxOFNUdWR5ZHJvZG9DejFwRUFBQUFBJCQAAAAAAQAAAAEAAAD1mD-fY29jb2NvbGFCYQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAGh-FWlofhVpc",
    # "BDUSS": "GxPTFJ0VEdCcDZzSng4RTdpQ25XcUJyU0ktU2lVU3VKODRCVzExaDFYc0F6RHBwRUFBQUFBJCQAAAAAAAAAAAEAAABV4NtKQmlsaWJhbGHPxMzsAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA~E2kAPxNpS",
    # "BDUSS_BFESS": "GxPTFJ0VEdCcDZzSng4RTdpQ25XcUJyU0ktU2lVU3VKODRCVzExaDFYc0F6RHBwRUFBQUFBJCQAAAAAAAAAAAEAAABV4NtKQmlsaWJhbGHPxMzsAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA~E2kAPxNpS",
    # "Hm_lvt_01e907653ac089993ee83ed00ef9c2f3": "1762436929,1762481574,1762867622,1762910905",
    # "HMACCOUNT": "7A1B4C4A05784FF6",
    # "H_PS_PSSID": "63148_64007_65361_65592_65622_65759_65780_65793_65965_65989_66083_66109_65866_66142_66215_66198_66311_66359_66327_66352_66290_66260_66393",
    # "H_WISE_SIDS": "63148_64007_65361_65592_65622_65759_65780_65793_65965_65989_66083_66109_65866_66142_66215_66198_66311_66359_66327_66352_66290_66260_66393",
    # "BA_HECTOR": "050005al2g2la48h0ga5a5858085201kh80rm25",
    # "BAIDUID_BFESS": "27314908231773EEB8B115A2C1FA0796:FG=1",
    # "ZFY": "xLvRqnKfXx6QNiFQRG:ASd9WiSxhvLZV8ROkaBSwyN7o:C",
    # "delPer": "0",
    # "PSINO": "1",
    # "__bid_n": "19a4d72bc428048ffd640c",
    # "XFI": "a37a15b0-bf88-11f0-bc88-c5de288a0f67",
    # "XFCS": "7C1DA76DFC5BE3185AA43C31FE045003057705D5AB807C39749AA2CE68E06B41",
    # "XFT": "uXIuewju3lMbMI7THFFM/7HFys8vH2en6BOu+uQzv5Q=",
    # "Hm_lpvt_01e907653ac089993ee83ed00ef9c2f3": "1762926572",
    # "ab_sr": "1.0.1_Mzk4NjNmNzcyOGU5ODY3YzkwNWQ4ZDlhYTgzMTVlZjc1NzE1MzkxMDAzNjU5YjNjNWM3NDQyZWJlMzgzZDA1MjlmY2I0NmRjOTgwMTRmNGVjNmQwMGNhZjZmNDlmYTVkNDgxZGIzMzYwZDYzNTRiYmQ4MWMxM2I5MjRmZjhjODRhZDJhMWE4NjA2N2QyNjcxNWQzMjFkNmI4MTYyZGQ0Mzg0MjM3Njg1ZGU0YjE2NmJlNzEyYmIyNGJkMTM2YWFm",
    # "RT": "\"z=1&dm=baidu.com&si=4929a53f-cdba-4c02-90bc-49d8eb6a37f7&ss=mhvbmuj8&sl=3z&tt=14fle&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ld=9cdwy\""
}
url = "https://yiyan.baidu.com/eb/chat/conversation/v2"
data = {
    # "sign": sign,
	"sign": sign,
    # "sign": "1762484406832_1762504383689_7q3PmKHoj1qfheFOiwyJEqHOHtYBQV4PZP5H3xUrkgAx5ahq3+D/32t4ODBBN5gckeDWwYgHo1rOVT/7fpKpnOFasmYLLtoqtCQgRhxNQGJSydwdKa9x7/8PP9T6m+yWvGva1pS4OUmqDaAvhOCBRq2QUXZvy7jIZzokng+yi/fXZmhfjyCun7rxW8F/EkrkjvMIGEj0ArJMglszMj3WZgYE8lbeSNAo25VpbW9vIXdtVa1ABS3Sy9GZeQzZRUvyJk2JLGqQdLifgyel8YAGsDB++kN789LqfxodveSd+Nho/xO3H4b9vmT4F1nNhUmgopmLBC8mfJ8cjvoZisaoxb6wCf+bovzFTkPevLrK5nCdUGlANzr7YuwnYkBmtCMDQRpeOxa8SACCUqEmW1aOIkC6E3TSq6JLOkCi6baxZk/Vgz5Ezt8bKQwy5JlriDYZLgSkSnV5Z58HyYbkrxIRXMdaZ4zg6KzeXtqyqRfbWC0=",
    "timestamp": timestamp + 45,
    "deviceType": "pc",
    "jt": jt,
    # "jt": "31$CODED--v30eyJrIj4iNiI0Iix5IkciQEdHREhESUlPS1BOTSJJIkFqIjwiNTw8OT05Pj5EQEVDQiI+IjYzIlEiSlFRTlJOUzM1Ojw5NSIzIit5IkYiPiI8IjYiTiJHRUlPSExKTiJLImsiPSI2P2g9bDtsPm90cERGQ0VKSXp5SVEpfDI/QD1zOzEyK24taHY3bGx1cTE9cy4tQnxGTU1KTkpPT1VRVjQzfF8ieW90bXgtLWgiIn0=",
    "text": "geo是什么",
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
