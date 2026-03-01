import time

import pytest
from pages.LoginPage import LoginPage
from pages.Dashbord import DashboardPage

VALID_USERNAME = "poojahepzy0@gmail.com"
VALID_PASSWORD = "Jesus4me#"

INVALID_USERNAME = "abc"
INVALID_PASSWORD = "abc"

@pytest.fixture

def test_validate_username_input(driver):
    login_page = LoginPage(driver)
    assert login_page.is_username_displayed()

def test_validate_password_input(driver):
    login_page = LoginPage(driver)
    assert login_page.is_password_displayed()

def test_validate_submit_button(driver):
    login_page = LoginPage(driver)
    assert login_page.is_submit_button_enabled()

def test_successful_login(driver):
    login_page = LoginPage(driver)
    login_page.login(VALID_USERNAME, VALID_PASSWORD)
    time.sleep(10)
    assert "dashboard" in driver.current_url.lower()

def test_unsuccessful_login(driver):
    login_page = LoginPage(driver)
    login_page.login(INVALID_USERNAME, INVALID_PASSWORD)
    assert '*Incorrect email!' in login_page.get_error_message()

def test_logout(driver):
    login_page = LoginPage(driver)
    login_page.login(VALID_USERNAME, VALID_PASSWORD)
    time.sleep(20)
    dashboard = DashboardPage(driver)
    dashboard.close_popup()
    dashboard.logout()
    time.sleep(10)
    assert "login" in driver.current_url.lower()