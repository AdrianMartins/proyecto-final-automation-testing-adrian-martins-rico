import logging
import time
from pathlib import Path

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


BASE_URL = "https://www.saucedemo.com/"
USUARIO = "standard_user"
PASSWORD = "secret_sauce"

EVIDENCIAS_DIR = Path("evidencias")
LOGS_DIR = Path("logs")

PAUSA = 1.5


def configurar_logging():
    """Configura el archivo donde se guardan los logs de ejecución."""
    LOGS_DIR.mkdir(exist_ok=True)

    logging.basicConfig(
        filename=LOGS_DIR / "ejecucion.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        force=True,
    )


def iniciar_navegador():
    """Crea y devuelve una instancia de Chrome configurada para las pruebas."""
    from selenium import webdriver

    opciones = webdriver.ChromeOptions()

    opciones.add_argument("--disable-notifications")

    opciones.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
        },
    )

    driver = webdriver.Chrome(options=opciones)
    driver.maximize_window()

    time.sleep(PAUSA)

    return driver


def abrir_saucedemo(driver):
    """Abre la página principal de SauceDemo."""
    driver.get(BASE_URL)

    time.sleep(PAUSA)


def realizar_login(driver):
    """Ingresa credenciales válidas y espera que cargue el inventario."""
    wait = WebDriverWait(driver, 10)

    campo_usuario = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "user-name")
        )
    )

    time.sleep(PAUSA)

    campo_usuario.send_keys(USUARIO)

    time.sleep(PAUSA)

    campo_password = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "password")
        )
    )

    campo_password.send_keys(PASSWORD)

    time.sleep(PAUSA)

    boton_login = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "login-button")
        )
    )

    time.sleep(PAUSA)

    boton_login.click()

    time.sleep(PAUSA)

    wait.until(
        EC.url_contains("/inventory.html")
    )

    wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".title")
        )
    )

    time.sleep(PAUSA)


def obtener_primer_producto(driver):
    """Devuelve el nombre y precio del primer producto visible."""
    wait = WebDriverWait(driver, 10)

    producto = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".inventory_item")
        )
    )

    time.sleep(PAUSA)

    nombre = producto.find_element(
        By.CSS_SELECTOR,
        ".inventory_item_name"
    ).text

    time.sleep(PAUSA)

    precio = producto.find_element(
        By.CSS_SELECTOR,
        ".inventory_item_price"
    ).text

    time.sleep(PAUSA)

    return nombre, precio


def agregar_primer_producto_al_carrito(driver):
    """Agrega el primer producto disponible al carrito."""
    wait = WebDriverWait(driver, 20)

    producto = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".inventory_item")
        )
    )

    boton_agregar = producto.find_element(
        By.CSS_SELECTOR,
        "button.btn_inventory"
    )

    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});",
        boton_agregar
    )

    time.sleep(PAUSA)

    logging.info(
        "Botón encontrado. Texto antes del click: %s",
        boton_agregar.text,
    )

    wait.until(
        lambda driver: (
            boton_agregar.is_displayed()
            and boton_agregar.is_enabled()
        )
    )

    driver.execute_script(
        "arguments[0].click();",
        boton_agregar
    )

    time.sleep(PAUSA)

    wait.until(
        lambda driver: (
            producto.find_element(
                By.CSS_SELECTOR,
                "button.btn_inventory"
            ).text.strip().lower() == "remove"
        )
    )

    logging.info(
        "El botón cambió correctamente de Add to cart a Remove."
    )

    contador = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".shopping_cart_badge")
        )
    )

    wait.until(
        lambda driver: contador.text.strip() == "1"
    )

    logging.info(
        "Producto agregado correctamente. Contador del carrito: %s",
        contador.text,
    )

    time.sleep(PAUSA)


def obtener_contador_carrito(driver):
    """Devuelve el número mostrado en el contador del carrito."""
    wait = WebDriverWait(driver, 20)

    contador = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".shopping_cart_badge")
        )
    )

    wait.until(
        lambda driver: contador.text.strip() == "1"
    )

    time.sleep(PAUSA)

    return contador.text


def abrir_carrito(driver):
    """Ingresa al carrito de compras."""
    wait = WebDriverWait(driver, 10)

    carrito = wait.until(
        EC.presence_of_element_located(
            (By.CLASS_NAME, "shopping_cart_link")
        )
    )

    time.sleep(PAUSA)

    # Obtiene el destino real del enlace del carrito.
    destino_carrito = carrito.get_attribute("href")

    logging.info(
        "Destino del enlace del carrito: %s",
        destino_carrito,
    )

    # Lleva el carrito al centro de la pantalla.
    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});",
        carrito
    )

    time.sleep(PAUSA)

    # Ejecuta el click mediante JavaScript.
    driver.execute_script(
        "arguments[0].click();",
        carrito
    )

    time.sleep(PAUSA)

    # Espera brevemente a que la navegación normal ocurra.
    try:
        WebDriverWait(driver, 5).until(
            EC.url_contains("/cart.html")
        )
    except Exception:
        # Si el click no produjo navegación, utiliza el destino
        # real del propio enlace encontrado en la página.
        logging.warning(
            "El click del carrito no produjo navegación. "
            "Se utilizará el destino del enlace."
        )

        driver.get(destino_carrito)

        wait.until(
            EC.url_contains("/cart.html")
        )

    time.sleep(PAUSA)

    logging.info(
        "Carrito abierto correctamente: %s",
        driver.current_url,
    )


def obtener_nombres_productos_del_carrito(driver):
    """Devuelve una lista con los nombres de productos del carrito."""
    wait = WebDriverWait(driver, 10)

    wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".cart_item")
        )
    )

    time.sleep(PAUSA)

    productos = driver.find_elements(
        By.CSS_SELECTOR,
        ".cart_item .inventory_item_name"
    )

    time.sleep(PAUSA)

    return [
        producto.text
        for producto in productos
    ]


def guardar_captura(driver, nombre_archivo):
    """Guarda una captura de pantalla en la carpeta evidencias."""
    EVIDENCIAS_DIR.mkdir(exist_ok=True)

    ruta = EVIDENCIAS_DIR / nombre_archivo

    driver.save_screenshot(str(ruta))
