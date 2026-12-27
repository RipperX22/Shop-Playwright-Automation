
from playwright.sync_api import Page, expect


def test_screenshot_capture(page: Page):
    page.goto("https://example.com")

    # 실제 페이지 제목 확인
    expect(page).to_have_title("Example Domain")

    # 정상 실행 화면 저장
    page.screenshot(
        path="screenshots/screenshot_test.png",
        full_page=True
    )

