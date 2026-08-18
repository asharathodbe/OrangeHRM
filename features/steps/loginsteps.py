import os
import sys

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from behave import *
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from configuration.config import TestData


@given(u'Launch the browser')
def launch_browser(context):
    if TestData.BROWSER == 'chrome':
        chrome_driver_path = TestData.CHROME_EXECUTABLE_PATH
        if os.path.exists(chrome_driver_path):
            context.driver = webdriver.Chrome(service=ChromeService(executable_path=chrome_driver_path))
        else:
            context.driver = webdriver.Chrome()
    elif TestData.BROWSER == 'firefox':
        firefox_driver_path = TestData.FIREFOX_EXECUTABLE_PATH
        if os.path.exists(firefox_driver_path):
            context.driver = webdriver.Firefox(service=FirefoxService(executable_path=firefox_driver_path))
        else:
            context.driver = webdriver.Firefox()
    else:
        raise ValueError('Browser is not supported')

    context.driver.implicitly_wait(10)


@when(u'Open the https://opensource-demo.orangehrmlive.com/ website')
def open_login_page(context):
    context.driver.get(TestData.URL)


@then(u'The login portal has been opened')
def validate_login_page(context):
    assert context.driver.title == "OrangeHRM"


@then(u'Provide the username "{user}" and password "{pwd}"')
def enter_login_creds(context, user, pwd):
    username_field = WebDriverWait(context.driver, 10).until(EC.visibility_of_element_located((By.NAME, "username")))
    password_field = WebDriverWait(context.driver, 10).until(EC.visibility_of_element_located((By.NAME, "password")))
    username_field.clear()
    password_field.clear()
    username_field.send_keys(user)
    password_field.send_keys(pwd)


@then(u'Provide the username "{user}"')
def enter_username(context, user):
    username_field = WebDriverWait(context.driver, 10).until(EC.visibility_of_element_located((By.NAME, "username")))
    username_field.clear()
    username_field.send_keys(user)


@then(u'Provide the password "{pwd}"')
def enter_password(context, pwd):
    password_field = WebDriverWait(context.driver, 10).until(EC.visibility_of_element_located((By.NAME, "password")))
    password_field.clear()
    password_field.send_keys(pwd)


@then(u'Click on the Login button')
def click_login(context):
    login_button = WebDriverWait(context.driver, 10).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "button[type='submit']")))
    login_button.click()


@then(u'Login is successful and dashboard is opened')
def validate_dashboard_page(context):
    dashboard_text = WebDriverWait(
        context.driver,
        10,
    ).until(EC.visibility_of_element_located((By.XPATH, "//h1[contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'dashboard')] | //h6[contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'dashboard')] | //*[@* and contains(translate(normalize-space(.),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'dashboard')]")))
    text = dashboard_text.text.strip().lower()
    assert "dashboard" in text, f"Unexpected dashboard title: {dashboard_text.text!r}"


@then(u'Login is failed and invalid credential error is displayed')
def validate_invalid_login(context):
    error_message = WebDriverWait(context.driver, 5).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".oxd-alert-content-text"))
    )
    text = error_message.text.lower()
    assert "invalid" in text or "required" in text, "Invalid credential message was not displayed"


@then(u'Login is failed and empty username error is displayed')
def validate_empty_username(context):
    error_message = WebDriverWait(context.driver, 5).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".oxd-alert-content-text"))
    )
    text = error_message.text.lower()
    assert "required" in text or "username" in text, "Empty username error was not displayed"


@then(u'Login is failed and empty password error is displayed')
def validate_empty_password(context):
    error_message = WebDriverWait(context.driver, 5).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".oxd-alert-content-text"))
    )
    text = error_message.text.lower()
    assert "required" in text or "password" in text, "Empty password error was not displayed"


@then(u'Close the browser')
def step_impl(context):
    context.driver.close()