import logging
import time
import base64
from datetime import datetime
from pathlib import Path

import pytest
import pytest_html
from selenium import webdriver


BASE_DIR = Path(__file__).resolve().parent
LOGS_DIR = BASE_DIR / "logs"
EVIDENCIAS_DIR = BASE_DIR / "evidencias"


@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    """Configura el sistema de logging antes de ejecutar las pruebas."""
    LOGS_DIR.mkdir(exist_ok=True)
    EVIDENCIAS_DIR.mkdir(exist_ok=True)

    logging.basicConfig(
        filename=LOGS_DIR / "ejecucion.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        force=True,
        encoding="utf-8",
    )


@pytest.fixture
def driver():
    """Inicia Chrome para cada prueba y lo cierra al finalizar."""
    opciones = webdriver.ChromeOptions()
    opciones.add_argument("--disable-notifications")
    opciones.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
        },
    )

    navegador = webdriver.Chrome(options=opciones)
    navegador.maximize_window()

    logging.info("Navegador Chrome iniciado.")

    yield navegador

    logging.info("Esperando 5 segundos antes de cerrar el navegador.")
    time.sleep(5)

    logging.info("Cerrando navegador Chrome.")
    navegador.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Adjunta una captura al reporte HTML cuando falla una prueba."""
    resultado = yield
    reporte = resultado.get_result()

    if reporte.when != "call" or not reporte.failed:
        return

    navegador = item.funcargs.get("driver")

    if navegador is None:
        return

    try:
        marca_tiempo = datetime.now().strftime("%Y%m%d_%H%M%S")
        nombre = f"{item.name}_{marca_tiempo}.png"
        ruta = EVIDENCIAS_DIR / nombre

        imagen = navegador.get_screenshot_as_png()
        ruta.write_bytes(imagen)

        imagen_base64 = base64.b64encode(imagen).decode("utf-8")

        extras = getattr(reporte, "extras", [])
        extras.append(
            pytest_html.extras.png(
                imagen_base64,
                name=f"Captura: {item.name}",
            )
        )
        reporte.extras = extras

        logging.error("Prueba fallida. Captura guardada en: %s", ruta)

    except Exception:
        logging.exception("No se pudo guardar la captura de pantalla.")