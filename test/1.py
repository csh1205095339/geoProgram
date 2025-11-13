import requests

#
# headers = {
#     "Accept": "text/html",
#     "Accept-Language": "zh-CN,zh;q=0.9",
#     "Cache-Control": "no-cache",
#     "Connection": "keep-alive",
#     "Pragma": "no-cache",
#     "Sec-Fetch-Dest": "document",
#     "Sec-Fetch-Mode": "navigate",
#     "Sec-Fetch-Site": "none",
#     "Sec-Fetch-User": "?1",
#     "Upgrade-Insecure-Requests": "1",
#     "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
#     "sec-ch-ua": "\"Chromium\";v=\"142\", \"Google Chrome\";v=\"142\", \"Not_A Brand\";v=\"99\"",
#     "sec-ch-ua-mobile": "?0",
#     "sec-ch-ua-platform": "\"macOS\""
# }
url = "http://172.16.1.37:10444/api/v1/kimi"
params = {
    "message": "积存金怎么买?"
}
# response = requests.get(url, headers=headers, params=params)
response = requests.get(url, params=params, timeout=240)
# print(response.text)
# data = response.json()["data"]
# print(response.json()['code']==200)
print(response.json()['data'])
# for i in response.json()['data']:
# 	print(i)