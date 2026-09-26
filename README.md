# Pre-Entrega Automation Testing - SauceDemo

## Propósito

Proyecto de automatización de pruebas sobre el sitio SauceDemo utilizando Python, Pytest y Selenium WebDriver.

El proyecto cubre:

- Automatización de login con credenciales válidas.
- Verificación de redirección al inventario.
- Verificación del título y elementos principales del catálogo.
- Obtención del nombre y precio del primer producto.
- Agregado de un producto al carrito.
- Verificación del contador del carrito.
- Verificación de que el producto agregado aparezca en el carrito.
- Capturas automáticas cuando una prueba falla.
- Logs de ejecución.
- Reporte HTML de Pytest.

## Tecnologías utilizadas

- Python
- Pytest
- Selenium WebDriver
- pytest-html
- Google Chrome
- Git
- GitHub

## Estructura

```text
pre-entrega-automation-testing-nombre-apellido/
│
├── tests/
│   └── test_saucedemo.py
│
├── utils/
│   └── funciones_saucedemo.py
│
├── reports/
│
├── evidencias/
│
├── logs/
│
├── README.md
├── requirements.txt
├── pytest.ini
└── .gitignore
```

## Instalación

Se recomienda utilizar un entorno virtual.

### Crear entorno virtual

```bash
python -m venv .venv
```

### Activar entorno virtual en Windows PowerShell

```powershell
.venv\Scripts\Activate.ps1
```

### Instalar dependencias

```bash
pip install -r requirements.txt
```

## Ejecutar las pruebas

Desde la carpeta principal del proyecto:

```bash
pytest -v
```

## Generar reporte HTML

```bash
pytest -v --html=reports/reporte.html
```

Luego abrir el archivo:

```text
reports/reporte.html
```

## Evidencias

Si una prueba falla, Selenium guarda automáticamente una captura en la carpeta:

```text
evidencias/
```

## Logs

Los mensajes de ejecución se guardan en:

```text
logs/ejecucion.log
```

## Credenciales utilizadas

Las credenciales corresponden al usuario válido solicitado para la pre-entrega:

- Usuario: `standard_user`
- Contraseña: `secret_sauce`

## Sitio automatizado

https://www.saucedemo.com/

## Autor

Nombre y apellido del alumno.
