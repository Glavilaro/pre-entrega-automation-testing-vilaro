from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def login(driver, user="standard_user", password="secret_sauce"):
    """Función auxiliar para realizar login en saucedemo.com"""
    driver.find_element(By.ID, "user-name").send_keys(user)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()
    WebDriverWait(driver, 10).until(EC.url_contains("inventory.html"))

def abrir_carrito(driver):
    """Función auxiliar para navegar al carrito"""
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

def obtener_primer_producto(driver):
    """Función auxiliar para obtener nombre y precio del primer producto"""
    productos = driver.find_elements(By.CLASS_NAME, "inventory_item")
    if productos:
        nombre = productos[0].find_element(By.CLASS_NAME, "inventory_item_name").text
        precio = productos[0].find_element(By.CLASS_NAME, "inventory_item_price").text
        return nombre, precio
    return None, None
