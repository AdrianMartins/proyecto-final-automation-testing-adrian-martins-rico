# Proyecto Final - QA Automation Testing

Proyecto de automatización de pruebas funcionales UI y API desarrollado con **Python, Pytest, Selenium WebDriver y Requests**, aplicando buenas prácticas de diseño y organización mediante el patrón **Page Object Model (POM)**.

El objetivo es validar funcionalidades de una aplicación web de demostración y verificar el comportamiento de una API REST mediante pruebas automatizadas, independientes y reutilizables.

## Objetivos del proyecto

- Automatizar pruebas funcionales de una aplicación web.
- Implementar el patrón Page Object Model (POM).
- Validar escenarios positivos y negativos.
- Automatizar pruebas de servicios REST mediante peticiones HTTP.
- Externalizar datos de prueba utilizando archivos JSON.
- Implementar parametrización de casos de prueba con Pytest.
- Generar capturas de pantalla automáticas ante fallos en pruebas UI.
- Registrar información de ejecución mediante logging.
- Generar reportes HTML con resultados y evidencias.

## Tecnologías utilizadas

| Tecnología | Aplicación |
|---|---|
| Python 3.11 | Lenguaje de programación |
| Pytest | Framework de pruebas |
| Selenium WebDriver | Automatización UI |
| Requests | Automatización de pruebas API |
| pytest-html | Generación de reportes HTML |
| JSON | Datos externos de prueba |
| Google Chrome | Navegador automatizado |
| Git | Control de versiones |
| GitHub | Repositorio del proyecto |

## Aplicaciones bajo prueba

### 1. SauceDemo - Pruebas UI

Sitio web utilizado para validar funcionalidades de autenticación, catálogo de productos, carrito de compras y proceso de compra.

Sitio: https://www.saucedemo.com/

### 2. JSONPlaceholder - Pruebas API

API REST de demostración utilizada para validar operaciones HTTP y respuestas JSON.

Sitio: https://jsonplaceholder.typicode.com/

**Nota:** JSONPlaceholder simula operaciones de escritura. Las respuestas POST y DELETE permiten validar el comportamiento de las peticiones, pero no representan modificaciones persistentes en una base de datos real.

## Casos de prueba automatizados

### Pruebas UI - SauceDemo

**Login exitoso**
- Acceso a SauceDemo.
- Ingreso de credenciales válidas.
- Validación de redirección al inventario.
- Verificación de la URL de destino.

**Login negativo**
- Intento de acceso con usuario inexistente.
- Intento de acceso con contraseña incorrecta.
- Validación de mensajes de error.
- Verificación de que el sistema no permita el acceso.

Los escenarios negativos utilizan datos externos almacenados en JSON y parametrización de Pytest.

**Catálogo de productos**
- Verificación del título de la sección.
- Validación de presencia de productos.
- Verificación del menú principal y filtro.
- Obtención de nombres y precios.
- Validación del ordenamiento de productos por precio.

**Carrito de compras**
- Selección y agregado de un producto.
- Validación del contador del carrito.
- Verificación de que el producto aparezca en el carrito.

**Proceso de compra (Checkout)**
- Inicio del proceso de compra.
- Completar nombre, apellido y código postal.
- Validación de navegación al resumen del pedido.
- Finalización de la compra.
- Verificación del mensaje de confirmación.

### Pruebas API - JSONPlaceholder

**GET - Consultar un recurso**
- Consulta de un post existente.
- Validación del código HTTP 200.
- Verificación de estructura y contenido del JSON.
- Validación de identificadores y campos principales.

**POST - Crear un recurso**
- Envío de datos mediante una petición POST.
- Validación del código HTTP 201.
- Verificación de los datos devueltos en el JSON.
- Validación de la presencia del identificador generado.

**DELETE - Eliminar un recurso**
- Envío de una petición DELETE.
- Validación del código HTTP 200.
- Verificación de la respuesta JSON.

## Arquitectura del proyecto

Se utiliza el patrón **Page Object Model (POM)** para separar la lógica de interacción con la interfaz de usuario de los casos de prueba.

```text
PROYECTO-FINAL-AUTOMATION/
│
├── data/
│   └── login_data.json
│
├── pages/
│   ├── __init__.py
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── __init__.py
│   ├── ui/
│   │   ├── __init__.py
│   │   ├── test_login.py
│   │   ├── test_inventory.py
│   │   └── test_cart_checkout.py
│   │
│   └── api/
│       ├── __init__.py
│       └── test_posts.py
│
├── utils/
│   ├── __init__.py
│   └── api_client.py
│
├── evidencias/
│
├── logs/
│   └── ejecucion.log
│
├── reports/
│   ├── reporte_ui.html
│   ├── reporte_api.html
│   └── reporte_general.html
│
├── respaldo_pre_entrega/
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

## Instalación y configuración

### Requisitos previos

- Python 3.11 o superior.
- Google Chrome instalado.
- Git instalado.

### 1. Clonar el repositorio

```bash
git clone https://github.com/AdrianMartins/proyecto-final-automation-testing-adrian-martins-rico.git
```

Ingresar a la carpeta:

```bash
cd proyecto-final-automation-testing-adrian-martins-rico
```

### 2. Crear un entorno virtual

```bash
python -m venv .venv
```

### 3. Activar el entorno virtual

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instalar dependencias

```bash
python -m pip install -r requirements.txt
```

## Ejecución de pruebas

Todos los comandos deben ejecutarse desde la carpeta principal del proyecto y con el entorno virtual activado.

### Ejecutar todas las pruebas

```bash
python -m pytest .\tests -v
```

### Ejecutar solamente pruebas UI

```bash
python -m pytest .\tests\ui -v
```

### Ejecutar solamente pruebas API

```bash
python -m pytest .\tests\api -v
```

## Generación de reportes HTML

El proyecto utiliza pytest-html para generar reportes detallados de ejecución.

### Reporte general

```bash
python -m pytest .\tests -v --html=reports/reporte_general.html --self-contained-html
```

### Reporte UI

```bash
python -m pytest .\tests\ui -v --html=reports/reporte_ui.html --self-contained-html
```

### Reporte API

```bash
python -m pytest .\tests\api -v --html=reports/reporte_api.html --self-contained-html
```

Los reportes se generan dentro de la carpeta `reports/` y pueden abrirse con cualquier navegador web.

Incluyen información sobre:
- Nombre de cada prueba.
- Resultado de ejecución.
- Duración.
- Detalles de errores.
- Capturas de pantalla adjuntas cuando falla una prueba UI.

## Capturas de pantalla y evidencias

El proyecto implementa un mecanismo automático de captura mediante hooks de Pytest.

Cuando una prueba de interfaz falla durante su ejecución, Selenium obtiene una captura de pantalla y la guarda en:

```text
evidencias/
```

Las capturas también se adjuntan al reporte HTML para facilitar el análisis de errores.

## Logging

Se implementa el módulo `logging` de Python para registrar información relevante durante la ejecución.

Archivo de registro:

```text
logs/ejecucion.log
```

Los registros permiten consultar:
- Inicio y finalización de las pruebas.
- Inicialización y cierre del navegador.
- Operaciones realizadas durante los escenarios.
- Peticiones HTTP ejecutadas.
- Códigos de respuesta de la API.
- Errores y fallos de ejecución.

## Resultados de ejecución

**Última ejecución completa verificada:**

| Suite | Pruebas aprobadas |
|---|---:|
| Pruebas UI | 7 |
| Pruebas API | 3 |
| Total | **10** |

Resultado: **10 pruebas aprobadas, 0 fallidas.**

Tiempo de ejecución registrado: 30,97 segundos.

## Buenas prácticas implementadas

- Separación entre pruebas y lógica de interacción mediante POM.
- Reutilización de métodos comunes mediante una clase base.
- Uso de esperas explícitas de Selenium.
- Parametrización de pruebas con Pytest.
- Datos de prueba externos en JSON.
- Fixtures para gestionar navegador y cliente API.
- Capturas automáticas ante fallos de UI.
- Logging centralizado.
- Reportes HTML independientes y generales.
- Organización modular del código.

## Autor

**Adrián Martins Rico**

QA Automation Testing | Python | Pytest | Selenium | API Testing