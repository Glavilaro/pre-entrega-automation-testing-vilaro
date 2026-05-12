import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def driver():
    driver = webdriver.Chrome()  
    driver.get("https://www.saucedemo.com/")  
    yield driver 
    driver.quit()  

# Test de login
def test_login(driver):
    # Ingresar credenciales
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    # 2️ Esperar redirección a la página de inventario
    WebDriverWait(driver, 10).until(
        EC.url_contains("inventory.html")
    )

    # Validar que el login fue exitoso
    assert "inventory.html" in driver.current_url
    assert "Products" in driver.page_source

def test_inventory_page(driver):
    # Reutilizamos el login
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    # Validar título
    title = driver.find_element(By.CLASS_NAME, "title").text
    assert title == "Products"

    # Validar presencia de productos
    products = driver.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(products) > 0

    # Mostrar nombre y precio del primero
    first_name = products[0].find_element(By.CLASS_NAME, "inventory_item_name").text
    first_price = products[0].find_element(By.CLASS_NAME, "inventory_item_price").text
    print(f"Primer producto: {first_name} - {first_price}")

def test_add_to_cart(driver):
    # Login
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    # Agregar primer producto al carrito
    first_add_button = driver.find_element(By.CLASS_NAME, "btn_inventory")
    first_add_button.click()

    # Verificar contador del carrito
    cart_badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
    assert cart_badge == "1"

    # Ir al carrito y validar producto
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    cart_item = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    assert cart_item != ""
from utils.helpers import login, abrir_carrito, obtener_primer_producto

def test_login(driver):
    login(driver)
    assert "inventory.html" in driver.current_url
    assert "Products" in driver.page_source

def test_inventory_page(driver):
    login(driver)
    title = driver.find_element(By.CLASS_NAME, "title").text
    assert title == "Products"

    nombre, precio = obtener_primer_producto(driver)
    assert nombre is not None
    print(f"Primer producto: {nombre} - {precio}")

def test_add_to_cart(driver):
    login(driver)
    driver.find_element(By.CLASS_NAME, "btn_inventory").click()
    cart_badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
    assert cart_badge == "1"

    abrir_carrito(driver)
    cart_item = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    assert cart_item != ""
