import time

from playwright.sync_api import sync_playwright
import pdb
with sync_playwright() as p:
    # 启动浏览器（注意需要 headless=False 以便看到窗口）
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    # 设置视口大小为 1680x819
    page.set_viewport_size({'width': 1680, 'height': 819})

    # 获取底层的 CDP 会话
    session = context.new_cdp_session(page)

    # 获取当前浏览器窗口 ID
    window_info = session.send("Browser.getWindowForTarget")
    window_id = window_info["windowId"]

    # 设置窗口的位置和大小 (左上角位置: x=0, y=0)
    session.send("Browser.setWindowBounds", {
        "windowId": window_id,
        "bounds": {"left": 0, "top": 0, "width": 1680, "height": 819}
    })
    page.goto("https://www.kimi.com/")
    time.sleep(2)
    # input()
    page.wait_for_selector('div[class="user-info"]')
    page.click('div[class="user-info"]')
    page.fill('input[class="phone-login-mobile-number"]', "18340920742")
    # 使用选择器定位并点击 "发送验证码" 按钮
    page.click('button:has-text("发送验证码")')
    check_code = input("请输入验证码...")
    page.fill('input[placeholder="请输入验证码"]', check_code)
    page.click('button:has-text("登录")')
    time.sleep(5)
    cookies = page.context.cookies()
    for cookie in cookies:
        print(cookie)
    # pdb.set_trace()
    # # 获取当前页面的 cookies
    #

    # 输出 cookies
    # for cookie in cookies:
    #     print(cookie)
    # # 填写搜索框并提交
    # page.fill('input[class="q"]', 'Playwright Python')
    # page.press('input[name="q"]', 'Enter')
    #
    # # 等待搜索结果加载
    # page.wait_for_selector('h3')
    #
    # # 获取并打印搜索结果标题
    # titles = page.locator('h3').all_text_contents()
    # print(titles)
    #
    # browser.close()