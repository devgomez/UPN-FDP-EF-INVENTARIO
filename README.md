# 📦 Sistema de Gestión de Inventario

**Aplicación en Python para la administración de productos, stock y vencimientos**

---

## 📋 Descripción

Sistema de gestión de inventario desarrollado como parte de los estudios en la Universidad Privada del Norte (UPN). Permite registrar, monitorear y controlar el inventario de productos con funcionalidades para alertar sobre stock bajo y fechas de vencimiento próximas.

---

## ✨ Características Principales

- ✅ **Registro de Productos**: Agregar nuevos productos con ID, nombre, stock, precio y fecha de vencimiento
- ✅ **Gestión de Stock**: Visualizar el inventario completo en tiempo real
- ✅ **Alertas de Stock Crítico**: Identificar productos con stock inferior a 10 unidades
- ✅ **Control de Vencimientos**: Monitorear productos próximos a vencer (menos de 30 días)
- ✅ **Persistencia de Datos**: Los datos se guardan automáticamente en archivo local

---

## 🚀 Requisitos

- Python 3.6 o superior
- Sistema operativo: Windows, macOS o Linux

---

## 📦 Instalación

1. Clona o descarga el repositorio:

```bash
git clone https://github.com/devgomez/UPN-FDP-EF-INVENTARIO.git
cd UPN-FDP-EF-INVENTARIO
```

2. No se requieren dependencias externas. La aplicación utiliza solo bibliotecas estándar de Python.

---

## 🔧 Uso

Ejecuta la aplicación con:

```bash
python app_inventario_mini.py
```

### Menú Principal

La aplicación presenta un menú interactivo con las siguientes opciones:

1. **Ver todos los productos** - Muestra el listado completo del inventario
2. **Agregar nuevo producto** - Registra un nuevo producto en el sistema
3. **Ver stock crítico** - Identifica productos con bajo stock
4. **Ver próximos a vencer** - Lista productos próximos a vencer

### Entrada de Datos

Al agregar un producto, se solicita:

- **ID**: Identificador único del producto
- **Nombre**: Descripción del producto
- **Stock inicial**: Cantidad disponible (número entero)
- **Precio**: Costo del producto (número decimal)
- **Fecha de vencimiento**: Formato `YYYY-MM-DD` (ej: 2026-12-31)

---

## 📁 Estructura del Proyecto

```
UPN-FDP-EF-INVENTARIO/
├── app_inventario_mini.py       # Aplicación principal
├── inventario_mini_A.txt        # Base de datos (CSV)
├── Inventario.psc               # Pseudocódigo del algoritmo
└── README.md                    # Este archivo
```

### Descripción de archivos

| Archivo                  | Descripción                              |
| ------------------------ | ---------------------------------------- |
| `app_inventario_mini.py` | Código fuente principal de la aplicación |
| `inventario_mini_A.txt`  | Archivo de datos (formato CSV)           |
| `Inventario.psc`         | Especificación en pseudocódigo           |

---

## 💾 Formato de Datos

Los datos se almacenan en formato CSV en `inventario_mini_A.txt`:

```
id,nombre,stock,precio,fecha_vencimiento
001,Arroz Integral,50,15.50,2026-12-31
002,Aceite Vegetal,30,28.00,2026-08-15
```

---

## ⚠️ Limitaciones

- La aplicación utiliza archivo local (sin base de datos)
- Interfaz basada en línea de comandos
- No incluye autenticación de usuarios
- Stock crítico fijo en 10 unidades

---

## 📝 Autor

Desarrollado como proyecto académico en la Universidad Privada del Norte (UPN)

---

## 📄 Licencia

Uso académico y educativo
