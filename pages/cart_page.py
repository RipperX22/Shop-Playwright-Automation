
from playwright.sync_api import Page


class CartPage:

    def __init__(self, page: Page):
        self.page = page

        self.cart_items = page.locator(
            ".cart_item"
        )

        self.product_names = self.page.locator(
         ".cart_item .inventory_item_name"
        )

        self.continue_shopping_button = page.locator(
            '[data-test="continue-shopping"]'
        )

    def get_cart_item_count(self):
        return self.cart_items.count()

    def get_product_names(self):
        return self.product_names.all_text_contents()

    def remove_product(self, product_id):
        self.page.locator(
            f'[data-test="remove-{product_id}"]'
        ).click()
