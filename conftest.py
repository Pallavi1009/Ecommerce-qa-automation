import pytest
import os


@pytest.fixture(scope="session")
def base_url():
    return "https://automationexercise.com"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    # Take screenshot only when the test fails
    if report.when == "call" and report.failed:

        # Get the Playwright page fixture
        page = item.funcargs.get("page")

        if page:

            # Create screenshot file path
            screenshot_path = os.path.join(
                "screenshots",
                f"{item.name}.png"
            )

            # Capture full-page screenshot
            page.screenshot(
                path=screenshot_path,
                full_page=True
            )