import requests
import json


headers = {
    "accept": "application/json, text/plain, */*",
    "accept-language": "zh-CN,zh;q=0.9",
    "cache-control": "no-cache",
    "content-type": "application/json",
    "origin": "https://yuanbao.tencent.com",
    "pragma": "no-cache",
    "priority": "u=1, i",
    "sec-ch-ua": "\"Chromium\";v=\"142\", \"Google Chrome\";v=\"142\", \"Not_A Brand\";v=\"99\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"macOS\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
    "x-source": "web",
}
cookies = {
    "hy_user": "7e546a765c62486db5ae054d101c2918",
    "hy_token": "8tE8bq6InCxff5mUqQZfc9aGHP6NPD80Cr/k258SiLJ9CYW8HiMzU5pREYyvnbvj+ZzKgb35K43/x3uOlnbKz/BF1WwZTb47YheHth6pejFmjDn8e6NptCZld5qKEt3593BH4drYIb7zJgZtg89mBsD8YAhSa0UWw7mKK0EUlBl1KGLMlW5mT7AprpScSRTiSHg37k404aQo25DHS8nur4+BABHJ4k0zn6LmN7ZD6eXqVgH6sUQzgBUGQVBlKa+m+yTTAU9F6buiTHUWkWz115KBO2553KMlUAL+zcx6kNGY/Sv7tEXm2GDZbhB73QIRebTNFoB6Qf3LcMOeazxL+qg+Z4LVnMa8U9CUGG10R024fHY+oQYjqIDUvLbT6TlTioWx7ORBWHFMUaHngvcubppN6niyONWwRrCfYbaGQFakY+lG+KrltUVNlQrgZVO0tqKA34HRD6ydM8umZ/XFogSYOTF+0JkS8jcVkJhKBT92acDw6d4WioeetP+LYvGQzCO2rlux3pDkj3b8jwOsV1VyT0BnMbz2GprESL6nxzPpbJhgDdJhgOonakeNxqykMr5LKaoXXzchxQ6dvE+zwQ==",
}
url = "https://yuanbao.tencent.com/api/user/agent/conversation/create"
data = {
    "agentId": "naQivTmsDa"
}
data = json.dumps(data, separators=(',', ':'))
response = requests.post(url, headers=headers, cookies=cookies, data=data)

print(response.text)
print(response)