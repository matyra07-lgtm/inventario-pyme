"""
Sistema de Inventario y Ventas para Pequeños Negocios
Proyecto Integrador - Lógica de Programación

Permite a un pequeño emprendedor reemplazar el cuaderno por un sistema que:
  - Registra productos y controla su stock
  - Registra ventas con cálculo de total y cambio
  - Alerta cuando un producto tiene poco stock
  - Genera reportes de ventas
  - Guarda la información en un archivo JSON
"""

import json
import os
from datetime import datetime

# ---------------------------------------------------------------
# CONSTANTES
# ---------------------------------------------------------------
ARCHIVO_DATOS = "datos_inventario.json"


# ---------------------------------------------------------------
# PERSISTENCIA (guardar y cargar datos)
# ---------------------------------------------------------------
def cargar_datos():
    """Carga los datos desde el archivo JSON. Si no existe, devuelve datos vacíos."""
    if os.path.exists(ARCHIVO_DATOS):
        try:
            with open(ARCHIVO_DATOS, "r", encoding="utf-8") as archivo:
                return json.load(archivo)
        except (json.JSONDecodeError, OSError):
            print("Aviso: no se pudo leer el archivo de datos. Se inicia vacío.")
    return {"productos": {}, "ventas": []}


def guardar_datos(datos):
    """Guarda los datos actuales en el archivo JSON."""
    with open(ARCHIVO_DATOS, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)


# ---------------------------------------------------------------
# VALIDACIÓN DE ENTRADAS (ciclos repetitivos hasta que el dato sea válido)
# ---------------------------------------------------------------
def leer_texto(mensaje):
    """Pide un texto y repite hasta que no esté vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto != "":
            return texto
        print("  El campo no puede estar vacío.")


def leer_entero(mensaje, minimo=0):
    """Pide un número entero mayor o igual a 'minimo'."""
    while True:
        try:
            numero = int(input(mensaje))
            if numero >= minimo:
                return numero
            print(f"  Ingresa un número mayor o igual a {minimo}.")
        except ValueError:
            print("  Entrada inválida. Ingresa un número entero.")


def leer_decimal(mensaje, minimo=0.0):
    """Pide un número decimal mayor o igual a 'minimo'."""
    while True:
        try:
            numero = float(input(mensaje).replace(",", "."))
            if numero >= minimo:
                return numero
            print(f"  Ingresa un valor mayor o igual a {minimo}.")
        except ValueError:
            print("  Entrada inválida. Ingresa un número (ej: 2.50).")


def generar_codigo(productos):
    """Genera un código nuevo como P001, P002, ... sin repetir existentes."""
    mayor = 0
    for codigo in productos:
        numero = int(codigo[1:])
        if numero > mayor:
            mayor = numero
    return f"P{mayor + 1:03d}"


# ---------------------------------------------------------------
# FUNCIONALIDADES DEL INVENTARIO
# ---------------------------------------------------------------
def agregar_producto(datos):
    """Registra un producto nuevo en el inventario."""
    print("\n--- AGREGAR PRODUCTO ---")
    nombre = leer_texto("Nombre del producto: ")

    # Evitar nombres duplicados
    for producto in datos["productos"].values():
        if producto["nombre"].lower() == nombre.lower():
            print("Ya existe un producto con ese nombre.")
            return

    precio = leer_decimal("Precio de venta ($): ", 0.01)
    stock = leer_entero("Cantidad inicial en stock: ", 0)
    minimo = leer_entero("Stock mínimo para alerta: ", 0)

    codigo = generar_codigo(datos["productos"])
    datos["productos"][codigo] = {
        "nombre": nombre,
        "precio": precio,
        "stock": stock,
        "stock_minimo": minimo,
    }
    guardar_datos(datos)
    print(f"Producto '{nombre}' registrado con código {codigo}.")


def listar_productos(datos):
    """Muestra todos los productos en formato de tabla."""
    print("\n--- INVENTARIO ACTUAL ---")
    if len(datos["productos"]) == 0:
        print("No hay productos registrados.")
        return

    print(f"{'CÓDIGO':<8}{'PRODUCTO':<25}{'PRECIO':>10}{'STOCK':>8}  ESTADO")
    print("-" * 62)
    for codigo, p in datos["productos"].items():
        if p["stock"] == 0:
            estado = "AGOTADO"
        elif p["stock"] <= p["stock_minimo"]:
            estado = "STOCK BAJO"
        else:
            estado = "OK"
        print(f"{codigo:<8}{p['nombre']:<25}{p['precio']:>10.2f}{p['stock']:>8}  {estado}")


def buscar_producto(datos):
    """Busca productos cuyo nombre contenga el texto ingresado."""
    print("\n--- BUSCAR PRODUCTO ---")
    texto = leer_texto("Nombre (o parte del nombre): ").lower()
    encontrados = 0
    for codigo, p in datos["productos"].items():
        if texto in p["nombre"].lower():
            print(f"{codigo} | {p['nombre']} | ${p['precio']:.2f} | stock: {p['stock']}")
            encontrados += 1
    if encontrados == 0:
        print("No se encontraron coincidencias.")


def reabastecer_producto(datos):
    """Suma unidades al stock de un producto existente (compra a proveedor)."""
    print("\n--- REABASTECER PRODUCTO ---")
    codigo = leer_texto("Código del producto (ej: P001): ").upper()
    if codigo not in datos["productos"]:
        print("Código no encontrado.")
        return

    producto = datos["productos"][codigo]
    print(f"Producto: {producto['nombre']} (stock actual: {producto['stock']})")
    cantidad = leer_entero("Unidades que ingresan: ", 1)
    producto["stock"] += cantidad
    guardar_datos(datos)
    print(f"Stock actualizado: {producto['stock']} unidades.")


def eliminar_producto(datos):
    """Elimina un producto del inventario previa confirmación."""
    print("\n--- ELIMINAR PRODUCTO ---")
    codigo = leer_texto("Código del producto: ").upper()
    if codigo not in datos["productos"]:
        print("Código no encontrado.")
        return

    nombre = datos["productos"][codigo]["nombre"]
    confirmacion = input(f"¿Seguro que deseas eliminar '{nombre}'? (s/n): ").lower()
    if confirmacion == "s":
        del datos["productos"][codigo]
        guardar_datos(datos)
        print("Producto eliminado.")
    else:
        print("Operación cancelada.")


def mostrar_alertas(datos):
    """Lista los productos agotados o con stock por debajo del mínimo."""
    print("\n--- ALERTAS DE STOCK ---")
    hay_alertas = False
    for codigo, p in datos["productos"].items():
        if p["stock"] == 0:
            print(f"[AGOTADO]    {codigo} - {p['nombre']}")
            hay_alertas = True
        elif p["stock"] <= p["stock_minimo"]:
            print(f"[STOCK BAJO] {codigo} - {p['nombre']}: quedan {p['stock']} "
                  f"(mínimo {p['stock_minimo']})")
            hay_alertas = True
    if not hay_alertas:
        print("Todo el inventario está en buen nivel.")


# ---------------------------------------------------------------
# VENTAS
# ---------------------------------------------------------------
def registrar_venta(datos):
    """Registra una venta con varios productos (carrito) y calcula total y cambio."""
    print("\n--- NUEVA VENTA ---")
    if len(datos["productos"]) == 0:
        print("No hay productos para vender.")
        return

    carrito = []   # lista de ítems de esta venta
    total = 0.0

    # Ciclo repetitivo: se agregan productos hasta escribir 0
    while True:
        codigo = input("Código del producto (0 para terminar): ").strip().upper()
        if codigo == "0":
            break
        if codigo not in datos["productos"]:
            print("  Código no encontrado.")
            continue

        producto = datos["productos"][codigo]
        if producto["stock"] == 0:
            print(f"  '{producto['nombre']}' está agotado.")
            continue

        cantidad = leer_entero(f"  Cantidad de {producto['nombre']} "
                               f"(disponibles {producto['stock']}): ", 1)
        if cantidad > producto["stock"]:
            print("  No hay suficiente stock para esa cantidad.")
            continue

        subtotal = cantidad * producto["precio"]
        carrito.append({"codigo": codigo, "nombre": producto["nombre"],
                        "cantidad": cantidad, "subtotal": subtotal})
        producto["stock"] -= cantidad
        total += subtotal
        print(f"  Agregado. Subtotal: ${subtotal:.2f} | Total parcial: ${total:.2f}")

    if len(carrito) == 0:
        print("Venta cancelada: no se agregaron productos.")
        return

    # Resumen de la venta
    print("\n----- RESUMEN -----")
    for item in carrito:
        print(f"{item['cantidad']} x {item['nombre']:<20} ${item['subtotal']:.2f}")
    print(f"TOTAL A PAGAR: ${total:.2f}")

    # Cobro: se repite hasta que el cliente entregue suficiente dinero
    pagado = leer_decimal("Dinero recibido: $", 0)
    while pagado < total:
        print(f"  Falta dinero. Total: ${total:.2f}")
        pagado = leer_decimal("Dinero recibido: $", 0)
    print(f"Cambio: ${pagado - total:.2f}")

    datos["ventas"].append({
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "items": carrito,
        "total": total,
    })
    guardar_datos(datos)
    print("Venta registrada correctamente.")

    # Avisar si algún producto vendido quedó con poco stock
    for item in carrito:
        p = datos["productos"][item["codigo"]]
        if p["stock"] <= p["stock_minimo"]:
            print(f"  Atención: '{p['nombre']}' quedó con {p['stock']} unidades.")


def reporte_ventas(datos):
    """Muestra el historial de ventas, el total vendido y el producto más vendido."""
    print("\n--- REPORTE DE VENTAS ---")
    if len(datos["ventas"]) == 0:
        print("Aún no hay ventas registradas.")
        return

    total_general = 0.0
    unidades_por_producto = {}

    for numero, venta in enumerate(datos["ventas"], start=1):
        print(f"Venta #{numero} | {venta['fecha']} | ${venta['total']:.2f}")
        total_general += venta["total"]
        for item in venta["items"]:
            nombre = item["nombre"]
            unidades_por_producto[nombre] = unidades_por_producto.get(nombre, 0) + item["cantidad"]

    mas_vendido = max(unidades_por_producto, key=unidades_por_producto.get)
    print("-" * 40)
    print(f"Ventas realizadas: {len(datos['ventas'])}")
    print(f"Total vendido:     ${total_general:.2f}")
    print(f"Producto más vendido: {mas_vendido} ({unidades_por_producto[mas_vendido]} unidades)")


# ---------------------------------------------------------------
# MENÚ PRINCIPAL
# ---------------------------------------------------------------
def mostrar_menu():
    print("\n==============================")
    print("   INVENTARIO PARA MI NEGOCIO")
    print("==============================")
    print("1. Agregar producto")
    print("2. Ver inventario")
    print("3. Buscar producto")
    print("4. Reabastecer producto")
    print("5. Registrar venta")
    print("6. Alertas de stock")
    print("7. Reporte de ventas")
    print("8. Eliminar producto")
    print("0. Salir")


def main():
    datos = cargar_datos()
    print("Bienvenido al sistema de inventario.")
    mostrar_alertas(datos)

    # Ciclo principal: se repite hasta que el usuario elija salir
    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            agregar_producto(datos)
        elif opcion == "2":
            listar_productos(datos)
        elif opcion == "3":
            buscar_producto(datos)
        elif opcion == "4":
            reabastecer_producto(datos)
        elif opcion == "5":
            registrar_venta(datos)
        elif opcion == "6":
            mostrar_alertas(datos)
        elif opcion == "7":
            reporte_ventas(datos)
        elif opcion == "8":
            eliminar_producto(datos)
        elif opcion == "0":
            guardar_datos(datos)
            print("Datos guardados. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")


if __name__ == "__main__":
    main()
