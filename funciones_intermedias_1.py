
# Actualizar valores en diccionarios y listas
matriz = [ [10, 15, 20], [3, 7, 14] ]
cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"}
]

ciudades = {
    "México": ["Ciudad de México", "Guadalajara", "Cancún"],
    "Chile": ["Santiago", "Concepción", "Viña del Mar"]
}

coordenadas = [
    {"latitud": 8.2588997, "longitud": -84.9399704}
]


#Ejercicio 1
matriz[1][0] = 6
print(matriz)

#Ejercicio 2
cantantes[0]["nombre"] = "Enrique Martin Morales"
print(cantantes)

#Ejercicio 3
ciudades["México"][2] = "Monterrey"

print(ciudades)

#Ejercicio 4

coordenadas[0]["latitud"] = 9.9355431

print(coordenadas)


#Iterar a través de una lista de diccionarios
def iterarDiccionario(lista):
    for diccionario in lista:
        # Creamos una lista temporal para guardar los pares "llave - valor"
        resultados = []
        for llave, valor in diccionario.items():
            resultados.append(f"{llave} - {valor}")
        
        # Unimos los elementos de la lista con una coma y un espacio
        print(", ".join(resultados))

# Ejemplo de uso:
cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"},
    {"nombre": "José José", "pais": "México"},
    {"nombre": "Juan Luis Guerra", "pais": "República Dominicana"}
]

iterarDiccionario(cantantes)


#Obtener valores de una lista de diccionarios

def iterarDiccionario2(llave, lista):
    for diccionario in lista:
        # Verificamos si la llave existe en el diccionario para evitar errores
        if llave in diccionario:
            print(diccionario[llave])

# Ejemplo de uso con tu lista de cantantes:
cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"},
    {"nombre": "José José", "pais": "México"},
    {"nombre": "Juan Luis Guerra", "pais": "República Dominicana"}
]

print("--- Valores de la llave 'nombre': ---")
iterarDiccionario2("nombre", cantantes)

print("\n--- Valores de la llave 'pais': ---")
iterarDiccionario2("pais", cantantes)



#Obtener valores de una lista de diccionarios
def imprimirInformacion(diccionario):
    for clave, lista in diccionario.items():
        # Imprimimos el tamaño y la clave en mayúsculas
        print(f"{len(lista)} {clave.upper()}")
        
        # Recorremos la lista para imprimir cada elemento
        for elemento in lista:
            print(elemento)
        
        # Imprimimos un espacio en blanco para separar las secciones
        print("")

# Ejemplo de uso:
costa_rica = {
    "ciudades": ["San José", "Limón", "Cartago", "Puntarenas"],
    "comidas": ["gallo pinto", "casado", "tamales", "chifrijo", "olla de carne"]
}

imprimirInformacion(costa_rica)