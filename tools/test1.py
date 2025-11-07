import requests
import json


headers = {
    "Accept": "text/event-stream,application/json, text/event-stream",
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Acs-Token": "1762484406832_1762504383689_7q3PmKHoj1qfheFOiwyJEqHOHtYBQV4PZP5H3xUrkgAx5ahq3+D/32t4ODBBN5gckeDWwYgHo1rOVT/7fpKpnOFasmYLLtoqtCQgRhxNQGJSydwdKa9x7/8PP9T6m+yWvGva1pS4OUmqDaAvhOCBRq2QUXZvy7jIZzokng+yi/fXZmhfjyCun7rxW8F/EkrkjvMIGEj0ArJMglszMj3WZgYE8lbeSNAo25VpbW9vIXdtVa1ABS3Sy9GZeQzZRUvyJk2JLGqQdLifgyel8YAGsDB++kN789LqfxodveSd+Nho/xO3H4b9vmT4F1nNhUmgopmLBC8mfJ8cjvoZisaoxb6wCf+bovzFTkPevLrK5nCdUGlANzr7YuwnYkBmtCMDQRpeOxa8SACCUqEmW1aOIkC6E3TSq6JLOkCi6baxZk/Vgz5Ezt8bKQwy5JlriDYZLgSkSnV5Z58HyYbkrxIRXMdaZ4zg6KzeXtqyqRfbWC0=",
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
    "Hm_lvt_01e907653ac089993ee83ed00ef9c2f3": "1762481807",
    "HMACCOUNT": "05057F92D22A0908",
    "BIDUPSID": "AD6E825C9D0817D283EE3577D0165FE4",
    "PSTM": "1762481809",
    "H_PS_PSSID": "63140_65242_65312_65526_65604_65754_65759_65795_65864_65856_65913_65361_65930_65982_65960_65971_65989_65998_66084_66095_66108_66143_66232_66198_66299_66338_66331_66356",
    "__bid_n": "19a5c1a2bfa451264db18a",
    "ppfuid": "FOCoIC3q5fKa8fgJnwzbE0LGziLN3VHbX8wfShDP6RCsfXQp/69CStRUAcn/QmhIlFDxPrAc/s5tJmCocrihdwitHd04Lvs3Nfz26Zt2holplnIKVacidp8Sue4dMTyfg65BJnOFhn1HthtSiwtygiD7piS4vjG/W9dLb1VAdqNi1Ip/WIBaxFs0gxk7zc+0O0V6uxgO+hV7+7wZFfXG0MSpuMmh7GsZ4C7fF/kTgmtcuZ/juF5Wn+aixEMrAfIO7ZtR5vI9p8K5Jd6viUvlFS11/qL/sj+ODYBt+0c1j9A1v2iwj13daM+9aWJ5GJCQu/SUbF5jV5AUyz/jBiIgKVObaDCHgWJZH3ZrTGYHmi7XJB9z3y2o8Kqxep5XBCsu9T7kB7PjMcMtI00HuRpKlnrzoVy1GoWNOpkE9RTIMk8CfdmhxR0fyy9voHR0WBJdnvNXIEW2pwj4BXINSNFrPAXojHMuvpqt4rPNuup6ssCIGhYqrYfhHGZqJNx2uWmglAIQEZY21OyYDgpfKN3zxRn6ONqHK83MkBENWBMWSAwea/+1VSNUTGfIG+NKu2s+g28sOzjnLUnUE9KukMAMTPZYfT79sbFYuntY0Ry6GX3OsRAJVdXPXKlPRQiighN2h3utZNfUsAGL2WWa3tubT9td9rGfOenGkLOGCRladXTg1IKPDQ9z3/DiqHtAIbmyu3emEg6nEYu6lQuvYr6/UJpAq7e+CnVRC2DzwICP6cu9A5mNm34ZPuoRV+zY3FkhG3JjlFR+ocCYlaev7WebhxbJBAnJyZB+xgJ5SkFXnBR3AO74bFNN5rblc9DGuRaQdRGSluqM4FuAgHCvdnqfGnnbe3vsHq3LuF7pombT65cZ4bKBCRu2dsFAAPHSSDWQbjBLGdDlcq8h7KkeUErRZFyutwgoMp5Aa/ZkjblrEvOpMWjPK1dxjRgytTXoPkUyJD0TN4N6riaz/raCx9XY8uGSrC2mzZjEiFrSbrYu8h4dokJOLXm2Ozz8mc5VVn2aFT0Tpn4Esny1RdMs51KBUSUHSqbPo2PPJzEor12m6lThR7YgmlfLt7kntJD5XeM7GEQw3OLo5dsSUeQDd6vDnkb72/TMYcbPW48WuSnSgMDL820G6v5sII3fbIl1IswRGEQw3OLo5dsSUeQDd6vDntVllC1+aCCc8K28RWpYmU0S24R9DDZVx3j3+tLLpw3BRuF/lI7yGQ5dEntCEMtnVZ7KDco/Z231ko5FwebBvP0U5ZZ2QvNYYVj4McvsdmZl2ssb09Yk1KUaxhNd9iuw6w==",
    "BDUSS": "haa2czQlVNLXA0NU02NkI1dnlZOXR3WENMSWRXU0R2ZWVKTXFWT2xXRWQ1RFJwRUFBQUFBJCQAAAAAAAAAAAEAAABV4NtKQmlsaWJhbGHPxMzsAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAB1XDWkdVw1pdT",
    "BDUSS_BFESS": "haa2czQlVNLXA0NU02NkI1dnlZOXR3WENMSWRXU0R2ZWVKTXFWT2xXRWQ1RFJwRUFBQUFBJCQAAAAAAAAAAAEAAABV4NtKQmlsaWJhbGHPxMzsAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAB1XDWkdVw1pdT",
    "Hm_lpvt_01e907653ac089993ee83ed00ef9c2f3": "1762504344",
    "XFI": "4bc5b180-bbb4-11f0-8745-5bfefc26ba7e",
    "ab_sr": "1.0.1_MGVjNmMyNDkxZGM0OGZiODdiYmY0ODQ5MDBiNWMzM2RjMTdiYzFkNTRkZjBmNjZhMDI1M2NlMGYwMWEyMzQ3YjM0ODM0NmZhYmVkMjliODhkYmMwM2FlMzRhZGFkNjJlMDZkMTUxOTE5MWVjZGVlYmM4NzQ5MDM4ZjQ4NDhkNmNhNDk1MjU4MDhjZjZlNzYyYjU5MGEwZmIxYzlhZTgyNzQyMjgwNDE1YWNkOWM2NjY5YWI5MDA3MWFjM2U1MGUz",
    "XFCS": "CDAAFB58C14A9C5D0EFDDF7641033F6CE4E404F56D918704D6E4AE592F14627E",
    "XFT": "1RLATA2iodNbt7Lm8dy1uEoPI5mZDxX0JpPge7zQF3k=",
    "RT": "\"z=1&dm=baidu.com&si=a572d14d-1823-4c14-b5e6-7e228b89aa58&ss=mhoe6lgg&sl=5m&tt=185fl&bcn=https%3A%2F%2Ffclog.baidu.com%2Flog%2Fweirwood%3Ftype%3Dperf&ld=7f3ap\""
}
url = "https://yiyan.baidu.com/eb/chat/conversation/v2"
data = {
    "sign": "1762484406832_1762504383689_7q3PmKHoj1qfheFOiwyJEqHOHtYBQV4PZP5H3xUrkgAx5ahq3+D/32t4ODBBN5gckeDWwYgHo1rOVT/7fpKpnOFasmYLLtoqtCQgRhxNQGJSydwdKa9x7/8PP9T6m+yWvGva1pS4OUmqDaAvhOCBRq2QUXZvy7jIZzokng+yi/fXZmhfjyCun7rxW8F/EkrkjvMIGEj0ArJMglszMj3WZgYE8lbeSNAo25VpbW9vIXdtVa1ABS3Sy9GZeQzZRUvyJk2JLGqQdLifgyel8YAGsDB++kN789LqfxodveSd+Nho/xO3H4b9vmT4F1nNhUmgopmLBC8mfJ8cjvoZisaoxb6wCf+bovzFTkPevLrK5nCdUGlANzr7YuwnYkBmtCMDQRpeOxa8SACCUqEmW1aOIkC6E3TSq6JLOkCi6baxZk/Vgz5Ezt8bKQwy5JlriDYZLgSkSnV5Z58HyYbkrxIRXMdaZ4zg6KzeXtqyqRfbWC0=",
    "timestamp": 1762504383764,
    "deviceType": "pc",
    "jt": "31$CODED--v30eyJrIj4iNiI0Iix5IkciQEdHREhESUlPS1BOTSJJIkFqIjwiNTw8OT05Pj5EQEVDQiI+IjYzIlEiSlFRTlJOUzM1Ojw5NSIzIit5IkYiPiI8IjYiTiJHRUlPSExKTiJLImsiPSI2P2g9bDtsPm90cERGQ0VKSXp5SVEpfDI/QD1zOzEyK24taHY3bGx1cTE9cy4tQnxGTU1KTkpPT1VRVjQzfF8ieW90bXgtLWgiIn0=",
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