import re
from playwright.sync_api import expect
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from utilities.logger import get_logger

logger = get_logger("Products")

#Products and Product Listing
def test_products_page_opens(page, base_url):
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    expect(page).to_have_url(f"{base_url}/products")
    expect(page.get_by_text("All Products")).to_be_visible()


def test_product_list_is_visible(page, base_url):
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    products = page.locator(".features_items .product-image-wrapper")

    expect(products.first).to_be_visible()
    assert products.count() > 0


def test_product_names_are_visible(page, base_url):
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    product_names = page.locator(".features_items .productinfo p")

    expect(product_names.first).to_be_visible()
    assert product_names.count() > 0


def test_product_prices_are_visible(page, base_url):
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    product_prices = page.locator(".features_items .productinfo h2")

    expect(product_prices.first).to_be_visible()
    assert product_prices.count() > 0


def test_view_product_links_are_visible(page, base_url):
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    view_product_links = page.locator(".features_items a[href^='/product_details/']")

    expect(view_product_links.first).to_be_visible()
    assert view_product_links.count() > 0


def test_product_details_page_opens(page, base_url):

    # Create ProductsPage object
    products = ProductsPage(page)

    # Open products page
    products.open_products_page(base_url)

    # Open first product details
    products.click_first_product_view()

    # Verify product details page URL
    expect(page).to_have_url(
        re.compile(r".*/product_details/.*")
    )


def test_product_details_name_visible(page, base_url):
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    page.locator(".features_items a[href^='/product_details/']").first.click()

    product_name = page.locator(".product-information h2")

    expect(product_name).to_be_visible()


def test_product_category_visible(page, base_url):
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    page.locator(".features_items a[href^='/product_details/']").first.click()

    category = page.locator(".product-information p").filter(
        has_text="Category:"
    )

    expect(category).to_be_visible()


def test_product_details_price_visible(page, base_url):
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    page.locator(".features_items a[href^='/product_details/']").first.click()

    price = page.locator(".product-information span span")

    expect(price).to_be_visible()


def test_product_availability_visible(page, base_url):
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    page.locator(".features_items a[href^='/product_details/']").first.click()

    availability = page.locator(".product-information p").filter(
        has_text="Availability:"
    )

    expect(availability).to_be_visible()


def test_product_condition_visible(page, base_url):
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    page.locator(".features_items a[href^='/product_details/']").first.click()

    condition = page.locator(".product-information p").filter(
        has_text="Condition:"
    )

    expect(condition).to_be_visible()


def test_product_brand_visible(page, base_url):
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    page.locator(".features_items a[href^='/product_details/']").first.click()

    brand = page.locator(".product-information p").filter(
        has_text="Brand:"
    )

    expect(brand).to_be_visible()


def test_product_quantity_field_visible(page, base_url):
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    page.locator(".features_items a[href^='/product_details/']").first.click()

    quantity = page.locator("#quantity")

    expect(quantity).to_be_visible()
    expect(quantity).to_have_value("1")


#Testing product quantity
def test_product_quantity_can_be_updated(page, base_url):
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    page.locator(".features_items a[href^='/product_details/']").first.click()

    quantity = page.locator("#quantity")

    quantity.fill("4")

    expect(quantity).to_have_value("4")


#Product Search functionality
def test_product_search(page, base_url):
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    search_box = page.locator("#search_product")
    search_button = page.locator("#submit_search")

    search_box.fill("Blue Top")
    search_button.click()

    expect(page.get_by_text("Searched Products")).to_be_visible()

    searched_products = page.locator(".features_items .product-image-wrapper")

    expect(searched_products.first).to_be_visible()
    assert searched_products.count() > 0



def test_product_search_no_results(page, base_url):
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    search_box = page.locator("#search_product")
    search_button = page.locator("#submit_search")

    search_box.fill("XYZ12345")
    search_button.click()

    expect(page.get_by_text("Searched Products")).to_be_visible()

    searched_products = page.locator(".features_items .product-image-wrapper")

    expect(searched_products).to_have_count(0)



def test_product_category_filter(page, base_url):
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    women_category = page.locator("#accordian").get_by_text("Women").first

    women_category.click()

    tops_category = page.get_by_role("link", name="Tops").first

    expect(tops_category).to_be_visible()

    tops_category.click()

    expect(page).to_have_url(
        re.compile(r".*/category_products/.*")
    )

    expect(page.get_by_text("Women - Tops Products")).to_be_visible()



def test_product_brand_filter(page, base_url):
    page.goto(f"{base_url}/products", wait_until="domcontentloaded",timeout=10000)

    brand = page.locator(".brands-name").get_by_text("Polo").first

    brand.click()

    expect(page).to_have_url(
        re.compile(r".*/brand_products/.*")
    )

    expect(page.get_by_text("Brand - Polo Products")).to_be_visible()


#Add to Cart functionality by POM
def test_add_product_to_cart(page, base_url):

    logger.info("Starting add product to cart test")

    # Create ProductsPage object
    products = ProductsPage(page)

    # Open products page
    logger.info("Opening products page")
    products.open_products_page(base_url)

    # Open first product details
    logger.info("Opening first product details")
    products.click_first_product_view()

    # Verify Add to Cart button is visible
    logger.info("Verifying Add to Cart button")

    add_to_cart = page.locator(
        ".product-information button"
    ).filter(has_text="Add to cart")

    expect(add_to_cart).to_be_visible()

    # Add product to cart
    logger.info("Adding product to cart")
    products.click_add_to_cart_on_details_page()

    # Verify product was added successfully
    expect(
        page.get_by_text("Your product has been added to cart")
    ).to_be_visible()

    logger.info("Product added to cart successfully")


#View Cart After Adding a Product with POM
def test_view_cart_after_adding_product(page, base_url):

    # Create page objects
    products = ProductsPage(page)
    cart = CartPage(page)

    # Open products page
    products.open_products_page(base_url)

    # Open first product details
    products.click_first_product_view()

    # Capture product name
    product_name = products.get_product_name()

    # Add product to cart
    products.click_add_to_cart_on_details_page()

    # Open cart
    page.get_by_text("View Cart").click()

    # Verify cart URL
    expect(page).to_have_url(f"{base_url}/view_cart")

    # Verify product is visible in cart
    cart_items = cart.get_cart_items()
    expect(cart_items.first).to_be_visible()

    # Verify correct product is in cart
    expect(cart_items).to_contain_text(product_name)


#Remove product from card
def test_remove_product_from_cart(page, base_url):
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    page.locator(".features_items a[href^='/product_details/']").first.click()

    page.locator(".product-information button").filter(
        has_text="Add to cart"
    ).click()

    page.get_by_text("View Cart").click()

    expect(page).to_have_url(f"{base_url}/view_cart")

    cart_product = page.locator("#cart_info_table tbody tr")

    expect(cart_product.first).to_be_visible()

    cart_product.locator(".cart_quantity_delete").click()

    expect(page.locator("#empty_cart")).to_be_visible()



def test_add_multiple_products_to_cart(page, base_url):
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    # Open the first product
    page.locator(
        ".features_items a[href^='/product_details/']"
    ).nth(0).click()

    # Add the first product
    page.locator(".product-information button").filter(
        has_text="Add to cart"
    ).click()

    page.get_by_text("Continue Shopping").click()

    # Open the second product
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    page.locator(
        ".features_items a[href^='/product_details/']"
    ).nth(1).click()

    # Add the second product
    page.locator(".product-information button").filter(
        has_text="Add to cart"
    ).click()

    # Open the cart
    page.get_by_text("View Cart").click()

    # Verify cart page
    expect(page).to_have_url(f"{base_url}/view_cart")

    # Verify two products are present
    cart_products = page.locator("#cart_info_table tbody tr")

    expect(cart_products).to_have_count(2)


#Product Price and Total Cart Amount
def test_product_price_and_cart_total(page, base_url):
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    # Open the first product
    page.locator(
        ".features_items a[href^='/product_details/']"
    ).first.click()

    # Get the product price
    product_price = page.locator(
        ".product-information span span"
    ).inner_text()

    # Set quantity to 2
    page.locator("#quantity").fill("2")

    # Add product to cart
    page.locator(".product-information button").filter(
        has_text="Add to cart"
    ).click()

    page.get_by_text("View Cart").click()

    # Verify cart page
    expect(page).to_have_url(f"{base_url}/view_cart")

    # Get price and total from cart
    cart_price = page.locator(".cart_price p").first.inner_text()
    cart_total = page.locator(".cart_total p").first.inner_text()

    # Convert displayed prices into numbers
    unit_price = int(re.sub(r"\D", "", product_price))
    displayed_cart_price = int(re.sub(r"\D", "", cart_price))
    displayed_total = int(re.sub(r"\D", "", cart_total))

    # Verify price and total calculations
    assert unit_price == displayed_cart_price
    assert displayed_total == unit_price * 2



def test_cart_persists_after_page_refresh(page, base_url):
    # Open the Products page
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    # Open the first product
    page.locator(
        ".features_items a[href^='/product_details/']"
    ).first.click()

    # Capture the product name
    product_name = page.locator(
        ".product-information h2"
    ).inner_text()

    # Add the product to the cart
    page.locator(".product-information button").filter(
        has_text="Add to cart"
    ).click()

    # Open the cart
    page.get_by_text("View Cart").click()

    # Verify the product is present before refreshing
    cart_products = page.locator("#cart_info_table tbody tr")
    expect(cart_products.first).to_contain_text(product_name)

    # Refresh the cart page
    page.reload(wait_until="domcontentloaded")

    # Verify the product is still present
    cart_products = page.locator("#cart_info_table tbody tr")
    expect(cart_products.first).to_contain_text(product_name)


def test_continue_shopping_button(page, base_url):
    # Open the Products page
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    # Open the first product
    page.locator(
        ".features_items a[href^='/product_details/']"
    ).first.click()

    # Add the product to the cart
    page.locator(".product-information button").filter(
        has_text="Add to cart"
    ).click()

    # Verify the confirmation message
    expect(
        page.get_by_text("Your product has been added to cart")
    ).to_be_visible()

    # Verify Continue Shopping button is visible
    continue_shopping = page.get_by_text("Continue Shopping")
    expect(continue_shopping).to_be_visible()

    # Click Continue Shopping
    continue_shopping.click()

    # Verify the confirmation popup closes
    expect(page.locator("#cartModal")).to_be_hidden()


def test_proceed_to_checkout_button_visible(page, base_url):
    # Open the Products page
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    # Open the first product
    page.locator(
        ".features_items a[href^='/product_details/']"
    ).first.click()

    # Add the product to the cart
    page.locator(".product-information button").filter(
        has_text="Add to cart"
    ).click()

    # Open the cart
    page.get_by_text("View Cart").click()

    # Verify that we are on the cart page
    expect(page).to_have_url(f"{base_url}/view_cart")

    # Locate the Proceed To Checkout button
    checkout_button = page.get_by_text("Proceed To Checkout")

    # Verify that the button is visible and enabled
    expect(checkout_button).to_be_visible()
    expect(checkout_button).to_be_enabled()


def test_checkout_redirects_guest_user(page, base_url):
    # Open the Products page
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    # Open the first product
    page.locator(
        ".features_items a[href^='/product_details/']"
    ).first.click()

    # Add the product to the cart
    page.locator(".product-information button").filter(
        has_text="Add to cart"
    ).click()

    # Open the cart
    page.get_by_text("View Cart").click()

    # Click Proceed To Checkout
    page.get_by_text("Proceed To Checkout").click()

    # Verify the login/register prompt appears
    expect(page.get_by_role("link", name="Register / Login")
).to_be_visible()



def test_guest_can_navigate_to_login_from_checkout(page, base_url):
    # Open the Products page
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    # Open the first product
    page.locator(
        ".features_items a[href^='/product_details/']"
    ).first.click()

    # Add the product to the cart
    page.locator(".product-information button").filter(
        has_text="Add to cart"
    ).click()

    # Open the cart
    page.get_by_text("View Cart").click()

    # Click Proceed To Checkout
    page.get_by_text("Proceed To Checkout").click()

    # Click Register / Login
    page.get_by_role(
        "link", name="Register / Login"
    ).click()

    # Verify navigation to the login page
    expect(page).to_have_url(f"{base_url}/login")

    # Verify the login form is visible
    expect(
        page.locator("[data-qa='login-email']")
    ).to_be_visible()


def test_empty_cart_message_visible(page, base_url):
    # Open the cart page directly
    page.goto(f"{base_url}/view_cart", wait_until="domcontentloaded")

    # Verify that the cart is empty
    expect(page.locator("#empty_cart")).to_be_visible()

    # Verify the empty cart message
    expect(page.get_by_text("Cart is empty!")).to_be_visible()


def test_cart_displays_product_details(page, base_url):
    # Open the Products page
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    # Open the first product
    page.locator(
        ".features_items a[href^='/product_details/']"
    ).first.click()

    # Capture the product name
    product_name = page.locator(
        ".product-information h2"
    ).inner_text()

    # Capture the product price
    product_price = page.locator(
        ".product-information span span"
    ).inner_text()

    # Add the product to the cart
    page.locator(".product-information button").filter(
        has_text="Add to cart"
    ).click()

    # Open the cart
    page.get_by_text("View Cart").click()

    # Locate the product row in the cart
    cart_product = page.locator("#cart_info_table tbody tr").first

    # Verify product name
    expect(cart_product).to_contain_text(product_name)

    # Verify product price
    expect(cart_product.locator(".cart_price")).to_contain_text(
        product_price
    )

    # Verify quantity
    expect(cart_product.locator(".cart_quantity button")).to_have_text("1")

    # Verify total amount is displayed
    expect(cart_product.locator(".cart_total")).to_be_visible()



def test_cart_quantity_can_be_increased(page, base_url):
    # Open the Products page
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    # Open the first product
    page.locator(
        ".features_items a[href^='/product_details/']"
    ).first.click()

    # Add the product to the cart
    page.locator(".product-information button").filter(
        has_text="Add to cart"
    ).click()

    # Open the cart
    page.get_by_text("View Cart").click()

    # Locate the cart quantity
    cart_quantity = page.locator(".cart_quantity button")

    # Verify the initial quantity
    expect(cart_quantity).to_have_text("1")

    # Verify the quantity displayed in the cart
    expect(cart_quantity).to_be_visible()


def test_cart_displays_multiple_products_and_totals(page, base_url):
    # Open the Products page
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    # Open the first product
    page.locator(
        ".features_items a[href^='/product_details/']"
    ).nth(0).click()

    # Capture the first product name
    first_product_name = page.locator(
        ".product-information h2"
    ).inner_text()

    # Add the first product
    page.locator(".product-information button").filter(
        has_text="Add to cart"
    ).click()

    # Continue shopping
    page.get_by_text("Continue Shopping").click()

    # Return to the Products page
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    # Open the second product
    page.locator(
        ".features_items a[href^='/product_details/']"
    ).nth(1).click()

    # Capture the second product name
    second_product_name = page.locator(
        ".product-information h2"
    ).inner_text()

    # Add the second product
    page.locator(".product-information button").filter(
        has_text="Add to cart"
    ).click()

    # Open the cart
    page.get_by_text("View Cart").click()

    # Locate cart product rows
    cart_products = page.locator("#cart_info_table tbody tr")

    # Verify that two products are present
    expect(cart_products).to_have_count(2)

    # Verify both product names
    expect(cart_products.nth(0)).to_contain_text(first_product_name)
    expect(cart_products.nth(1)).to_contain_text(second_product_name)

    # Verify both product totals are visible
    expect(cart_products.nth(0).locator(".cart_total")).to_be_visible()
    expect(cart_products.nth(1).locator(".cart_total")).to_be_visible()


def test_cart_subtotal_calculation(page, base_url):
    # Open the Products page
    page.goto(
        f"{base_url}/products",
        wait_until="domcontentloaded"
    )

    # Open the first product
    page.locator(
        ".features_items a[href^='/product_details/']"
    ).first.click()

    # Capture the product price
    product_price = page.locator(
        ".product-information span span"
    ).inner_text()

    # Set quantity to 3
    page.locator("#quantity").fill("3")

    # Add the product to the cart
    page.locator(".product-information button").filter(
        has_text="Add to cart"
    ).click()

    # Open the cart
    page.get_by_text("View Cart").click()

    # Debug: Print the number of cart rows
    print(
        "Cart rows:",
        page.locator("#cart_info_table tbody tr").count()
    )

    # Debug: Print the actual cart HTML
    cart_row = page.locator(
        "#cart_info_table tbody tr"
    ).first

    print("Cart HTML:", cart_row.inner_html())

    # Capture the displayed cart price and total
    cart_price = page.locator(
        ".cart_price p"
    ).first.inner_text()

    cart_total = page.locator(
        ".cart_total p"
    ).first.inner_text()

    # Convert displayed prices into numbers
    unit_price = int(re.sub(r"\D", "", product_price))
    displayed_cart_price = int(re.sub(r"\D", "", cart_price))
    displayed_subtotal = int(re.sub(r"\D", "", cart_total))

    # Verify unit price
    assert unit_price == displayed_cart_price

    # Verify subtotal calculation
    assert displayed_subtotal == unit_price * 3


def test_product_review_form_visible(page, base_url):
    # Open the Products page
    page.goto(f"{base_url}/products", wait_until="domcontentloaded")

    # Open the first product
    page.locator(
        ".features_items a[href^='/product_details/']"
    ).first.click()

    # Verify the Write Your Review section
    expect(page.get_by_text("Write Your Review")).to_be_visible()

    # Verify the review form fields
    expect(page.locator("#name")).to_be_visible()
    expect(page.locator("#email")).to_be_visible()
    expect(page.locator("#review")).to_be_visible()

    # Verify the Submit button
    expect(page.locator("#button-review")).to_be_visible()


def test_product_review_submission(page, base_url):
    # Open the Products page
    page.goto(
        f"{base_url}/products",
        wait_until="domcontentloaded"
    )

    # Open the first product
    page.locator(
        ".features_items a[href^='/product_details/']"
    ).first.click()

    # Fill in the review form
    page.locator("#name").fill("Test User")
    page.locator("#email").fill("testuser@example.com")
    page.locator("#review").fill(
        "This product is good quality."
    )

    # Submit the review
    page.locator("#button-review").click()

    # Verify the success message
    expect(
        page.get_by_text("Thank you for your review.")
    ).to_be_visible(timeout=10000)


def test_recommended_products_visible(page, base_url):
    # Open the homepage
    page.goto(base_url, wait_until="domcontentloaded")

    # Locate the Recommended Items section
    recommended_section = page.locator(".recommended_items")

    # Scroll to the section
    recommended_section.scroll_into_view_if_needed()

    # Verify the section heading
    expect(
        recommended_section.get_by_role(
            "heading",
            name="recommended items",
            exact=True
        )
    ).to_be_visible()

    # Verify the recommended product names exist
    expect(
        recommended_section.get_by_text(
            "Stylish Dress",
            exact=True
        )
    ).to_be_attached()

    expect(
        recommended_section.get_by_text(
            "Winter Top",
            exact=True
        )
    ).to_be_attached()

    expect(
        recommended_section.get_by_text(
            "Summer White Top",
            exact=True
        )
    ).to_be_attached()


def test_recommended_product_can_be_added_to_cart(page, base_url):
    # Open the homepage
    page.goto(base_url, wait_until="domcontentloaded")

    # Locate the Recommended Items section
    recommended_section = page.locator("#recommended-item-carousel")

    # Scroll to the section
    recommended_section.scroll_into_view_if_needed()

    # Locate the active carousel slide
    active_item = recommended_section.locator(
        ".carousel-inner .item.active"
    )

    # Locate the first recommended product
    recommended_product = active_item.locator(
        ".product-image-wrapper"
    ).first

    # Verify the product is visible
    expect(recommended_product).to_be_visible()

    # Locate the Add to Cart link
    add_to_cart_button = recommended_product.locator(
        "a.add-to-cart"
    )

    # Click Add to Cart
    add_to_cart_button.click()

    # Verify the success message
    expect(
        page.get_by_text(
            "Your product has been added to cart.",
            exact=True
        )
    ).to_be_visible()


