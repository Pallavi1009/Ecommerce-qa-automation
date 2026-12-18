def test_get_all_brands_list(playwright, base_url):

    # Create an API request context
    api_context = playwright.request.new_context()

    # Send GET request to the Brands API
    response = api_context.get(
        f"{base_url}/api/brandsList"
    )

    # Verify HTTP status code
    assert response.status == 200

    # Convert response into JSON
    response_data = response.json()

    # Verify API response code
    assert response_data["responseCode"] == 200

    # Verify brands are present
    assert "brands" in response_data

    # Get the brands list
    brands = response_data["brands"]

    # Verify the list is not empty
    assert len(brands) > 0

    # Close API request context
    api_context.dispose()


def test_brands_have_valid_names(playwright, base_url):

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

    # Verify brands list is not empty
    assert len(brands) > 0

    # Check every brand
    for brand in brands:

        # Verify brand field exists
        assert "brand" in brand

        # Verify brand name is not empty
        assert brand["brand"].strip() != ""

    # Close API request context
    api_context.dispose()

