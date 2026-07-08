def valida_codigo(codigo):
    if codigo.strip() != "":
        return True
    else:
        return False

def valida_libro(titulo):
    if titulo.strip() !="":
        return True
    else:
        return False
    
def valida_genero(genero):
    if genero.strip() !="":
        return True
    else:
        return False
def valida_anio(anio):
    try:
        anio = int(anio)
        if anio >= 0:
            return True
        else:
            return False
    except ValueError:
        return False
def valida_editorial(editorial):
    if editorial.strip() !="":
        return True
    else:
        return False
        
def valida_es_novedad(es_novedad):
    if es_novedad.lower() in ['s','n']:
        return True
    else:
        return False
def valida_multa(precio_multa):
    if precio_multa >= 0:
        return True
    else:
        return False

def leer_opcion():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Copias por género")
    print("2. Búsqueda de libros por rango de multa")
    print("3. Actualizar multa de libro")
    print("4. Agregar libro")
    print("5. Eliminar libro")
    print("6. Salir")
    print("=====================================")

    try:
        opcion = int(input("Ingrese una opción valida: "))
        if 1<= opcion <= 6 :
            return opcion
        else:
            print("Ingresa una opción valida (1-6)")
    except ValueError:
        print("Ingrese una opción valida (1-6)")

#Mostramos las copias de genero, creamos una variable en 0 
#Opción 1: Copias por género

def copias_genero(libros, prestamos, tipo):
    disponibles = 0
    tipo_escogido = tipo.lower().strip() #lower minusculas y strip para los espacios

    for codigo, valor in libros.items():
        if valor[2].lower() == tipo_escogido:
            if codigo in prestamos:
                disponibles += prestamos[codigo][1]
    print(f"Las copias disponibles que tenemos para este genero son: {disponibles} ")

#Buscamos las multas de cada genero
#Opción 2: busqueda de multa
def busqueda_multa(libros, m_min, m_max):
    resultados = []
    
    for codigo, in prestamos.items():
        precio = prestamos[0]
        unidades = prestamos[1]
        
        if m_min <= precio <= m_max and unidades > 0:
            if codigo in libros:
                nombre = libros[codigo][0]
                resultados.append(f"{nombre}--{codigo}")
                
    if resultados:
        resultados.sort()  #sort ordena una lista (si esque funcionara)
        print(f"Los arreglos encontrados son: {resultados}")
    else:
        print("No hay multas en ese rango de precios.")


#Utilizamos un for para buscar el codigo
def buscar_codigo(prestamos, codigo):
    codigo_buscado = codigo.strip().upper()
    for c in prestamos.keys():
        if c.upper() == codigo_buscado:
            return True
    return False


def obtener_llave_real(prestamos, codigo):
#Función auxiliar para obtener la key exacta del diccionario.
    codigo_buscado = codigo.strip().upper()
    for c in prestamos.keys():
        if c.upper() == codigo_buscado:
            return c
    return codigo


def actualizar_multa(prestamos, codigo, nuevo_precio):
#Opción 3: Actualiza el precio si el código existe.
    if buscar_codigo(prestamos, codigo):
        llave_real = obtener_llave_real(prestamos, codigo)
        prestamos[llave_real][0] = nuevo_precio
        return True
    return False


def agregar_libro(libros, codigo, titulo, genero, anio, editorial, es_novedad, precio_multa):
#Opción 4: Registra un nuevo arreglo si el código no está duplicado."""
# Validación insesible a mayúsculas para evitar duplicados
    if buscar_codigo(libros, codigo):
        return False
    else:
        codigo = int(input("Ingrese el codigo"))


        libros ={
            'codigo':[titulo,genero,anio,editorial,es_novedad,precio_multa]
        }


    # Formatear datos según los requisitos de almacenamiento
        es_novedad= codigo.strip().upper()
        if es_novedad.lower() == 's':
            return True
        else:
            return False
        

#Opción 5: Eliminar el libro registrado en el cual reutilizamos la definicion eliminar libro para facilitar la busqueda y solo dar el paso si es true y no falso

def eliminar_libro(libros, codigo):
    if buscar_codigo(libros,codigo):
        return True
    else:
        return False

#Diccionarios 
libros = {
'L001': ['Sombras del Sur', 'A. Rojas', 'novela', 2019, 'AndesPress', False],
'L002': ['Python en Ruta', 'M. Diaz', 'tecnología', 2023, 'CodeBooks', True],
'L003': ['Mar y Viento', 'C. Silva', 'poesía', 2017, 'Litoral', False],
'L004': ['Historia Breve', 'J. Pérez', 'historia', 2015, 'Cronos', False],
'L005': ['Mundos Lejanos', 'L. Torres', 'ciencia ficción', 2021, 'Orión', True],
'L006': ['Cocina Simple', 'R. Soto', 'cocina', 2018, 'Sabores', False],
}


prestamos = {
'L001': [500, 4],
'L002': [700, 0],
'L003': [300, 10],
'L004': [400, 2],
'L005': [600, 1],
'L006': [350, 6],
}


while True:
    opcion_escogida = leer_opcion()
    match opcion_escogida:
        case 1:
            tipo = input("Ingrese el tipo de genero literario que quieres buscar: ")
            copias_genero(libros, prestamos, tipo)
        case 2:
            try:
                m_min = int(input("Ingrese el valor minimo de multa: "))
                m_max = int(input("Ingrese el valor maximo de multa: "))
                if 0 < m_min <m_max:
                    print("x"*20)
            except ValueError:
                print("Ingresa un valor mayor de 0")

                copias_genero(libros, prestamos,m_min, m_max)
        case 3:
            codigo = input("Ingresa el codigo")
            nuevo_precio =input("Ingresa el nuevo precio")
            actualizar_multa(prestamos, codigo, nuevo_precio)
            pass

        case 4:

            codigo = input("Ingrese código del arreglo: ")
            libro = input("Ingrese nombre: ")
            autor = input("Ingrese el autor: ")
            genero = input("Ingrese genero principal: ")
            anio = input("Ingrese año: ")
            editorial = input("¿Incluye tarjeta? (s/n): ")
            es_novedad = input("Ingrese novedad: ")
            precio_multa = input("Ingrese precio de la multa: ")
            copias_disponibles = input("Ingrese las copias que quiere sacar: ")
            
            # Pasada por funciones independientes de validación sin prints internos
            if not valida_codigo(codigo):
                print("Error: El código no puede estar vacío.")
            elif not valida_libro(libro):
                print("Error: El libro no puede estar vacío.")
            elif not valida_genero(genero):
                print("Error: El genero no puede estar vacío.")
            elif not valida_anio(anio):
                print("Error: El año no puede estar vacío.")
            elif not valida_editorial(editorial):
                print("Error: La Editorial debe ser un entero mayor a cero")
            elif not valida_es_novedad(es_novedad):
                print("Error: Ingrese 's' o 'n'.")
            elif not valida_multa(precio_multa):
                print("La multa debe ser un entero mayor a cero.")

            else:
                # Si pasa los filtros, se intenta añadir
                exito = agregar_libro(libros, prestamos, codigo, tipo )
                if exito:
                    print("Libro agregado")
                else:
                    print("El código ya existe")
                    
        case 5:
            codigo = input("Ingrese código del arreglo a eliminar: ")
            if eliminar_libro(libros, codigo):
                print("Libro eliminado")
            else:
                print("El código no existe")
                
        case 6:
            print("Programa finalizado.")

