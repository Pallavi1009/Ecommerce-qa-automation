
class CartPage:

    def __init__(self, page):
        self.page = page

    # Open cart page
    def open_cart(self, base_url):
        self.page.goto(f"{base_url}/view_cart")

    # Get all cart items
    def get_cart_items(self):
        return self.page.locator("#cart_info_table tbody tr")

    # Get product names
    def get_product_names(self):
        return self.page.locator(".cart_description h4 a")

    # Get product prices
    def get_product_prices(self):
        return self.page.locator(".cart_price p")

    # Get product quantities
    def get_product_quantities(self):
        return self.page.locator(".cart_quantity button")

    # Get product totals
    def get_product_totals(self):
        return self.page.locator(".cart_total_price")

    # Remove first product
    def remove_first_product(self):
        self.page.locator(".cart_quantity_delete").first.click()
