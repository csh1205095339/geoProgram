import requests


headers = {
    "Accept-Language": "zh-CN,zh;q=0.9",
    "Cache-Control": "no-cache",
    "Connection": "keep-alive",
    "Content-Type": "application/json",
    "Origin": "https://chat.baidu.com",
    "Pragma": "no-cache",
    # "Referer": "https://chat.baidu.com/search?word=%E9%99%88%E6%A2%A64%E6%AF%940%E6%88%98%E8%83%9C%E6%B2%B3%E5%8C%97%E9%98%9F%E4%BD%95%E5%8D%93%E4%BD%B3&extParamsJson=%7B%22enter_type%22%3A%22home_aiinput_askai%22%2C%22sa%22%3A%22home_aiinput_aiaskdefaultq%22%7D&usedModel=%7B%22modelName%22%3A%22smartMode%22%2C%22modelFunction%22%3A%7B%22deepSearch%22%3A%221%22%7D%7D&numeroData=%7B%7D",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
    "X-Chat-Message": "query:test,anti_ext:%7B%22inputT%22%3A3456%2C%22ck1%22%3A177%2C%22ck9%22%3A478%2C%22ck10%22%3A712%7D,enter_type:home_aiinput_askai,re_rank:2,modelName:DeepSeek-V3-0324,sa:bkb",
    "accept": "text/event-stream",
    "isDeepseek": "1",
    "landingPageSwitch;": "",
    "personifiedSwitch": "0",
    "sec-ch-ua": '"Chromium";v="142", "Google Chrome";v="142", "Not_A Brand";v="99"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"macOS"',
    "source": "pc_csaitab"
}
headers = {
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'Content-Type': 'application/json',
    'Origin': 'https://chat.baidu.com',
    'Pragma': 'no-cache',
    # 'Referer': 'https://chat.baidu.com/search?word=%E9%99%88%E6%A2%A64%E6%AF%940%E6%88%98%E8%83%9C%E6%B2%B3%E5%8C%97%E9%98%9F%E4%BD%95%E5%8D%93%E4%BD%B3&extParamsJson=%7B%22enter_type%22%3A%22home_aiinput_askai%22%2C%22sa%22%3A%22home_aiinput_aiaskdefaultq%22%7D&usedModel=%7B%22modelName%22%3A%22smartMode%22%2C%22modelFunction%22%3A%7B%22deepSearch%22%3A%221%22%7D%7D&numeroData=%7B%7D',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-origin',
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36',
    'X-Chat-Message': 'query:test,anti_ext:%7B%22inputT%22%3A3456%2C%22ck1%22%3A177%2C%22ck9%22%3A478%2C%22ck10%22%3A712%7D,enter_type:home_aiinput_askai,re_rank:2,modelName:DeepSeek-V3-0324,sa:bkb',
    'accept': 'text/event-stream',
    'isDeepseek': '1',
    'landingPageSwitch': '',
    'personifiedSwitch': '0',
    'sec-ch-ua': '"Chromium";v="142", "Google Chrome";v="142", "Not_A Brand";v="99"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"macOS"',
    'source': 'pc_csaitab'
}
cookies = {
    "BA_HECTOR": "2k0k0l040ga10h2ka40005agag8ka31kh8mdt24"
}
url = "https://chat.baidu.com/aichat/api/conversation"
data = '{"message":{"inputMethod":"chat_search","isRebuild":false,"content":{"query":"","agentInfo":{"agent_id":[""],"params":"{"agt_rk":2,"agt_sess_cnt":1}"},"agentInfoList":[],"qtype":0,"aitab_ct":"","extData":{"enter_type":"home_aiinput_askai"}},"searchInfo":{"srcid":"","order":"","tplname":"","dqaKey":"","re_rank":"2","ori_lid":"11288213476211300510","sa":"bkb","enter_type":"home_aiinput_askai","chatParams":{"setype":"csaitab","chat_samples":"WISE_NEW_CSAITAB","chat_token":"NDgxNDE5OGF8MDk4ZjZiY2Q0NjIxZDM3M2NhZGU0ZTgzMjYyN2I0ZjZ8MTc2Mjk0MTQyODc3OHwxMTY4NTkyMDY0ODkyNjM0Njg1MQ==-11685920648926346851-3","scene":""},"blockCmpt":[],"usedModel":{"modelName":"DeepSeek-V3-0324","modelFunction":{"deepSearch":"0","internetSearch":"0"}},"landingPageSwitch":"","landingPage":"aitab","ecomFrom":"","isInnovate":2,"applid":"","a_lid":"","out_enter_type":"","showMindMap":false},"from":"","source":"pc_csaitab","query":[{"type":"TEXT","data":{"text":{"query":"test","extData":"{}","text_type":""}}}],"anti_ext":{"inputT":3456,"ck1":177,"ck9":478,"ck10":712}},"setype":"csaitab","rank":2}'.encode('unicode_escape')
response = requests.post(url, headers=headers, cookies=cookies, data=data, verify=False)

print(response.text)
print(response)