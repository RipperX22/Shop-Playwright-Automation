from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    # 웹사이트 접속
    page.goto("https://example.com")

    # 제목 확인
    print("웹사이트 제목:", page.title())

    # More information 링크 클릭
    page.get_by_role("link", name="More information...").click()

    # 이동한 주소 확인
    print("이동한 주소:", page.url)

    # 결과 검사
    if "iana.org" in page.url:
        print("테스트 결과: PASS")
    else:
        print("테스트 결과: FAIL")

    browser.close()