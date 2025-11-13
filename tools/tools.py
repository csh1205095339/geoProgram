import random
import string
import time
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import base64
import json


# AES 加密
def aes_encrypt(plain_text, key, iv):
    cipher = AES.new(key, AES.MODE_CBC, iv)  # 使用自定义的密钥和 IV
    ct_bytes = cipher.encrypt(pad(plain_text.encode(), AES.block_size))  # 填充明文
    ct = base64.b64encode(ct_bytes).decode()  # 密文
    return ct


# AES 解密
def aes_decrypt(ct, key, iv):
    ct = base64.b64decode(ct)
    cipher = AES.new(key, AES.MODE_CBC, iv)  # 使用相同的密钥和 IV
    pt = unpad(cipher.decrypt(ct), AES.block_size)  # 解密并去掉填充
    return pt.decode('utf-8')


def wrapper_kimi_body(t):
    body_bytes = t.encode('utf-8')

    # 创建一个长度为 5 的 bytearray
    bytes_array = bytearray(5)

    # 获取字符串长度
    length = len(body_bytes)

    # 将长度转换为字节并填充后四个字节
    bytes_array[1:] = length.to_bytes(4, byteorder='big')

    return bytes(bytes_array) + body_bytes

def ana_kimi_body(t):
    length = 0
    result = []
    while 5+length == len(t)-1:
        # 提取前五个字节
        length_bytes = t[1:5]
        # 将字节转换为整数（大端字节序）
        length = int.from_bytes(length_bytes, byteorder='big')
        # 提取实际的 body 内容
        body_bytes = t[5:5 + length]
        result.append(body_bytes)
    return result

def generate_random_string(length):
    # 定义可以使用的字符集（包括字母和数字）
    characters = string.ascii_letters + string.digits
    # 生成随机字符串
    return ''.join(random.choice(characters) for _ in range(length))


def get_baidu_sign(plain_text, timestamp = int(time.time()*1000)):
    # 自定义密钥和 IV
    key = b'euaaouseoyauwkyg'  # 16 字节密钥（AES-128）
    iv = b'1234567887654321'  # 16 字节 IV
    ct = aes_encrypt(plain_text, key, iv)
    import datetime

    # 获取今天的日期
    today = datetime.date.today()

    # 构造今天中午 11 点的时间（时: 11, 分: 00, 秒: 00）
    noon_time = datetime.datetime.combine(today, datetime.time(11, 0, 0))

    # 获取当天中午 11 点的时间戳（单位：秒）
    noon_timestamp = int(noon_time.timestamp()*1000)
    result = '1762484406832' + '_' + str(timestamp) + '_' + ct
    # result = '1762916400000' + '_' + str(timestamp) + '_' + ct
    return result


def uY(a0):
    a1 = ""
    for a2 in range(len(a0)):
        a3 = ord(a0[a2])  # 获取字符的 Unicode 码点
        a4 = a2 % 32
        if 41 <= a3 <= 122:  # 检查字符是否在范围内
            if a3 + a4 > 122:
                a1 += chr(40 + a3 - 122 + a4)  # 超过 z 的处理
            else:
                a1 += chr(a3 + a4)  # 正常加法
        else:
            a1 += a0[a2]  # 其他字符保持不变
    return a1


def xZ(a1):
    # 使用 Python 的 base64 模块进行编码
    if isinstance(a1, str):
        # 将字符串转换为字节
        a1_bytes = a1.encode('latin1')  # 使用 Latin1 编码
        return base64.b64encode(a1_bytes).decode('ascii')  # 编码并转换为 ASCII 字符串
    else:
        raise ValueError("Input must be a string.")


def BO(a0, a1="31$"):
    return a1 + a0

def get_jt(src_obj=''):
    # 示例用法
    return BO(xZ(uY(src_obj)))


def get_wk():
    def a0(value):
        a1 = hex(int(value))[2:]  # Convert to hex and remove '0x'
        return "0" * (6 - len(a1)) + a1  # Pad with zeros to ensure length is 6

    a1 = a0(int(time.time() * 1000))  # Get current time in milliseconds
    a2 = a0(random.randint(0, (2 ** 48) - 1))  # Random number in range [0, 2^48 - 1]

    def a3_function(a0):
        a1 = 321
        for a4 in a0:
            if a4.isdigit():
                a1 = (a1 << int(a4)) % 10000
        return str(a1).zfill(4)[-4:]  # Ensure length is 4, pad with zeros if necessary

    a3 = a1 + a3_function(a1 + a2[:7]) + a2  # Concatenate results
    return a3

def get_j(timestamp = str(int(time.time()*1000))):
    return get_wk()+ '|' + "https://yiyan.baidu.com/" + '|' + timestamp + '|' + "\"timeout\""

def to_base32_fraction(num, precision=11):
    """将浮动数转换为 32 进制字符串"""
    if not (0 < num < 1):
        raise ValueError("The number must be between 0 and 1.")

    result = ""
    while precision > 0:
        num *= 32  # 将小数部分放大
        digit = int(num)  # 取整数部分作为当前的 32 进制数字
        num -= digit  # 移除整数部分
        result += "0123456789abcdefghijklmnopqrstuvwxyz"[digit]  # 映射到 32 进制字符
        precision -= 1

    return result

def to_base32_integer(num):
    """将整数转换为 32 进制字符串"""
    if num == 0:
        return "0"

    digits = "0123456789abcdefghijklmnopqrstuvwxyz"
    result = ""

    while num > 0:
        result = digits[num % 32] + result  # 取余并将字符加入结果字符串的前端
        num //= 32  # 更新商

    return result

def from_base32_fraction(base32_str):
    """将 32 进制的小数部分还原为数字"""
    digits = "0123456789abcdefghijklmnopqrstuvwxyz"
    base32_map = {char: i for i, char in enumerate(digits)}  # 创建字符到数字的映射

    fraction_str = base32_str[:]

    num = 0.0
    for i, char in enumerate(fraction_str):
        num += base32_map[char] * (32 ** -(i + 1))  # 每个字符乘以 32^(-位置)

    return num

def get_d0(timestamp = None):
    random_num = random.random()
    part_1 = to_base32_fraction(random_num)
    part_2 = to_base32_integer(timestamp)
    result = part_1 + part_2
    return result



if __name__ == '__main__':
    # # 自定义密钥和 IV
    # key = b'euaaouseoyauwkyg'  # 16 字节密钥（AES-128）
    # iv = b'1234567887654321'  # 16 字节 IV
    # dec_text = aes_decrypt(ct="qkdGa7zZjd+yz/3DJc/rtSmG/56xv4cZZpbmyCKl7b2VpyvJgMC41XQNQxHk/psYgBv2rXdKq6c1qPkttMqFpBAtZ8YMMtWzvHEhF1+Ilqpebqq7us72OlnPXCXXBNERuaRcQtGMbiEQvT61zy9fmG/zj99/Rqzt+6LyjwbmwQ43Qv1q5GKbHgL2BPDWPWFU0FS82p4X7v3MwPDU/TCeJii9QAfrRk0ROjw4YJ5tDiU/OQ6pYpws5sBNARN7C04QG9Uc/Gs/bqF2xMaxg7quyBZF1jxh5GGvFsbZlYzt8rhaZy/KJ4Y06LCLlCnoma7QuH4TaAMmSkEE/L9VZ8oymVg/9wrGfB2MJeNzl2hWHaZGv7wJxV9QIXshGL5/WVXR7FD6qZE8jZAnZoHlgIfrojB2MVg9KaSDbB0W2BMcHw/p2avvPIhjLqlIouXBUpjdJhNRw/xMR8iYrzTWWfMhUYZfZYsn9IYULKtPM0rxfD8=", key=key, iv=iv)
    # dec_text2 = aes_decrypt(ct="2AaBKDyMgbjSp/w/x1vZf8Yq1BPvxMjJe7vJVkt5M3wQ/ws65/7TbvYyCTJZonf1B5mIwt/zOTmWtdlCy3vnj9qaeC2aGjjg37rZpMrXFt/b8LiIVFp3nRHI5Krym4DRpY3UW/Wl3sNOxwOBi75+qx6XwaPO5UBDYiKIUKSNszBN4l14xMAQCCviVl8AOySSD8S+HR7Khz4tkYeEBvgKrsVNylvu14o9OWnFGoLBMRiIz5NgHoG0f14zIHwMuZTpkNRBvbrC0cLpyHGDNksBvfhZk11FZ3AAMsOJbzXrEGGC5ZS+sCfttoKOOWdxlp1i7Aqc9yH3zrYsqGTM2dFRJTXNcW+KxA440UMvNYpqmHzNtx/dYZ5JOqz6Er/iomVUvgRhHWomfnpJpLD5CdWJuKxcUUQTM/kZbrfbk9J9Br5mdyvb4aN7IPZllHIAAAFb40y/Qd2xcaOCguAEPLoJeubv4VngMRAuHhC3PuQZ6lk=", key=key, iv=iv)
    # print(dec_text)
    # print(dec_text2)
    # pass
	# print(from_base32_fraction("74jletfr1o"))
    # print(to_base32_fraction(0.22325655584705117))
# if __name__ == '__main__':
#     #     body = '{"scenario":"SCENARIO_K2","tools":[{"type":"TOOL_TYPE_SEARCH","search":{}}],"message":{"role":"user","blocks":[{"message_id":"","text":{"content":"test"}}],"scenario":"SCENARIO_K2"},"options":{"thinking":false}}'
#     #     headers = get_kimi_header(body)
#     #     print(headers)
	pass
