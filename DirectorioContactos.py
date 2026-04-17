# Directorio de Contactos usando Diccionarios Anidados
directorio = {}


def agregar_contacto():
    """Agrega un nuevo contacto al directorio."""
    nombre = input("Nombre del contacto: ").strip()
    
    # Verificar si el contacto ya existe
    if nombre in directorio:
        print(f"❌ El contacto '{nombre}' ya existe.\n")
        return
    
    email = input("Email: ").strip()
    telefono = input("Teléfono: ").strip()
    ciudad = input("Ciudad: ").strip()
    
    # Crear el diccionario anidado con los datos del contacto
    directorio[nombre] = {
        "email": email,
        "telefono": telefono,
        "ciudad": ciudad
    }
    
    print(f"✓ Contacto '{nombre}' agregado exitosamente.\n")


def ver_todos_contactos():
    """Muestra todos los contactos del directorio."""
    if not directorio:
        print("❌ El directorio está vacío.\n")
        return
    
    print("\n" + "="*60)
    print("DIRECTORIO DE CONTACTOS")
    print("="*60)
    
    for nombre, datos in directorio.items():
        print(f"\nNombre: {nombre}")
        print(f"  Email: {datos['email']}")
        print(f"  Teléfono: {datos['telefono']}")
        print(f"  Ciudad: {datos['ciudad']}")
    
    print("\n" + "="*60 + "\n")


def buscar_por_nombre():
    """Busca un contacto por nombre y muestra sus datos."""
    nombre = input("Nombre del contacto a buscar: ").strip()
    
    # Usar .get() para evitar errores si no existe
    contacto = directorio.get(nombre)
    
    if contacto is None:
        print(f"❌ El contacto '{nombre}' no existe.\n")
        return
    
    print("\n" + "="*40)
    print(f"DATOS DE {nombre.upper()}")
    print("="*40)
    print(f"Email: {contacto['email']}")
    print(f"Teléfono: {contacto['telefono']}")
    print(f"Ciudad: {contacto['ciudad']}")
    print("="*40 + "\n")


def actualizar_telefono():
    """Actualiza el teléfono de un contacto existente."""
    nombre = input("Nombre del contacto: ").strip()
    
    # Verificar si el contacto existe
    if nombre not in directorio:
        print(f"❌ El contacto '{nombre}' no existe.\n")
        return
    
    nuevo_telefono = input("Nuevo teléfono: ").strip()
    
    # Acceder al diccionario anidado y actualizar
    directorio[nombre]["telefono"] = nuevo_telefono
    
    print(f"✓ Teléfono de '{nombre}' actualizado a: {nuevo_telefono}\n")


def eliminar_contacto():
    """Elimina un contacto del directorio."""
    nombre = input("Nombre del contacto a eliminar: ").strip()
    
    # Usar .pop() para eliminar la entrada completa
    contacto_eliminado = directorio.pop(nombre, None)
    
    if contacto_eliminado is None:
        print(f"❌ El contacto '{nombre}' no existe.\n")
        return
    
    print(f"✓ Contacto '{nombre}' eliminado exitosamente.\n")


def mostrar_menu():
    """Muestra el menú principal."""
    print("\n" + "="*50)
    print("DIRECTORIO DE CONTACTOS")
    print("="*50)
    print(f"Contactos registrados: {len(directorio)}")
    print("="*50)
    print("1. Agregar contacto")
    print("2. Ver todos los contactos")
    print("3. Buscar por nombre")
    print("4. Actualizar teléfono")
    print("5. Eliminar contacto")
    print("6. Salir")
    print("="*50)


def main():
    """Función principal que controla el menú."""
    while True:
        mostrar_menu()
        opcion = input("Elige una opción (1-6): ").strip()
        
        if opcion == "1":
            agregar_contacto()
        
        elif opcion == "2":
            ver_todos_contactos()
        
        elif opcion == "3":
            buscar_por_nombre()
        
        elif opcion == "4":
            actualizar_telefono()
        
        elif opcion == "5":
            eliminar_contacto()
        
        elif opcion == "6":
            print("¡Hasta luego!")
            break
        
        else:
            print("❌ Opción inválida. Por favor elige una opción del 1 al 6.\n")


if __name__ == "__main__":
    main()
