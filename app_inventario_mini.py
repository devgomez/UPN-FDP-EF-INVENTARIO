"""SISTEMA DE INVENTARIO DEMINIMARKET EXPRESS - LOCAL A"""

import os
from datetime import datetime

ARCHIVO = "inventario_mini_A.txt"

# =========================
# UTILIDADES
# =========================
def pausar():
    """Pausa la ejecución hasta que el usuario presione Enter."""
    input("\nPresione Enter para continuar...")

def parse_fecha(fecha_str):
    """Convierte una cadena de fecha en formato "YYYY-MM-DD" a un objeto datetime."""
    return datetime.strptime(fecha_str, "%Y-%m-%d")

def formatear_fecha(fecha):
    """Convierte un objeto datetime a una cadena en formato "YYYY-MM-DD"."""
    return fecha.strftime("%Y-%m-%d")


# =========================
# CAPA DE DATOS
# =========================
def cargar_datos():
    """Carga los datos del archivo y devuelve una lista de productos."""
    inventario = []

    if not os.path.exists(ARCHIVO):
        return inventario

    with open(ARCHIVO, "r", encoding="utf-8") as f:
        for linea in f:
            parts = linea.strip().split(",")
            if len(parts) == 5:
                inventario.append({
                    "id": parts[0],
                    "nombre": parts[1],
                    "stock": int(parts[2]),
                    "precio": float(parts[3]),
                    "fecha_vencimiento": parse_fecha(parts[4])
                })
    return inventario


def guardar_datos(inventario):
    """Guarda los datos del inventario en el archivo."""
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        for p in inventario:
            f.write(
                f"{p['id']},{p['nombre']},{p['stock']},{p['precio']},{formatear_fecha(p['fecha_vencimiento'])}\n"
            )


# =========================
# VALIDACIONES / INPUT
# =========================
def input_entero(mensaje):
    """Solicita un número entero al usuario.""" 
    try:
        return int(input(mensaje))
    except Exception as exc:
        raise ValueError("Debe ingresar un número entero") from exc


def input_decimal(mensaje):
    """Solicita un número decimal al usuario."""
    try:
        return float(input(mensaje))
    except Exception as exc:
        raise ValueError("Debe ingresar un número válido") from exc


def input_fecha(mensaje):
    """Solicita una fecha al usuario en formato "YYYY-MM-DD"."""
    try:
        return parse_fecha(input(mensaje))
    except Exception as exc:
        raise ValueError("Formato de fecha inválido (YYYY-MM-DD)") from exc


# =========================
# LÓGICA DE NEGOCIO
# =========================
def crear_producto():
    """Solicita los datos de un producto al usuario y devuelve un diccionario con la información."""
    try:
        return {
            "id": input("ID del producto: "),
            "nombre": input("Nombre: "),
            "stock": input_entero("Stock inicial: "),
            "precio": input_decimal("Precio: "),
            "fecha_vencimiento": input_fecha("Fecha de vencimiento (YYYY-MM-DD): ")
        }
    except ValueError as e:
        print(f"Error: {e}")
        pausar()
        return None


def agregar_producto(inventario):
    """Agrega un producto al inventario."""
    producto = crear_producto()
    if producto:
        inventario.append(producto)
        print("¡Producto registrado!")


def obtener_stock_critico(inventario):
    """Obtiene los productos con stock crítico."""
    return [p for p in inventario if p["stock"] < 10]


def obtener_proximos_a_vencer(inventario):
    """Obtiene los productos próximos a vencer."""
    hoy = datetime.now()
    return [
        (p, (p["fecha_vencimiento"] - hoy).days)
        for p in inventario
        if (p["fecha_vencimiento"] - hoy).days < 30
    ]


# =========================
# PRESENTACIÓN
# =========================
def mostrar_productos(inventario):
    """Muestra la lista de productos en el inventario."""
    print("\n--- PRODUCTOS EN INVENTARIO ---")

    if not inventario:
        print("No hay productos registrados.")
    else:
        for p in inventario:
            print(f"{p['id']} | {p['nombre']} | Stock: {p['stock']} | "
                  f"Precio: ${p['precio']} | Vence: {formatear_fecha(p['fecha_vencimiento'])}")

    pausar()


def mostrar_stock_critico(inventario):
    """Muestra los productos con stock crítico."""
    print("\n--- PRODUCTOS CON STOCK CRÍTICO ---")

    productos = obtener_stock_critico(inventario)

    if not productos:
        print("No hay productos con stock crítico.")
    else:
        for p in productos:
            print(f"{p['nombre']} | Stock: {p['stock']}")

    pausar()


def mostrar_proximos_vencer(inventario):
    """Muestra los productos próximos a vencer."""
    print("\n--- PRODUCTOS PRÓXIMOS A VENCER ---")

    productos = obtener_proximos_a_vencer(inventario)

    if not productos:
        print("No hay productos próximos a vencer.")
    else:
        for p, dias in productos:
            print(f"{p['nombre']} | Vence en {dias} días")

    pausar()


def mostrar_menu():
    """Muestra el menú principal."""
    print("=" * 42)
    print("    MINIMARKET EXPRESS - LOCAL A")
    print("=" * 42)
    print("0. Ver productos")
    print("1. Registrar ingreso de productos")
    print("2. Reporte de stock crítico")
    print("3. Alerta de productos por vencer")
    print("4. Cerrar sistema")
    print("-" * 42)


# =========================
# CONTROLADOR (FLUJO)
# =========================
def ejecutar_opcion(op, inventario):
    """Ejecuta la opción seleccionada por el usuario."""

    if op == "0":
        mostrar_productos(inventario)

    elif op == "1":
        agregar_producto(inventario)
        guardar_datos(inventario)

    elif op == "2":
        mostrar_stock_critico(inventario)

    elif op == "3":
        mostrar_proximos_vencer(inventario)

    elif op == "4":
        print("\nCerrando sistema...")
        return False

    else:
        print("\nOpción inválida")
        pausar()

    return True


def menu():
    """Función principal que controla el flujo del programa."""
    inventario = cargar_datos()

    while True:
        mostrar_menu()
        op = input("Seleccione una opción (0-4): ").strip()

        if op == "":
            continue

        if not ejecutar_opcion(op, inventario):
            break


if __name__ == "__main__":
    menu()
