from selenium.webdriver.common.by import By
from selenium_core.pages.base_page import BasePage

class LoginPage(BasePage):
    """Representación de la página de Login con sus localizadores y acciones."""

    # Localizadores (Selectores)
    USERNAME_INPUT = (By.ID, "username") # Ajustar según el ID real en Angular
    PASSWORD_INPUT = (By.ID, "password") # Ajustar según el ID real en Angular
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

    def __init__(self, driver):
        super().__init__(driver)

    def login(self, username, password):
        """Realiza el flujo completo de inicio de sesión."""
        self.type_text(self.USERNAME_INPUT, username)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def get_error_message(self):
        """Captura un mensaje de error si el login falla (ejemplo)."""
        ERROR_LOCATOR = (By.CLASS_NAME, "error-message")
        element = self.find_element(ERROR_LOCATOR)
        return element.text if element else None
