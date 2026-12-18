def test_login_with_invalid_credentials(playwright, base_url):

    api_context = playwright.request.new_context()

    response = api_context.post(
        f"{base_url}/api/verifyLogin",
        form={
            "email": "invaliduser123456@example.com",
            "password": "WrongPassword123"
        }
    )

    assert response.status == 200

    response_data = response.json()

    assert response_data["responseCode"] == 404
    assert response_data["message"] == "User not found!"

    api_context.dispose()


def test_login_with_missing_password(playwright, base_url):

    api_context = playwright.request.new_context()

    response = api_context.post(
        f"{base_url}/api/verifyLogin",
        form={
            "email": "testuser@example.com"
        }
    )

    assert response.status == 200

    response_data = response.json()

    assert response_data["responseCode"] == 400

    api_context.dispose()


def test_login_with_missing_email(playwright, base_url):

    api_context = playwright.request.new_context()

    response = api_context.post(
        f"{base_url}/api/verifyLogin",
        form={
            "password": "WrongPassword123"
        }
    )

    assert response.status == 200

    response_data = response.json()

    assert response_data["responseCode"] == 400

    api_context.dispose()


def test_login_with_invalid_email_format(playwright, base_url):

    api_context = playwright.request.new_context()

    response = api_context.post(
        f"{base_url}/api/verifyLogin",
        form={
            "email": "invalid-email",
            "password": "WrongPassword123"
        }
    )

    assert response.status == 200

    response_data = response.json()

    assert response_data["responseCode"] == 404

    api_context.dispose()


def test_login_with_incorrect_password(playwright, base_url):

    api_context = playwright.request.new_context()

    response = api_context.post(
        f"{base_url}/api/verifyLogin",
        form={
            "email": "validuser@example.com",
            "password": "IncorrectPassword123"
        }
    )

    assert response.status == 200

    response_data = response.json()

    assert response_data["responseCode"] == 404
    assert response_data["message"] == "User not found!"

    api_context.dispose()


def test_login_with_empty_credentials(playwright, base_url):

    api_context = playwright.request.new_context()

    response = api_context.post(
        f"{base_url}/api/verifyLogin",
        form={
            "email": "",
            "password": ""
        }
    )

    assert response.status == 200

    response_data = response.json()

    assert response_data["responseCode"] == 400

    api_context.dispose()


def test_login_with_valid_credentials(playwright, base_url):

    api_context = playwright.request.new_context()

    response = api_context.post(
        f"{base_url}/api/verifyLogin",
        form={
            "email": "YOUR_REGISTERED_EMAIL",
            "password": "YOUR_REGISTERED_PASSWORD"
        }
    )

    assert response.status == 200

    response_data = response.json()

    assert response_data["responseCode"] == 200
    assert response_data["message"] == "User exists!"

    api_context.dispose()


def test_login_api_get_method(playwright, base_url):

    api_context = playwright.request.new_context()

    response = api_context.get(
        f"{base_url}/api/verifyLogin"
    )

    assert response.status == 200

    response_data = response.json()

    assert response_data["responseCode"] == 405

    api_context.dispose()


def test_login_api_returns_message(playwright, base_url):

    api_context = playwright.request.new_context()

    response = api_context.post(
        f"{base_url}/api/verifyLogin",
        form={
            "email": "invaliduser123456@example.com",
            "password": "WrongPassword123"
        }
    )

    assert response.status == 200

    response_data = response.json()

    assert "message" in response_data
    assert response_data["message"] != ""

    api_context.dispose()



# API Test 26: Verify login API returns JSON content

def test_login_api_returns_json(playwright, base_url):

    api_context = playwright.request.new_context()

    response = api_context.post(
        f"{base_url}/api/verifyLogin",
        form={
            "email": "invaliduser123456@example.com",
            "password": "WrongPassword123"
        }
    )

    assert response.status == 200

    content_type = response.headers["content-type"]

    assert "application/json" in content_type

    response_data = response.json()

    assert isinstance(response_data, dict)

    api_context.dispose()


def test_login_api_delete_method(playwright, base_url):

    api_context = playwright.request.new_context()

    response = api_context.delete(
        f"{base_url}/api/verifyLogin"
    )

    assert response.status == 200

    response_data = response.json()

    assert response_data["responseCode"] == 405

    api_context.dispose()


def test_login_api_message_is_not_empty(playwright, base_url):

    api_context = playwright.request.new_context()

    response = api_context.post(
        f"{base_url}/api/verifyLogin",
        form={
            "email": "invaliduser123456@example.com",
            "password": "WrongPassword123"
        }
    )

    assert response.status == 200

    response_data = response.json()

    assert "message" in response_data
    assert isinstance(response_data["message"], str)
    assert response_data["message"].strip() != ""

    api_context.dispose()

