
class ProductsPage:

    def __init__(self, page):
        self.page = page

    # Open products page
    def open_products_page(self, base_url):
        self.page.goto(
            f"{base_url}/products",
            wait_until="domcontentloaded"
        )

    # Search products
    def search_product(self, product_name):
        self.page.locator("#search_product").fill(product_name)

    def click_search(self):
        self.page.locator("#submit_search").click()

    def get_search_results(self):
        return self.page.locator(".features_items")

    # Open first product details
    def click_first_product_view(self):
        self.page.locator(
            ".features_items a[href^='/product_details/']"
        ).first.click()

    # Get product name from details page
    def get_product_name(self):
        return self.page.locator(
            ".product-information h2"
        ).inner_text()

    # Add product from details page
    def click_add_to_cart_on_details_page(self):
        add_to_cart = self.page.locator(
            ".product-information button"
        ).filter(has_text="Add to cart")

        add_to_cart.click()

    # Add first product from listing
    def add_product_to_cart(self):
        self.page.locator(
            ".features_items .productinfo a.add-to-cart"
        ).first.click()

    # Open cart
    def open_cart(self):
        self.page.locator("a[href='/view_cart']").click()
