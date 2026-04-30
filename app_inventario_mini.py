import os
from datetime import datetime

ARCHIVO = "inventario_mini_A.txt"

# =========================
# UTILIDADES
# =========================
def pausar():
    input("\nPresione Enter para continuar...")

def parse_fecha(fecha_str):
    return datetime.strptime(fecha_str, "%Y-%m-%d")

def formatear_fecha(fecha):
    return fecha.strftime("%Y-%m-%d")


# =========================
# CAPA DE DATOS
# =========================
def cargar_datos():
    inventario = []

    if not os.path.exists(ARCHIVO):
        return inventario

    with open(ARCHIVO, "r") as f:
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
    with open(ARCHIVO, "w") as f:
        for p in inventario:
            f.write(
                f"{p['id']},{p['nombre']},{p['stock']},{p['precio']},{formatear_fecha(p['fecha_vencimiento'])}\n"
            )


# =========================
# VALIDACIONES / INPUT
# =========================
def input_entero(mensaje):
    try:
        return int(input(mensaje))
    except:
        raise ValueError("Debe ingresar un número entero")


def input_decimal(mensaje):
    try:
        return float(input(mensaje))
    except:
        raise ValueError("Debe ingresar un número válido")


def input_fecha(mensaje):
    try:
        return parse_fecha(input(mensaje))
    except:
        raise ValueError("Formato de fecha inválido (YYYY-MM-DD)")


# =========================
# LÓGICA DE NEGOCIO
# =========================
def crear_producto():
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
    producto = crear_producto()
    if producto:
        inventario.append(producto)
        print("¡Producto registrado!")


def obtener_stock_critico(inventario):
    return [p for p in inventario if p["stock"] < 10]


def obtener_proximos_a_vencer(inventario):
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
    print("\n--- PRODUCTOS EN INVENTARIO ---")

    if not inventario:
        print("No hay productos registrados.")
    else:
        for p in inventario:
            print(f"{p['id']} | {p['nombre']} | Stock: {p['stock']} | "
                  f"Precio: ${p['precio']} | Vence: {formatear_fecha(p['fecha_vencimiento'])}")

    pausar()


def mostrar_stock_critico(inventario):
    print("\n--- PRODUCTOS CON STOCK CRÍTICO ---")

    productos = obtener_stock_critico(inventario)

    if not productos:
        print("No hay productos con stock crítico.")
    else:
        for p in productos:
            print(f"{p['nombre']} | Stock: {p['stock']}")

    pausar()


def mostrar_proximos_vencer(inventario):
    print("\n--- PRODUCTOS PRÓXIMOS A VENCER ---")

    productos = obtener_proximos_a_vencer(inventario)

    if not productos:
        print("No hay productos próximos a vencer.")
    else:
        for p, dias in productos:
            print(f"{p['nombre']} | Vence en {dias} días")

    pausar()


def mostrar_menu():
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