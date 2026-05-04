import pytest
from pages.login_page import LoginPage
import os

def take_screenshot(driver, name):
    path = f"screenshots/{name}.png"
    driver.save_screenshot(path)


def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    assert login_page.is_login_successful()


def test_invalid_login(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("wrong_user", "wrong_pass")

    try:
        error = login_page.get_error_message()
        assert "Username and password do not match" in error
    except Exception:
        take_screenshot(driver, "invalid_login_failure")
        raise