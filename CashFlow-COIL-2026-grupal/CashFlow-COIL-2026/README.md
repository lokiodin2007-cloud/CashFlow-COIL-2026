# CashFlow | COIL 2026

Sistema de gestión de ventas para pequeños negocios desarrollado en Python con programación orientada a objetos y una interfaz gráfica en Tkinter.

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white) ![Tkinter](https://img.shields.io/badge/Interfaz-Tkinter-555555) ![Pruebas](https://img.shields.io/badge/Pruebas-6%20aprobadas-238636)

**Equipo:** EsmeTech · Ecuador  
**Modalidad:** Grupal  
**Proyecto:** COIL Internacional 2026 — PUCE Esmeraldas y UFPS Ocaña

## Descripción

En los pequeños negocios, llevar las ventas de forma manual puede provocar errores en los cálculos y dificultar el control de los ingresos. CashFlow permite agregar productos a una venta, calcular el total y consultar los comprobantes generados durante la ejecución del programa.

## Objetivo

Facilitar el registro de ventas y reducir los errores de cálculo mediante un sistema de escritorio sencillo.

## Tecnologías utilizadas

- Python 3.9 o superior
- Tkinter y ttk para la interfaz gráfica
- Decimal para los valores monetarios
- unittest para las pruebas
- Visual Studio Code y GitHub

## Funcionalidades principales

- Selección de productos de un catálogo de ejemplo.
- Ingreso de cantidades y eliminación de líneas del carrito.
- Cálculo automático de subtotales y total de venta.
- Generación de comprobantes simples.
- Consulta de las ventas registradas durante la sesión.

## Diseño orientado a objetos

| Clase | Responsabilidad |
| --- | --- |
| `Producto` | Almacena el identificador, nombre y precio. |
| `DetalleVenta` | Registra el producto, cantidad y precio unitario; calcula el subtotal. |
| `Venta` | Agrupa los detalles, calcula el total y genera el comprobante. |
| `AplicacionCashFlow` | Gestiona la interfaz gráfica y las acciones del usuario. |

### Diagrama UML del modelo de ventas (sesión 2)

![Diagrama de clases](assets/diagrama_uml.png)

En la sesión 3, `AplicacionCashFlow` utiliza las clases del modelo para gestionar las ventas desde la interfaz sin modificar la lógica del prototipo.

## Capturas del sistema

### Interfaz principal

![Ventana de nueva venta](assets/interfaz_principal.png)

### Nueva venta

![Carrito con productos y total](assets/nueva_venta.png)

La venta de prueba contiene dos unidades de arroz, tres de leche y una de aceite, con un total de **$10.25**.

### Ventas registradas y comprobante

![Historial y comprobante](assets/ventas_registradas.png)

## Pruebas de funcionamiento

Las seis pruebas automatizadas se ejecutaron correctamente en Windows. Se verificaron cantidades inválidas, precios negativos, conservación del precio histórico, cálculo del total, generación del comprobante y venta vacía.

![Resultado de unittest](assets/pruebas.png)

## Estructura del proyecto

```text
CashFlow-COIL-2026/
├── assets/
│   ├── diagrama_uml.png
│   ├── interfaz_principal.png
│   ├── nueva_venta.png
│   ├── ventas_registradas.png
│   └── pruebas.png
├── cashflow.py
├── interfaz.py
├── test_cashflow.py
├── .gitignore
└── README.md
```

## Instrucciones de ejecución

1. Descargar el repositorio desde **Code > Download ZIP** y extraerlo.
2. Abrir la carpeta que contiene `interfaz.py` en Visual Studio Code.
3. Ejecutar en la terminal:

```powershell
py interfaz.py
```

Para probar el modelo por consola:

```powershell
py cashflow.py
```

Para ejecutar las pruebas automatizadas:

```powershell
py -m unittest -v
```

En Linux o macOS se puede utilizar `python3` en lugar de `py`. Se necesita Python con Tkinter disponible; no hay dependencias externas de pip.

## Alcance

El sistema utiliza un catálogo de ejemplo y mantiene el historial en memoria hasta cerrar el programa. No incluye base de datos, inventario persistente ni facturación fiscal.

## Integrantes

1. **José Alejandro Calle Saltos**
2. **Elias Ariel Lozada Contreras**

Ingeniería en Tecnologías de la Información  
Pontificia Universidad Católica del Ecuador — Sede Esmeraldas

[Repositorio del proyecto](https://github.com/josealejandro-hub/CashFlow-COIL-2026)

Se utilizó IA generativa como apoyo en el diseño, código y documentación. El funcionamiento se comprobó mediante pruebas y capturas de la ejecución.
