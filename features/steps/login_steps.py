"""Кроки для сценаріїв входу та кошика (використовують Page Object класи)."""
from behave import given, when, then
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@given('I open the Swag Labs login page')
def open_login_page(context):
    context.login_page = LoginPage(context.driver)
    context.login_page.open()


@given('I am logged in as "{user}" with password "{pwd}"')
def logged_in(context, user, pwd):
    context.login_page = LoginPage(context.driver)
    context.login_page.open()
    context.login_page.do_login(user, pwd)
    context.inventory_page = InventoryPage(context.driver)
    assert context.inventory_page.get_title_text() == "Products"


@when('I enter username "{user}" and password "{pwd}"')
def enter_credentials(context, user, pwd):
    context.login_page.enter_username(user)
    context.login_page.enter_password(pwd)


@when('I click the login button')
def click_login(context):
    context.login_page.click_login()


@when('I add the backpack to the cart')
def add_backpack(context):
    context.inventory_page.add_backpack_to_cart()


@then('I should be redirected to the inventory page')
def verify_redirect(context):
    WebDriverWait(context.driver, 10).until(EC.url_contains("inventory.html"))
    assert "inventory.html" in context.driver.current_url
    assert InventoryPage(context.driver).get_title_text() == "Products"


@then('I should see the error message containing "{text}"')
def verify_error_message(context, text):
    error_text = context.login_page.get_error_text()
    assert text in error_text, f"Очікувано '{text}' у повідомленні, отримано '{error_text}'"


@then('the cart badge should show {count:d}')
def verify_cart_badge(context, count):
    actual = context.inventory_page.get_cart_badge_count()
    assert actual == count, f"Очікувано {count} товар(ів) у кошику, отримано {actual}"
