
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

from test_data.users import VALID_USER
from utils.config import LOGIN_URL, INVENTORY_URL


def login_to_shop(page):
    """공통 로그인 기능"""

    login = LoginPage(page)
    login.open(LOGIN_URL)

    login.login(
        VALID_USER["username"],
        VALID_USER["password"]
    )

    expect(page).to_have_url(INVENTORY_URL)


def test_product_list_display(page: Page):
    """TC_PRODUCT_001: 상품 목록 확인"""

    login_to_shop(page)

    inventory = InventoryPage(page)

    expect(inventory.inventory_items).to_have_count(6)

    assert inventory.get_product_count() == 6

    assert "Sauce Labs Backpack" in (
        inventory.get_product_names()
    )


def test_product_price_check(page: Page):
    """TC_PRODUCT_002: 상품 가격 확인"""

    login_to_shop(page)

    inventory = InventoryPage(page)

    price = inventory.get_product_price(
        "Sauce Labs Backpack"
    )

    assert price == "$29.99"



def test_add_product_to_cart(page: Page):
    """TC_CART_001: 상품 장바구니 추가"""

    login_to_shop(page)

    inventory = InventoryPage(page)

    inventory.add_product_to_cart(
        "sauce-labs-backpack"
    )

    # 장바구니 수량 확인
    expect(inventory.cart_badge).to_have_text("1")

    # 장바구니 이동
    inventory.open_cart()

    cart = CartPage(page)

    # 장바구니에 상품이 1개 있는지 확인
    expect(cart.cart_items).to_have_count(1)

    # 정확한 상품명 확인
    expect(
        cart.product_names
    ).to_have_text("Sauce Labs Backpack")



def test_remove_product_from_cart(page: Page):
    """TC_CART_002: 장바구니 상품 삭제"""

    login_to_shop(page)

    inventory = InventoryPage(page)

    inventory.add_product_to_cart(
        "sauce-labs-backpack"
    )

    inventory.open_cart()

    cart = CartPage(page)

    expect(cart.cart_items).to_have_count(1)

    cart.remove_product("sauce-labs-backpack")

    expect(cart.cart_items).to_have_count(0)

def test_product_sort_name_ascending(page: Page):
    """TC_PRODUCT_003: 상품명 오름차순 정렬"""

    login_to_shop(page)

    inventory = InventoryPage(page)

    inventory.sort_products("az")

    product_names = inventory.get_sorted_product_names()

    assert product_names == sorted(product_names)


def test_product_sort_price_ascending(page: Page):
    """TC_PRODUCT_004: 가격 오름차순 정렬"""

    login_to_shop(page)

    inventory = InventoryPage(page)

    inventory.sort_products("lohi")

    prices = inventory.get_sorted_product_prices()

    assert prices == sorted(prices)

    assert prices[0] == 7.99
    assert prices[-1] == 49.99
