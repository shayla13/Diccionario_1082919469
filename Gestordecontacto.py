# Lista donde se guardan los artículos
lista_compras = []

def agregar_articulo():
    producto = input("Nombre del producto: ")
    precio = float(input("Precio: "))
    cantidad = int(input("Cantidad: "))
    
    articulo = {
        "producto": producto,
        "precio": precio,
        "cantidad": cantidad
    }
    
    lista_compras.append(articulo)
    print("Artículo agregado correctamente.\n")

def ver_lista():
    if not lista_compras:
        print("La lista está vacía.\n")
        return
    
    print("\nLista de compras:")
    for articulo in lista_compras:
        for clave, valor in articulo.items():
            print(f"{clave}: {valor}")
        print("------")
    print()

def calcular_total():
    total = 0
    for articulo in lista_compras:
        total += articulo["precio"] * articulo["cantidad"]
    
    print(f"Total de la compra: {total}\n")

def eliminar_articulo():
    nombre = input("Producto a eliminar: ")
    
    for articulo in lista_compras:
        if articulo["producto"].lower() == nombre.lower():
            lista_compras.remove(articulo)
            print("Artículo eliminado.\n")
            return
    
    print("Producto no encontrado.\n")

# Menú principal
while True:
    print("1. Agregar artículo")
    print("2. Ver lista de compras")
    print("3. Calcular total")
    print("4. Eliminar artículo")
    print("5. Salir")
    
    opcion = input("Elige una opción: ")
    
    if opcion == "1":
        agregar_articulo()
    elif opcion == "2":
        ver_lista()
    elif opcion == "3":
        calcular_total()
    elif opcion == "4":
        eliminar_articulo()
    elif opcion == "5":
        print("Saliendo del programa...")
        break
    else:
        print("Opción inválida\n")