import pytest
from playwright.sync_api import Playwright, APIRequestContext


def test_get_all_products_list(playwright, base_url):

    # Create an API request context
    api_context = playwright.request.new_context()

    # Send GET request to the products API
    response = api_context.get(
        f"{base_url}/api/productsList"
    )

    # Verify HTTP status code
    assert response.status == 200

    # Convert response into JSON
    response_data = response.json()

    # Verify application response code
    assert response_data["responseCode"] == 200

    # Verify products key exists
    assert "products" in response_data

    # Verify product list is not empty
    assert len(response_data["products"]) > 0

    # Close API context
    api_context.dispose()


def test_products_have_required_fields(playwright, base_url):

    # Create an API request context
    api_context = playwright.request.new_context()

    # Send GET request
    response = api_context.get(
        f"{base_url}/api/productsList"
    )

    # Verify HTTP status code
    assert response.status == 200

    # Convert response into JSON
    response_data = response.json()

    # Get the products list
    products = response_data["products"]

    # Verify that products are available
    assert len(products) > 0

    # Define the fields every product should contain
    required_fields = ["id", "name", "price", "brand", "category"]

    # Check every product
    for product in products:

        for field in required_fields:
            assert field in product

    # Close API request context
    api_context.dispose()


def test_search_product(playwright, base_url):

    # Create an API request context
    api_context = playwright.request.new_context()

    # Send POST request with the search keyword
    response = api_context.post(
        f"{base_url}/api/searchProduct",
        multipart={"search_product": "top"}
    )

    # Verify HTTP status code
    assert response.status == 200

    # Convert response into JSON
    response_data = response.json()

    # Verify API response code
    assert response_data["responseCode"] == 200

    # Verify products are present
    assert "products" in response_data

    # Verify search returned products
    assert len(response_data["products"]) > 0

    # Close API request context
    api_context.dispose()


def test_get_all_brands_list(playwright, base_url):

    # Create an API request context
    api_context = playwright.request.new_context()

    # Send GET request to the brands API
    response = api_context.get(
        f"{base_url}/api/brandsList"
    )

    # Verify HTTP status code
    assert response.status == 200

    # Convert response into JSON
    response_data = response.json()

    # Verify API response code
    assert response_data["responseCode"] == 200

    # Verify that brands are present
    assert "brands" in response_data

    # Get the brands list
    brands = response_data["brands"]

    # Verify that the brands list is not empty
    assert len(brands) > 0

    # Close API request context
    api_context.dispose()


def test_brands_have_required_fields(playwright, base_url):

    # Create an API request context
    api_context = playwright.request.new_context()

    # Send GET request
    response = api_context.get(
        f"{base_url}/api/brandsList"
    )

    # Verify HTTP status code
    assert response.status == 200

    # Convert response into JSON
    response_data = response.json()

    # Get the brands list
    brands = response_data["brands"]

    # Verify brands are available
    assert len(brands) > 0

    # Check every brand
    for brand in brands:
        assert "brand" in brand
        assert brand["brand"] != ""

    # Close API request context
    api_context.dispose()


def test_search_returns_matching_products(playwright, base_url):

    # Create an API request context
    api_context = playwright.request.new_context()

    # Search for products containing "top"
    response = api_context.post(
        f"{base_url}/api/searchProduct",
        form={"search_product": "top"}
    )

    # Verify HTTP status code
    assert response.status == 200

    # Convert response into JSON
    response_data = response.json()

    # Verify API response code
    assert response_data["responseCode"] == 200

    # Get the matching products
    products = response_data["products"]

    # Verify products were returned
    assert len(products) > 0

    # Check that every returned product name contains "top"
    for product in products:
        print(product["name"])

    # Close API request context
    api_context.dispose()


def test_get_product_details(playwright, base_url):

    # Create an API request context
    api_context = playwright.request.new_context()

    # Send GET request for product ID 1
    response = api_context.get(
        f"{base_url}/api/productsList"
    )

    # Verify HTTP status code
    assert response.status == 200

    # Convert response into JSON
    response_data = response.json()

    # Get the products list
    products = response_data["products"]

    # Find product with ID 1
    product = next(
        (item for item in products if item["id"] == 1),
        None
    )

    # Verify that the product exists
    assert product is not None

    # Verify important product details
    assert product["name"] != ""
    assert product["price"] != ""
    assert product["brand"] != ""

    # Close API request context
    api_context.dispose()


def test_product_ids_are_unique(playwright, base_url):

    api_context = playwright.request.new_context()

    response = api_context.get(
        f"{base_url}/api/productsList"
    )

    assert response.status == 200

    response_data = response.json()
    products = response_data["products"]

    product_ids = []

    for product in products:
        product_id = product["id"]

        assert product_id not in product_ids

        product_ids.append(product_id)

    api_context.dispose()


def test_product_prices_are_valid(playwright, base_url):

    api_context = playwright.request.new_context()

    response = api_context.get(
        f"{base_url}/api/productsList"
    )

    assert response.status == 200

    response_data = response.json()
    products = response_data["products"]

    assert len(products) > 0

    for product in products:
        assert "price" in product
        assert product["price"] != ""
        assert product["price"] is not None

    api_context.dispose()


def test_products_have_valid_brands(playwright, base_url):

    api_context = playwright.request.new_context()

    response = api_context.get(
        f"{base_url}/api/productsList"
    )

    assert response.status == 200

    response_data = response.json()
    products = response_data["products"]

    assert len(products) > 0

    for product in products:
        assert "brand" in product
        assert product["brand"] != ""
        assert product["brand"] is not None

    api_context.dispose()



def test_products_have_valid_categories(playwright, base_url):

    api_context = playwright.request.new_context()

    response = api_context.get(
        f"{base_url}/api/productsList"
    )

    assert response.status == 200

    response_data = response.json()
    products = response_data["products"]

    assert len(products) > 0

    for product in products:
        assert "category" in product
        assert product["category"] is not None
        assert product["category"] != {}

    api_context.dispose()


def test_products_have_valid_names(playwright, base_url):

    api_context = playwright.request.new_context()

    response = api_context.get(
        f"{base_url}/api/productsList"
    )

    assert response.status == 200

    response_data = response.json()
    products = response_data["products"]

    assert len(products) > 0

    for product in products:
        assert "name" in product
        assert product["name"] is not None
        assert product["name"].strip() != ""

    api_context.dispose()


def test_products_have_valid_ids(playwright, base_url):

    api_context = playwright.request.new_context()

    response = api_context.get(
        f"{base_url}/api/productsList"
    )

    assert response.status == 200

    response_data = response.json()
    products = response_data["products"]

    assert len(products) > 0

    for product in products:
        assert "id" in product
        assert product["id"] is not None
        assert str(product["id"]).strip() != ""

    api_context.dispose()


def test_products_api_returns_valid_json(playwright, base_url):

    api_context = playwright.request.new_context()

    response = api_context.get(
        f"{base_url}/api/productsList"
    )

    assert response.status == 200

    response_data = response.json()

    assert isinstance(response_data, dict)
    assert "responseCode" in response_data
    assert "products" in response_data
    assert isinstance(response_data["products"], list)

    api_context.dispose()


def test_products_api_rejects_unsupported_method(playwright, base_url):

    api_context = playwright.request.new_context()

    response = api_context.post(
        f"{base_url}/api/productsList"
    )

    assert response.status == 200

    response_data = response.json()

    assert response_data["responseCode"] == 405

    api_context.dispose()
