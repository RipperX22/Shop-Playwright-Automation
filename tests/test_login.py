
import pytest
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from test_data.users import VALID_USER, INVALID_USER
from utils.config import LOGIN_URL, INVENTORY_URL


def test_login_page_display(page: Page):
    """TC_LOGIN_001: 로그인 화면 확인"""

    login_page = LoginPage(page)

    login_page.open(LOGIN_URL)

    expect(page).to_have_title("Swag Labs")
    expect(login_page.username).to_be_visible()
    expect(login_page.password).to_be_visible()
    expect(login_page.login_button).to_be_visible()


def test_login_success(page: Page):
    """TC_LOGIN_002: 정상 로그인"""

    login_page = LoginPage(page)

    login_page.open(LOGIN_URL)
    login_page.login(
        VALID_USER["username"],
        VALID_USER["password"]
    )

    expect(page).to_have_url(INVENTORY_URL)
    expect(page.locator(".inventory_list")).to_be_visible()


def test_login_failure(page: Page):
    """TC_LOGIN_003: 비정상 로그인"""

    login_page = LoginPage(page)

    login_page.open(LOGIN_URL)
    login_page.login(
        INVALID_USER["username"],
        INVALID_USER["password"]
    )

    expect(login_page.error_message).to_be_visible()

    expect(login_page.error_message).to_contain_text(
        "Username and password do not match"
    )
