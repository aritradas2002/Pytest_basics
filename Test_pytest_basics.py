from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest
import time

@pytest.fixture(scope="module")
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

def test_openurl(driver):
    driver.get("https://www.saucedemo.com/")
    driver.maximize_window()
    time.sleep(3)
    title = driver.title
    url = driver.current_url

    with open("Webpage_task_11.txt", "w", encoding="utf-8") as file:
        file.write(f"Title: {title}\n")
        file.write(f"URL: {url}\n")
def test_positive_url_tile(driver):
    # Positive tests
    assert "Swag Labs" in driver.title
    assert "saucedemo.com" in driver.current_url
def test_negative_url_tile(driver):
    # Negative tests
    assert "Google" not in driver.title
    assert "facebook" not in driver.current_url
def test_positive_login(driver):
    username = driver.find_element(By.ID, "user-name")
    password = driver.find_element(By.ID, "password")
    username.send_keys("standard_user")
    password.send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    assert "inventory" in driver.current_url
    driver.back()

def test_negative_login(driver):
    driver.find_element(By.ID, "user-name").send_keys("wrong_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    assert "Epic sadface" in driver.page_source
def test_blank_login(driver):
    driver.find_element(By.ID, "user-name").send_keys("")
    driver.find_element(By.ID, "password").send_keys("")
    driver.find_element(By.ID, "login-button").click()

    assert "Epic sadface" in driver.page_source
