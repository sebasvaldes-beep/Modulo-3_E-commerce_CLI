# ==========================================================
# Módulo 3 – E-commerce CLI (Fundamentos de Python)
# ==========================================================
# Aplicación de consola que simula un ecommerce básico:
# - Muestra catálogo de productos
# - Permite buscar productos
# - Permite agregar productos a un carrito
# - Muestra el carrito y calcula el total
# ==========================================================
# ----------------------------------------------------------
# CATÁLOGO DE PRODUCTOS
# ----------------------------------------------------------
catalogo = [
    {"id": 1, "nombre": "Polera", "categoria": "ropa", "precio": 9990},
    {"id": 2, "nombre": "Pantalón", "categoria": "ropa", "precio": 19990},
    {"id": 3, "nombre": "Audífonos", "categoria": "tecnologia", "precio": 29990},
    {"id": 4, "nombre": "Tostadora", "categoria": "hogar", "precio": 24990},
    {"id": 5, "nombre": "Mouse", "categoria": "tecnologia", "precio": 14990},
]

# Carrito de compras
carrito = []


# ----------------------------------------------------------
# FUNCIÓN: mostrar_menu
# ----------------------------------------------------------
def mostrar_menu():
    print("\n==============================")
    print("Bienvenido/a a tu Ecommerce")
    print("==============================")
    print("1) Ver catálogo de productos")
    print("2) Buscar producto por nombre o categoría")
    print("3) Agregar producto al carrito")
    print("4) Ver carrito y total")
    print("5) Vaciar carrito")
    print("0) Salir")


# ----------------------------------------------------------
# FUNCIÓN: listar_productos
# ----------------------------------------------------------
def listar_productos(catalogo):
    print("\nCatálogo de productos:")
    for producto in catalogo:
        print(
            f"ID: {producto['id']} | "
            f"Nombre: {producto['nombre']} | "
            f"Categoría: {producto['categoria']} | "
            f"Precio: ${producto['precio']}"
        )


# ----------------------------------------------------------
# FUNCIÓN: buscar_productos
# ----------------------------------------------------------
def buscar_productos(catalogo):
    texto = input("Ingrese nombre o categoría a buscar: ").lower()
    encontrados = False

    for producto in catalogo:
        if texto in producto["nombre"].lower() or texto in producto["categoria"].lower():
            print(
                f"ID: {producto['id']} | "
                f"Nombre: {producto['nombre']} | "
                f"Categoría: {producto['categoria']} | "
                f"Precio: ${producto['precio']}"
            )
            encontrados = True

    if not encontrados:
        print("No se encontraron productos con ese criterio.")


# ----------------------------------------------------------
# FUNCIÓN: agregar_al_carrito
# Mejora: suma cantidad si ya existe en el carrito
# + validación de errores numéricos
# ----------------------------------------------------------
def agregar_al_carrito(catalogo, carrito):
    try:
        id_producto = int(input("Ingrese el ID del producto: "))
        cantidad = int(input("Ingrese la cantidad: "))
    except ValueError:
        print("Error: debe ingresar valores numéricos.")
        return

    if cantidad <= 0:
        print("La cantidad debe ser mayor a 0.")
        return

    # Buscar producto en catálogo
    for producto in catalogo:
        if producto["id"] == id_producto:

            # Verificar si ya está en el carrito
            for item in carrito:
                if item["id"] == id_producto:
                    item["cantidad"] += cantidad
                    print("Cantidad actualizada en el carrito.")
                    return

            # Si no existe en el carrito, agregarlo
            carrito.append({
                "id": producto["id"],
                "nombre": producto["nombre"],
                "precio": producto["precio"],
                "cantidad": cantidad
            })

            print("Producto agregado al carrito.")
            return

    print("Error: el ID ingresado no existe.")


# ----------------------------------------------------------
# FUNCIÓN: mostrar_carrito_y_total
# ----------------------------------------------------------
def mostrar_carrito_y_total(carrito):
    if len(carrito) == 0:
        print("El carrito está vacío.")
        return 0

    total = 0
    print("\nCarrito de compras:")

    for item in carrito:
        subtotal = item["precio"] * item["cantidad"]
        total += subtotal

        print(
            f"ID: {item['id']} | "
            f"Nombre: {item['nombre']} | "
            f"Cantidad: {item['cantidad']} | "
            f"Precio unitario: ${item['precio']} | "
            f"Subtotal: ${subtotal}"
        )

    print(f"\nTotal a pagar: ${total}")
    return total


# ----------------------------------------------------------
# PROGRAMA PRINCIPAL
# ----------------------------------------------------------
while True:
    mostrar_menu()
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        listar_productos(catalogo)

    elif opcion == "2":
        buscar_productos(catalogo)

    elif opcion == "3":
        agregar_al_carrito(catalogo, carrito)

    elif opcion == "4":
        mostrar_carrito_y_total(carrito)

    elif opcion == "5":
        carrito.clear()
        print("Carrito vaciado correctamente.")

    elif opcion == "0":
        print("Gracias por usar el Ecommerce. ¡Hasta luego!")
        break

    else:
        print("Opción inválida. Intente nuevamente.")
