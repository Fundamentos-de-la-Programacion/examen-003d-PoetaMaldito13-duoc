peliculas = {
'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False],
'P107': ['Luz de Otoño 2', 'drama', 110, 'B', 'Español', False],
}
cartelera = {
'P101': [5990, 40],
'P102': [7990, 0],
'P103': [4990, 25],
'P104': [6990, 12],
'P105': [8990, 8],
'P106': [7490, 3],
'P107': [9990, 5],
}
def leer_opcion():
    while True:

        try:
            opcion = int(input("ingrese opcion: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opcion valida")
        except ValueError:
            print("Debe seleccionar una opcion valida")

def cupos_genero(genero,peliculas,cartelera):
    total = 0
    for codigo, datos in peliculas.items():
        total = cartelera[codigo][1]
        

        
        print(f"El total de cupos disponible para {genero} con la pelicula {codigo} es: {total}")

def busqueda_precio(p_min,p_max,peliculas,cartelera):
    resultados = []
    for codigo, datos in cartelera.items():
        precio,cupos = datos
        if p_min <= precio <= p_max and cupos != 0:
            titulo = peliculas[codigo][0]
            resultados.append(f"{titulo}---{codigo}")
            if resultados:
                print(f"Las peliculas encontradas son: {sorted(resultados)}")
            else:
                print("No hay peliculas en ese rango de precio")

def buscar_codigo(codigo, cartelere):
    return codigo.upper() in (c.upper() for c in cartelera.keys())

def actualizar_precio(codigo,nuevo_precio,cartelera):
    for c in cartelera.keys():
        if c.upper() == codigo.upper():
            cartelera[c][0] = nuevo_precio
            return True
        return False

def validar_codigo(codigo,peliculas,cartelera):
    if not codigo.strip():
        return False
    for c in peliculas.keys():
        c.upper == codigo.upper()
        return True
    return False

def validar_titulo(titulo):
    return bool(titulo.strip())
    
def validar_genero(genero):
    return bool(genero.strip())

def validar_duracion(duracion):
    return isinstance(duracion, int) and duracion > 0

def validar_clasificacion(clasificacion):
    return clasificacion in ['A','B','C']

def validar_idioma(idioma):
    return bool(idioma.strip())

def validar_es_3d(es_3d):
    return es_3d in ['s','n']

def validar_precio(precio):
    return isinstance(precio, int) and precio > 0

def validar_cupos(cupos):
    return isinstance(cupos, int) and cupos >= 0


def agregar_pelicula(codigo,titulo,genero,duracion,clasificacion,idioma,es_3d,precio,cupos,peliculas,carteleras):
    for c in peliculas.keys():
        c.upper == codigo.upper()
        return False
        peliculas[codigo] = [titulo, genero, duracion, clasificacion, idioma, es_3d == 's']
        cartelera[codigo] = [precio,cupos]
    return True



def eliminar_pelicula(codigo, peliculas, cartelera):
    for c in list(peliculas.keys()):
        if c.upper() == codigo.upper():
            del peliculas[c]
            del cartelera[c]
            return True
        return False

while True:
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por género")
    print("2. Búsqueda de películas por rango de precio")
    print("3. Actualizar precio de película")
    print("4. Agregar película")
    print("5. Eliminar película")
    print("6. Salir")
    print("=====================================")
    opcion = leer_opcion()
    if opcion == 1:
        genero = input("Ingrese género a consultar: ")
        cupos_genero(genero, peliculas, cartelera)
    elif opcion == 2:
        while True:
            try:
                p_min = int(input("Ingrese precio mínimo: "))
                p_max = int(input("Ingrese precio máximo: "))
                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                    break
                else:
                    print("Debe ingresar valores enteros")
            except ValueError:
                print("Debe ingresar valores enteros")
                busqueda_precio(p_min, p_max, peliculas, cartelera)
    elif opcion == 3:
        while True:
            codigo = input("Ingrese código de película: ")
            try:
                nuevo_precio = int(input("Ingrese nuevo precio: "))
                if nuevo_precio > 0:
                    actualizado = actualizar_precio(codigo, nuevo_precio, cartelera)
                    if actualizado:
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                else:
                    print("Debe ingresar un precio válido")
            except ValueError:
                print("Debe ingresar un precio válido")
            seguir = input("¿Desea actualizar otro precio (s/n)?: ")
            if seguir.lower() != 's':
                break
    elif opcion == 4:
        codigo = input("Ingrese código de película: ")
        titulo = input("Ingrese título: ")
        genero = input("Ingrese género: ")
        try:
            duracion = int(input("Ingrese duración (minutos): "))
        except ValueError:
            duracion = -1
        clasificacion = input("Ingrese clasificación: ")
        idioma = input("Ingrese idioma: ")
        es_3d = input("¿Es 3D? (s/n): ")
        try:
            precio = int(input("Ingrese precio: "))
        except ValueError:
            precio = -1
        try:
            cupos = int(input("Ingrese cupos: "))
        except ValueError:
            cupos = -1
            if not validar_codigo(codigo, peliculas, cartelera):
                print("Código inválido o ya existe")
            elif not validar_titulo(titulo):
                print("Título inválido")
            elif not validar_genero(genero):
                print("Género inválido")
            elif not validar_duracion(duracion):
                print("Duración inválida")
            elif not validar_clasificacion(clasificacion):
                print("Clasificación inválida")
            elif not validar_idioma(idioma):
                print("Idioma inválido")
            elif not validar_es_3d(es_3d):
                print("Valor de 3D inválido")
            elif not validar_precio(precio):
                print("Precio inválido")
            elif not validar_cupos(cupos):
                print("Cupos inválidos")
            else:
                agregado = agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos, peliculas, cartelera)
                if agregado:
                    print("Película agregada")
                else:
                    print("El código ya existe")
    elif opcion == 5:
        codigo = input("Ingrese código de película a eliminar: ")
        eliminado = eliminar_pelicula(codigo, peliculas, cartelera)
        if eliminado:
            print("Película eliminada")
        else:
            print("El código no existe")
    elif opcion == 6:
        print("Programa finalizado.")
        break

        

