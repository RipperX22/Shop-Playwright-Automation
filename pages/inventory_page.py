
from playwright.sync_api import Page


class InventoryPage:

    def __init__(self, page: Page):
        self.page = page

        self.inventory_items = page.locator(
            ".inventory_item"
        )

        self.product_names = page.locator(
            ".inventory_item_name"
        )

        self.product_prices = page.locator(
            ".inventory_item_price"
        )

        self.cart_badge = page.locator(
            ".shopping_cart_badge"
        )

        self.cart_link = page.locator(
            ".shopping_cart_link"
        )

    def get_product_count(self):
        return self.inventory_items.count()

    def get_product_names(self):
        return self.product_names.all_text_contents()

    def get_product_price(self, product_name):
        product = self.page.locator(
            ".inventory_item"
        ).filter(has_text=product_name)

        return product.locator(
            ".inventory_item_price"
        ).inner_text()

    def add_product_to_cart(self, product_id):
        self.page.locator(
            f'[data-test="add-to-cart-{product_id}"]'
        ).click()

    def open_cart(self):
        self.cart_link.click()

    def get_cart_count(self):
        if self.cart_badge.count() == 0:
            return 0

        return int(self.cart_badge.inner_text())
    
    def sort_products(self, sort_option):
        """상품 정렬"""
        self.page.locator(
            '[data-test="product-sort-container"]'
        ).select_option(sort_option)

    def get_sorted_product_names(self):
        """정렬된 상품명 가져오기"""
        return self.product_names.all_text_contents()

    def get_sorted_product_prices(self):
        """정렬된 상품 가격 가져오기"""
        prices = self.product_prices.all_text_contents()

        return [
            float(price.replace("$", ""))
            for price in prices
        ]

