import pytest
from selenium import webdriver
from pages.home_page import HomePage
@pytest.fixture
def driver():
    opts = webdriver.ChromeOptions(); opts.add_argument("--headless=new")
    d = webdriver.Chrome(options=opts); yield d; d.quit()
@pytest.mark.smoke
def test_home_loads(driver):
    home = HomePage(driver); home.open("https://www.selenium.dev/")
    assert home.heading_visible()
