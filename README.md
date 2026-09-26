\# Pre-Entrega Automation Testing - SauceDemo



\## Propósito



Proyecto de automatización de pruebas sobre el sitio SauceDemo utilizando Python, Pytest y Selenium WebDriver.



El objetivo es validar funcionalidades principales del sitio mediante pruebas automatizadas independientes, utilizando esperas explícitas, validaciones y generación de evidencias de ejecución.



El proyecto cubre:



\* Automatización de login con credenciales válidas.

\* Verificación de redirección al inventario.

\* Verificación del título y elementos principales del catálogo.

\* Recorrido del catálogo mediante scroll.

\* Obtención del nombre y precio del primer producto.

\* Agregado de un producto al carrito.

\* Verificación del contador del carrito.

\* Verificación de que el producto agregado aparezca en el carrito.

\* Capturas automáticas cuando una prueba falla.

\* Logs de ejecución.

\* Reporte HTML generado mediante pytest-html.



\## Tecnologías utilizadas



\* Python 3

\* Pytest

\* Selenium WebDriver

\* pytest-html

\* Google Chrome

\* Git

\* GitHub



\## Casos de prueba automatizados



\### 1. Login exitoso



Valida que un usuario válido pueda iniciar sesión correctamente.



Validaciones principales:



\* Acceso al sitio SauceDemo.

\* Ingreso de usuario y contraseña válidos.

\* Redirección a `/inventory.html`.

\* Verificación del título `Swag Labs`.

\* Verificación del título de la sección `Products`.



\### 2. Navegación y catálogo



Valida los elementos principales de la página de productos.



Validaciones principales:



\* Título de la página.

\* Presencia de productos.

\* Presencia del menú principal.

\* Presencia del filtro de productos.

\* Obtención del nombre del primer producto.

\* Obtención del precio del primer producto.

\* Recorrido visual del catálogo mediante scroll hasta el final de la página.



\### 3. Agregar producto al carrito



Valida el flujo de agregado de un producto al carrito.



Validaciones principales:



\* Obtención del nombre y precio del producto.

\* Agregado del primer producto disponible.

\* Verificación del contador del carrito.

\* Navegación hacia el carrito.

\* Verificación de que el producto agregado se encuentre dentro del carrito.



\## Estructura del proyecto



```text

pre-entrega-automation-testing-adrian-martins-rico/

│

├── tests/

│   └── test\_saucedemo.py

│

├── utils/

│   └── funciones\_saucedemo.py

│

├── reports/

│   ├── assets/

│   │   └── style.css

│   ├── .gitkeep

│   └── reporte.html

│

├── evidencias/

│   └── .gitkeep

│

├── logs/

│   ├── .gitkeep

│   └── ejecucion.log

│

├── README.md

├── requirements.txt

├── pytest.ini

└── .gitignore

```



\## Instalación



Se recomienda utilizar un entorno virtual para instalar las dependencias del proyecto.



\### Crear entorno virtual



```bash

python -m venv .venv

```



\### Activar entorno virtual en Windows PowerShell



```powershell

.venv\\Scripts\\Activate.ps1

```



\### Instalar dependencias



```bash

pip install -r requirements.txt

```



\## Ejecutar las pruebas



Desde la carpeta principal del proyecto:



```bash

pytest -v

```



Las pruebas se ejecutan de forma independiente. Cada caso inicia su propio navegador y lo cierra al finalizar.



\## Generar reporte HTML



Para generar el reporte HTML:



```bash

pytest -v --html=reports/reporte.html

```



El reporte generado se encuentra en:



```text

reports/reporte.html

```



El proyecto incluye además los recursos utilizados por el reporte dentro de:



```text

reports/assets/

```



\## Evidencias



Si una prueba falla, Selenium guarda automáticamente una captura de pantalla en:



```text

evidencias/

```



La carpeta se mantiene dentro del repositorio mediante `.gitkeep`.



Cuando todas las pruebas finalizan correctamente no se genera una captura de fallo, ya que las capturas están destinadas a documentar errores durante la ejecución.



\## Logs



Los mensajes de ejecución se guardan en:



```text

logs/ejecucion.log

```



Los logs permiten consultar información relevante del flujo de las pruebas y de las validaciones realizadas.



\## Credenciales utilizadas



Las credenciales corresponden al usuario válido disponible para las pruebas de SauceDemo:



\* Usuario: `standard\_user`

\* Contraseña: `secret\_sauce`



Estas credenciales corresponden al entorno de demostración utilizado para la automatización.



\## Sitio automatizado



SauceDemo:



https://www.saucedemo.com/



\## Git y GitHub



El proyecto utiliza Git para el control de versiones y GitHub como repositorio remoto.



Repositorio:



```text

pre-entrega-automation-testing-adrian-martins-rico

```



\## Autor



Adrián Martins Rico



