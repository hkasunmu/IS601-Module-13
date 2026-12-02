
import os
from uuid import uuid4

import pytest
from playwright.sync_api import sync_playwright, expect


BASE_URL = os.getenv(
    "E2E_BASE_URL", "http://localhost:8001"
)


@pytest.fixture
def page():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        yield page

        context.close()
        browser.close()


def register_user(page):
    username = "user_" + uuid4().hex[:8]
    email = username + "@example.com"
    password = "SecurePassword123!"

    page.goto(f"{BASE_URL}/register.html")

    page.locator("#username").fill(username)
    page.locator("#email").fill(email)
    page.locator("#password").fill(password)
    page.locator("#confirmPassword").fill(password)

    page.get_by_role(
        "button", name="Register"
    ).click()

    expect(page.locator("#message")).to_contain_text(
        "Registration successful"
    )

    return email, password


def test_successful_registration(page):
    register_user(page)


def test_successful_login(page):
    email, password = register_user(page)

    page.goto(f"{BASE_URL}/login.html")

    page.locator("#email").fill(email)
    page.locator("#password").fill(password)

    page.get_by_role(
        "button", name="Login"
    ).click()

    expect(page.locator("#message")).to_contain_text(
        "Login successful"
    )

    token = page.evaluate(
        "localStorage.getItem('access_token')"
    )

    assert token is not None
    assert len(token.split(".")) == 3


def test_registration_short_password(page):
    page.goto(f"{BASE_URL}/register.html")

    page.locator("#username").fill("testuser")
    page.locator("#email").fill("test@example.com")
    page.locator("#password").fill("abc")
    page.locator("#confirmPassword").fill("abc")

    page.get_by_role(
        "button", name="Register"
    ).click()

    assert page.locator("#password").evaluate(
        "(element) => element.validity.tooShort"
    )

    assert page.locator("#password").evaluate(
        "(element) => element.validationMessage"
    )


def test_login_wrong_password(page):
    email, password = register_user(page)

    page.goto(f"{BASE_URL}/login.html")

    page.locator("#email").fill(email)
    page.locator("#password").fill("WrongPassword123!")

    with page.expect_response(
        lambda response:
        response.url.endswith("/login")
        and response.request.method == "POST"
    ) as response_info:
        page.get_by_role(
            "button", name="Login"
        ).click()

    assert response_info.value.status == 401

    expect(page.locator("#message")).to_contain_text(
        "Invalid email or password"
    )

    assert page.evaluate(
        "localStorage.getItem('access_token')"
    ) is None
