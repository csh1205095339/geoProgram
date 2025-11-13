import asyncio
import re
import time
from playwright.async_api import async_playwright, TimeoutError
from tools.common import common_redis4
from loguru import logger
from tools.mysqlConnect import MYSQL_CONNECT
from tools.utils import online_phone_list

login_flag = False
token_future = None  # 新增：让 handle_response 能把 token 传回 login()
mysql_connect = MYSQL_CONNECT()
def save_cookie(phone, auth):
	try:
		redis_status_key = 'ai:kimi:cookies:status'
		redis_cookie_key = 'ai:kimi:cookies:cookie'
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
			"--window-size=1680,819",
			# "--start-maximized"
			"--disable-gpu",
		],
	)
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
			url = "https://www.kimi.com/"
			await page.goto(url)
			await page.wait_for_selector('div[class="user-info"]', state="attached", timeout=30000)
			# phone = "15210014144"
			await asyncio.sleep(5)
			user_login_btn = page.locator('div[class="user-info"]')
			phone_login_mobile_number_input = page.locator('input[class="phone-login-mobile-number"]')
			verify_code_btn = page.locator('button:has-text("发送验证码")')
			verify_code_input = page.locator("input[placeholder='请输入验证码']")
			login_btn = page.locator('button:has-text("登录")')
			user_name_span = page.locator('span[class="user-name"]')
			captcha_div = page.locator('div[class="yidun_modal__wrap"]')
			# 优先直填
			if await user_login_btn.is_visible():
				await user_login_btn.click()
				await asyncio.sleep(3)
				await phone_login_mobile_number_input.type(phone)
				start_time = int(time.time())
				# 使用选择器定位并点击 "发送验证码" 按钮
				await verify_code_btn.click()

				await asyncio.sleep(2)
				if await captcha_div.count() > 0:
					logger.warning(f"{phone} 出现验证码休息一会儿再请求")
					await asyncio.sleep(120)
					continue
					# input("请处理完验证码后按回车继续...")
				# # 登陆
				code = ""
				deadline = start_time + 60

				while time.time() < deadline:
					print(f"SELECT * FROM recv_sms WHERE phone_num = {phone} AND recv_time >= {start_time} AND recv_time <= {deadline}")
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
					return
				# code = input("请输入验证码:\n")
				await verify_code_input.type(code)
				await login_btn.click()
				await asyncio.sleep(3)
				if "登录" not in await user_name_span.inner_text():
					logger.success(f"{phone} 登录成功")
					cookies = await page.context.cookies()
					for cookie in cookies:
						if cookie["name"] == "kimi-auth":
							save_cookie(cookie)
					return
				else:
					logger.error(f"{phone} 登录失败，准备重试")
					return
			# await asyncio.sleep(1000000000)
		except Exception as e:
			print(e)
			await page.close()


async def main():
	donot_login_list = ["15300213491"]

	# status_list = common_redis4.hgetall("ai:deepseek:cookies:status")
	# print(status_list)
	# for phone, status in status_list.items():
	# 	if status == "1":
	# 		logger.error(f"{phone} 当前已掉线 重新登录")
	# 		await login(phone)
	#
	# await login("18513147388")
	for phone in online_phone_list:
		if phone in donot_login_list:
			continue
		await login(phone)


if __name__ == '__main__':
	asyncio.run(main())
