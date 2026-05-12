# Pre‑Entrega Automation Testing – Gladys Vilaró

Automatizar flujos básicos de navegación web en [saucedemo.com](https://www.saucedemo.com) aplicando Selenium WebDriver y Pytest.

##  Tecnologías utilizadas
- Python
- Selenium WebDriver
- Pytest + Pytest‑HTML
- Git/GitHub

## Instalación y preparacion del entorno
```bash
pip install -r requirements.txt

# Estructura del proyecto

pre-entrega-automation-testing-vilaro/
│
├── tests/               # Casos de prueba
│   ├── init.py
│   └── test_saucedemo.py
│
├── utils/               # Funciones auxiliares
│   ├── init.py
│   └── helpers.py
│
├── reports/             # Reporte HTML
│   └── reporte.html
│
├── README.md            
└── requirements.txt     #Dependencias


## ⚙️ Instalación
1. Clonar el repositorio:
   ```bash
   git clone https://github.com/Glavilaro/pre-entrega-automation-testing-vilaro.git
   cd pre-entrega-automation-testing-vilaro

#dependencias

pip install -r requirements.txt

#ejecucion

pytest tests/test_saucedemo.py -v --html=reports/reporte.html
Abrir el archivo reports/reporte.html en el navegador para visualizar los resultados.

# Funcionalidades validadas
*Login automatizado con credenciales válidas.

*Catálogo de productos: título correcto, nombre y precio del primer ítem.

*Carrito de compras: agregar producto, validar contador y presencia en el carrito.

#Evidencias
Reporte HTML generado automáticamente en reports/reporte.html.

Buenas prácticas aplicadas
Separación de tests y funciones auxiliares (utils/helpers.py).

Uso de fixtures de Pytest para inicializar y cerrar el navegador.

Commits descriptivos en GitHub.