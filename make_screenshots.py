
from pathlib import Path
from playwright.sync_api import sync_playwright

output = Path("screenshots")
output.mkdir(exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1366, "height": 768})

    # Страница авторизации
    page.goto("https://www.saucedemo.com/")
    page.screenshot(path="screenshots/01_login.png", full_page=True)

    # Вход в систему
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()
    page.wait_for_url("**/inventory.html")

    page.screenshot(path="screenshots/02_inventory.png", full_page=True)

    # Добавление товара и переход в корзину
    page.locator("#add-to-cart-sauce-labs-backpack").click()
    page.locator(".shopping_cart_link").click()

    page.screenshot(path="screenshots/03_cart.png", full_page=True)

    browser.close()
