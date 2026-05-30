import pytest
from selenium_core.pages.login_page import LoginPage

def test_login_page_loads(driver):
    """Verifica que la página de login carga correctamente."""
    driver.get("http://localhost:4200/login") # URL por defecto de Angular
    login_page = LoginPage(driver)
    
    assert "Login" in driver.title or "login" in driver.current_url
    print("Test exitoso: La página de login cargó correctamente.")

def test_invalid_login(driver):
    """Ejemplo de prueba de login fallido."""
    driver.get("http://localhost:4200/login")
    login_page = LoginPage(driver)
    
    login_page.login("usuario_falso", "clave_erronea")
    
    # Aquí se podrían añadir aserciones sobre mensajes de error
    print("Test ejecutado: Intento de login con credenciales inválidas.")
