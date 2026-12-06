
import pytest
from playwright.sync_api import expect

BASE_URL = "https://www.saucedemo.com/"


def test_login_fields_visible(page):
    page.goto(BASE_URL)

    expect(page.locator("#user-name")).to_be_visible()
    expect(page.locator("#password")).to_be_visible()
    expect(page.locator("#login-button")).to_be_visible()


def test_successful_login(page):
    page.goto(BASE_URL)

    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()

    expect(page).to_have_url(BASE_URL + "inventory.html")
    expect(page.locator(".inventory_list")).to_be_visible()


def test_add_product_to_cart(page):
    page.goto(BASE_URL)

    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()

    page.locator("#add-to-cart-sauce-labs-backpack").click()

    expect(page.locator(".shopping_cart_badge")).to_have_text("1")


def test_product_in_cart(page):
    page.goto(BASE_URL)

    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()

    page.locator("#add-to-cart-sauce-labs-backpack").click()
    page.locator(".shopping_cart_link").click()

    expect(page.locator(".cart_item")).to_be_visible()
    expect(page.locator(".inventory_item_name")).to_have_text(
        "Sauce Labs Backpack"
    )


def test_invalid_password(page):
    page.goto(BASE_URL)

    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("wrong_password")
    page.locator("#login-button").click()

    expect(page.locator("[data-test='error']")).to_be_visible()
