# Lista de números para trabajar
lista_numeros = [12, 45, 78, 23, 56, 89, 34, 67]


def buscar_numero(numero):
    """
    Devuelve el índice del número en la lista, o -1 si no existe.
    """
    try:
        indice = lista_numeros.index(numero)
        return indice
    except ValueError:
        return -1


def numeros_mayores(umbral):
    """
    Devuelve una nueva lista con todos los números mayores que el umbral.
    Usa comprensión de listas.
    """
    return [num for num in lista_numeros if num > umbral]


def promedio_lista(lista):
    """
    Calcula y devuelve el promedio de todos los elementos.
    """
    if len(lista) == 0:
        return 0
    return sum(lista) / len(lista)


def ordenar_lista(lista):
    """
    Ordena los números de menor a mayor y devuelve la lista ordenada.
    Usa sorted().
    """
    return sorted(lista)


# Menú principal
def mostrar_menu():
    """Muestra el menú de opciones."""
    print("\n" + "="*50)
    print("BÚSQUEDA EN LISTA")
    print("="*50)
    print(f"Lista actual: {lista_numeros}")
    print("="*50)
    print("1. Buscar un número")
    print("2. Números mayores que un umbral")
    print("3. Calcular promedio")
    print("4. Ordenar lista")
    print("5. Ver lista actual")
    print("6. Salir")
    print("="*50)


def main():
    """Función principal que controla el menú."""
    while True:
        mostrar_menu()
        opcion = input("Elige una opción (1-6): ")
        
        if opcion == "1":
            try:
                numero = int(input("Ingresa el número a buscar: "))
                resultado = buscar_numero(numero)
                if resultado == -1:
                    print(f"❌ El número {numero} no está en la lista.")
                else:
                    print(f"✓ El número {numero} se encuentra en el índice {resultado}.")
            except ValueError:
                print("❌ Por favor ingresa un número válido.")
        
        elif opcion == "2":
            try:
                umbral = int(input("Ingresa el umbral: "))
                resultado = numeros_mayores(umbral)
                if resultado:
                    print(f"✓ Números mayores que {umbral}: {resultado}")
                else:
                    print(f"❌ No hay números mayores que {umbral}.")
            except ValueError:
                print("❌ Por favor ingresa un número válido.")
        
        elif opcion == "3":
            promedio = promedio_lista(lista_numeros)
            print(f"✓ El promedio de la lista es: {promedio:.2f}")
        
        elif opcion == "4":
            lista_ordenada = ordenar_lista(lista_numeros)
            print(f"✓ Lista ordenada: {lista_ordenada}")
        
        elif opcion == "5":
            print(f"✓ Lista actual: {lista_numeros}")
        
        elif opcion == "6":
            print("¡Hasta luego!")
            break
        
        else:
            print("❌ Opción inválida. Por favor elige una opción del 1 al 6.")


if __name__ == "__main__":
    main()
