from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class BasePage:
    """Clase base que encapsula el WebDriver y proporciona métodos genéricos."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, locator):
        """Espera a que un elemento sea visible y lo devuelve."""
        try:
            return self.wait.until(EC.visibility_of_element_property(locator))
        except TimeoutException:
            print(f"Error: Elemento con localizador {locator} no encontrado tras 10s.")
            return None

    def click(self, locator):
        """Espera a que un elemento sea clickable y hace clic."""
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()
        except TimeoutException:
            print(f"Error: No se pudo hacer clic en {locator}.")

    def type_text(self, locator, text):
        """Envía texto a un campo de entrada tras limpiarlo."""
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            element.clear()
            element.send_keys(text)
        except TimeoutException:
            print(f"Error: No se pudo escribir en {locator}.")

    def get_title(self):
        """Devuelve el título de la página actual."""
        return self.driver.title

    def navigate_to(self, url):
        """Navega a una URL específica."""
        self.driver.get(url)
