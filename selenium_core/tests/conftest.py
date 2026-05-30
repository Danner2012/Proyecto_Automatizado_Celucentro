import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture(scope="function")
def driver():
    """Configura e inicializa el WebDriver para cada test."""
    options = webdriver.ChromeOptions()
    # options.add_argument("--headless") # Descomentar para ejecución sin ventana
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    driver.maximize_window()
    yield driver
    driver.quit()
