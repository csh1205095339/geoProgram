import asyncio

import requests
from ddddocr import DdddOcr
from playwright.async_api import async_playwright, TimeoutError
from tools.common import common_redis4
from loguru import logger
from tools.mysqlConnect import MYSQL_CONNECT
from tools.utils import online_phone_list
from PIL import Image
from io import BytesIO
import time
import re

mysql_connect = MYSQL_CONNECT()
def save_cookie(phone, auth):
	try:
		redis_status_key = 'ai:wenxinyiyan:cookies:status'
		redis_cookie_key = 'ai:wenxinyiyan:cookies:cookie'
		common_redis4.hset(redis_status_key,phone,"1")
		common_redis4.hset(redis_cookie_key,phone,auth)
		print(f"{phone} cookie设置已完成")
	except Exception as e:
		print(e)

async def launch_browser():
	playwright = await async_playwright().start()
	context = await playwright.chromium.launch(
		headless=False,

		args=[
			"--window-size=1200,640",
			# "--start-maximized"
			"--disable-gpu",
		],
	)
	# 创建上下文时设置 UA
	context = await context.new_context(
		user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
		           "AppleWebKit/537.36 (KHTML, like Gecko) "
		           "Chrome/122.0.0.0 Safari/537.36"
	)
	# context = await playwright.firefox.launch(headless=False,
	#                                           args=["--lang=zh-CN"]  )

	page = await context.new_page()
	page.set_default_timeout(1000000)

	await page.add_init_script("""
		Object.defineProperty(navigator, 'webdriver', {
			get: () => undefined
		});
		window.navigator.chrome = { runtime: {} };
	""")
	# await page.route("**/*", lambda route: route.abort()
	# if route.request.resource_type == "image"
	# else route.continue_())

	await asyncio.sleep(1)  # 等待 profile 锁释放
	return playwright, context, page


async def login(phone):
	times = 3
	count = 0
	while count < times:
		count += 1
		playwright, context, page = await launch_browser()
		global token_future

		loop = asyncio.get_running_loop()
		token_future = loop.create_future()
		try:
			url = "https://yiyan.baidu.com/"
			await page.goto(url)
			await asyncio.sleep(5)
			await page.wait_for_selector('button:has-text("登录")', state="attached", timeout=30000)
			# # phone = "15210014144"
			# await asyncio.sleep(5)
			# user_login_btn = page.locator('div[class="user-info"]')
			# phone_login_mobile_number_input = page.locator('input[class="phone-login-mobile-number"]')
			verify_code_btn = page.locator('button:has-text("发送验证码")')
			verify_code_input = page.locator("input[placeholder='验证码'][name='password']")
			login_btn = page.locator('button:has-text("登录")')
			login_input = page.locator('input[value="登录"][id="TANGRAM__PSP_11__smsSubmit"]')
			phone_login_number_input = page.locator('input[placeholder="请输入手机号"][name="username"]')
			smsIsAgree = page.locator('input[name="smsIsAgree"]')
			captcha_dialog = page.locator('div[id="TANGRAM__PSP_55__pop"]')
			captcha_input = page.locator('input[name="confirmVerifyCode"]')
			captcha_confirm_btn = page.locator('button[id="TANGRAM__PSP_62__confirm_continue"]')
			captcha_img = captcha_dialog.locator('img[id="TANGRAM__PSP_11__confirmVerifyCodeImg"]')
			# 查找具有特定 id 的 <span> 元素
			sms_error_span = page.locator('#TANGRAM__PSP_11__smsError')
			# user_name_span = page.locator('span[class="user-name"]')
			# captcha_div = page.locator('div[class="yidun_modal__wrap"]')
			# # 优先直填
			if await login_btn.is_visible():
				await login_btn.click()
				await asyncio.sleep(3)
				await phone_login_number_input.type(phone)
				# 使用选择器定位并点击 "发送验证码" 按钮
				await verify_code_btn.click()
				start_time = int(time.time())
				# 有效化登录input
				await smsIsAgree.click()

				# 获取该标签下的文本内容
				content = await sms_error_span.inner_text()
				if content:
					print("登录环境出现问题:", content)
					await page.close()
					return
				await asyncio.sleep(3)
				if await captcha_dialog.is_visible():
					logger.warning(f"{phone} 出现图片验证码")
					captcha_image_url = await captcha_img.get_attribute("src")
					result = ""
					while len(result) < 4:
						result = ""
						response = requests.get(captcha_image_url)
						ocr = DdddOcr(show_ad=False)
						ocr.set_ranges(charset_range=2)
						image = Image.open(BytesIO(response.content))
						recognize_result = ocr.classification(image, probability=True)
						for i in recognize_result['probability']:
							result += recognize_result['charsets'][i.index(max(i))]
						print("ddddocr识别结果:", result)
					await captcha_input.type(result)
					await captcha_confirm_btn.click()
					await asyncio.sleep(1)
					# input("请处理完验证码后按回车继续...")

				# # 登陆
				code = ""
				deadline = start_time + 60

				while time.time() < deadline:
					print(
						f"SELECT * FROM recv_sms WHERE phone_num = {phone} AND recv_time >= {start_time} AND recv_time <= {deadline}")
					rows = mysql_connect.select_sql(
						f"SELECT * FROM recv_sms WHERE phone_num = {phone} AND recv_time >= {start_time} AND recv_time <= {deadline}")
					if rows:
						print(rows)
						msg = rows[0][1]
						code = re.search(r'(\d{4,6})', msg).group(1)
						break
					time.sleep(3)

				if not code:
					logger.warning(f"{phone} 未获取到验证码，准备重试")
					await page.close()
					return
				else:
					print(code)
				await verify_code_input.type(code)
				await login_input.click()
				await asyncio.sleep(3)
				cookies = await page.context.cookies()
				for cookie in cookies:
					print(cookie)
			await page.close()
			return
		# 		return
			# 	await phone_login_mobile_number_input.type(phone)
			# 	start_time = int(time.time())
			# 	# 使用选择器定位并点击 "发送验证码" 按钮
			# 	await verify_code_btn.click()
			#
			# 	await asyncio.sleep(2)
			# 	if await captcha_div.count() > 0:
			# 		logger.warning(f"{phone} 出现验证码休息一会儿再请求")
			# 		await asyncio.sleep(120)
			# 		continue
			# 		# input("请处理完验证码后按回车继续...")
			# 	# # 登陆
			# 	code = ""
			# 	deadline = start_time + 60
			#
			# 	while time.time() < deadline:
			# 		print(f"SELECT * FROM recv_sms WHERE phone_num = {phone} AND recv_time >= {start_time} AND recv_time <= {deadline}")
			# 		rows = mysql_connect.select_sql(
			# 			f"SELECT * FROM recv_sms WHERE phone_num = {phone} AND recv_time >= {start_time} AND recv_time <= {deadline}")
			# 		if rows:
			# 			print(rows)
			# 			msg = rows[0][1]
			# 			code = re.search(r'(\d{4,6})', msg).group(1)
			# 			break
			# 		time.sleep(3)
			#
			# 	if not code:
			# 		logger.warning(f"{phone} 未获取到验证码，准备重试")
			# 		return
			# 	# code = input("请输入验证码:\n")
			# 	await verify_code_input.type(code)
			# 	await login_btn.click()
			# 	await asyncio.sleep(3)
			# 	if "登录" not in await user_name_span.inner_text():
			# 		logger.success(f"{phone} 登录成功")
			# 		cookies = await page.context.cookies()
			# 		for cookie in cookies:
			# 			if cookie["name"] == "kimi-auth":
			# 				save_cookie(cookie)
			# 		return
			# 	else:
			# 		logger.error(f"{phone} 登录失败，准备重试")
			# 		return
			# await asyncio.sleep(1000000000)
		except Exception as e:
			print(e)
			await page.close()
			pass


async def main():
	donot_login_list = ["15300213491"]

	# status_list = common_redis4.hgetall("ai:deepseek:cookies:status")
	# print(status_list)
	# for phone, status in status_list.items():
	# 	if status == "1":
	# 		logger.error(f"{phone} 当前已掉线 重新登录")
	# 		await login(phone)
	#

	# 15321501171
	# 17701036032
	# 15321353912
	# 17710060291
	# 17701372219
	# 15313528920
	await login("15321501171")
	# for phone in online_phone_list:
	# 	if phone in donot_login_list:
	# 		continue
	# 	await login(phone)


if __name__ == '__main__':
	asyncio.run(main())
