
def validar_codigo(codigo, arreglos):
    if not codigo or codigo.isspace():
        return False
    if codigo.upper() in [k.upper() for k in arreglos.keys()]:
        return False
    return True

def validar_nombre(nombre):
    if not nombre or nombre.isspace():
        return False
    return True

def validar_tipo(tipo):
    if not tipo or tipo.isspace():
        return False
    return True

def validar_color(color):
    if not color or color.isspace():
        return False
    return True

def validar_tamano(tamano):
    return tamano in ['S', 'M', 'L']

def validar_incluye_tarjeta(opcion):
    return opcion.lower() in ['s', 'n']

def validar_temporada(temporada):
    if not temporada or temporada.isspace():
        return False
    return True

def validar_precio(precio_str):
    try:
        precio = int(precio_str)
        return precio > 0
    except ValueError:
        return False

def validar_unidades(unidades_str):
    try:
        unidades = int(unidades_str)
        return unidades >= 0
    except ValueError:
        return False


def leer_opcion():
    try:
        opcion_str = input("Ingrese opción: ")
        opcion = int(opcion_str)
        if 1 <= opcion <= 6:
            return opcion
        else:
            print("Debe seleccionar una opción válida")
            return None
    except ValueError:
        print("Debe seleccionar una opción válida")
        return None


def unidades_tipo(tipo, arreglos, bodega):
    total_unidades = 0
    tipo_buscado = tipo.lower()
    
    for codigo, datos in arreglos.items():
        if datos[1].lower() == tipo_buscado:
            if codigo in bodega:
                total_unidades += bodega[codigo][1]  
                
    print(f"El total de unidades disponibles es: {total_unidades}")


def busqueda_precio(p_min, p_max, arreglos, bodega):
    resultados = []
    
    for codigo, datos_bodega in bodega.items():
        precio = datos_bodega[0]
        unidades = datos_bodega[1]
        
        if p_min <= precio <= p_max and unidades > 0:
            if codigo in arreglos:
                nombre = arreglos[codigo][0]
                resultados.append(f"{nombre}--{codigo}")
                
    if len(resultados) == 0:
        print("No hay arreglos en ese rango de precios.")
    else:
        resultados.sort()
        print(f"Los arreglos encontrados son: {resultados}")


def buscar_codigo(codigo, bodega):
    codigo_buscado = codigo.upper()
    for k in bodega.keys():
        if k.upper() == codigo_buscado:
            return True
    return False


def obtener_clave_real(codigo, bodega):
    codigo_buscado = codigo.upper()
    for k in bodega.keys():
        if k.upper() == codigo_buscado:
            return k
    return codigo


def actualizar_precio(codigo, nuevo_precio, bodega):
    if buscar_codigo(codigo, bodega):
        clave_real = obtener_clave_real(codigo, bodega)
        bodega[clave_real][0] = nuevo_precio
        return True
    return False


def agregar_arreglo(codigo, nombre, tipo, color_principal, tamano, incluye_tarjeta, temporada, precio, unidades, arreglos, bodega):
    if buscar_codigo(codigo, bodega):
        return False
    
    tarjeta_bool = True if incluye_tarjeta.lower() == 's' else False
    
    arreglos[codigo] = [nombre, tipo, color_principal, tamano, tarjeta_bool, temporada]
    bodega[codigo] = [int(precio), int(unidades)]
    return True


def eliminar_arreglo(codigo, arreglos, bodega):
    if buscar_codigo(codigo, bodega):
        clave_real = obtener_clave_real(codigo, bodega)
        del arreglos[clave_real]
        del bodega[clave_real]
        return True
    return False


def main():
    arreglos = {
        'FLO1': ['Ramo Primavera', 'ramo', 'rosado', 'M', True, 'primavera'],
        'FLO2': ['Caja Elegante', 'caja', 'blanco', 'L', True, 'todo año'],
        'FLO3': ['Ramo Solar', 'ramo', 'amarillo', 'S', False, 'verano'],
        'FLO4': ['Centro Mesa', 'centro', 'rojo', 'M', True, 'todo año'],
        'FLO5': ['Ramo Bosque', 'ramo', 'verde', 'L', False, 'otoño'],
        'FLO6': ['Caja Noche', 'caja', 'morado', 'M', True, 'invierno']
    }

    bodega = {
        'FLO1': [15990, 8],
        'FLO2': [29990, 3],
        'FLO3': [9990, 12],
        'FLO4': [24990, 5],
        'FLO5': [19990, 0],
        'FLO6': [22990, 6]
    }

    ejecutando = True

    while ejecutando:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Unidades por tipo de arreglo")
        print("2. Búsqueda de arreglos por rango de precio")
        print("3. Actualizar precio de arreglo")
        print("4. Agregar arreglo")
        print("5. Eliminar arreglo")
        print("6. Salir")
        print("=====================================")

        opcion = leer_opcion()

        if opcion is None:
            continue

        if opcion == 1:
            tipo_consulta = input("Ingrese tipo de arreglo a consultar: ")
            unidades_tipo(tipo_consulta, arreglos, bodega)

        elif opcion == 2:
            while True:
                try:
                    p_min_str = input("Ingrese precio mínimo: ")
                    p_max_str = input("Ingrese precio máximo: ")
                    
                    p_min = int(p_min_str)
                    p_max = int(p_max_str)
                    
                    if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                        busqueda_precio(p_min, p_max, arreglos, bodega)
                        break
                    else:
                        print("Debe ingresar valores enteros válidos (mínimo menor o igual al máximo).")
                except ValueError:
                    print("Debe ingresar valores enteros")

        elif opcion == 3:
            procesando_actualizacion = True
            while procesando_actualizacion:
                cod = input("Ingrese código del arreglo: ")
                nuevo_precio_str = input("Ingrese nuevo precio: ")
                
                if validar_precio(nuevo_precio_str):
                    np = int(nuevo_precio_str)
                    if actualizar_precio(cod, np, bodega):
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                else:
                    print("El precio debe ser un número entero positivo.")
                
                resp = input("¿Desea actualizar otro precio (s/n)?: ")
                if resp.lower() != 's':
                    procesando_actualizacion = False

        elif opcion == 4:
            código = input("Ingrese código del arreglo: ")
            nombre = input("Ingrese nombre: ")
            tipo = input("Ingrese tipo: ")
            color_principal = input("Ingrese color principal: ")
            tamano = input("Ingrese tamaño (S/M/L): ")
            incluye_tarjeta = input("¿Incluye tarjeta? (s/n): ")
            temporada = input("Ingrese temporada: ")
            precio = input("Ingrese precio: ")
            unidades = input("Ingrese unidades: ")

            if not validar_codigo(código, arreglos):
                print("Error: El código no es válido o ya existe.")
            elif not validar_nombre(nombre):
                print("Error: El nombre no puede estar vacío.")
            elif not validar_tipo(tipo):
                print("Error: El tipo no puede estar vacío.")
            elif not validar_color(color_principal):
                print("Error: El color principal no puede estar vacío.")
            elif not validar_tamano(tamano):
                print("Error: El tamaño debe ser 'S', 'M' o 'L'.")
            elif not validar_incluye_tarjeta(incluye_tarjeta):
                print("Error: La opción de tarjeta debe ser 's' o 'n'.")
            elif not validar_temporada(temporada):
                print("Error: La temporada no puede estar vacía.")
            elif not validar_precio(precio):
                print("Error: El precio debe ser un número entero mayor a cero.")
            elif not validar_unidades(unidades):
                print("Error: Las unidades deben ser un número entero mayor o igual a cero.")
            else:
                if agregar_arreglo(código, nombre, tipo, color_principal, tamano, incluye_tarjeta, temporada, precio, unidades, arreglos, bodega):
                    print("Arreglo agregado")
                else:
                    print("El código ya existe")

        elif opcion == 5:
            cod = input("Ingrese código del arreglo que desea eliminar: ")
            if eliminar_arreglo(cod, arreglos, bodega):
                print("Arreglo eliminado")
            else:
                print("El código no existe")

        elif opcion == 6:
            print("Programa finalizado.")
            ejecutando = False

if __name__ == "__main__":
    main()