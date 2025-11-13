from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    # 启动浏览器
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    # 访问一个包含 JavaScript 函数的页面
    page.goto('https://example.com')

    # 假设页面中有一个 calculateSum 函数
    result = page.evaluate('() => calculateSum(10, 20)')

    print('Sum Result:', result)

    browser.close()