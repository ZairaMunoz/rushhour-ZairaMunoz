#!/usr/bin/env python3
import sys

def verify(level:str) -> int:
    #Verifica si un nivel es válido
    #Comprobar que la cadena tiene 6x6 caracteres
    if len(level) != 36:
        return 1

    #Comprobar caracteres válidos ('o' y 'A'-'Z')
    for c in level:
        if not (c =='o' or ('A' <= c <= 'Z')):
            return 1
        
    #Si el vehiculo 'A' no aparece en la cadena
    for c in level:
        if c != 'A':
            return 1

    #Si el vehiculo A no esta en la fila de salida
    for c in level:
        if c == 'A':
            posicionA = level.index('A')
            filaA = posicionA // 6
            if filaA != 2:
                return 1
            
    #Si el vehiculo A no está horizontal
    posicionesA = []
    for i in range (len(level)):
        if level[i] =='A':
            print(i)
            posicionesA.append(i)

    return 0

def where_is(level: str, vehicle: str):
    posiciones = []

    for i in range(len(level)):
        if level[i] == vehicle:
            fila = i // 6
            col = i % 6
            posiciones.append((fila, col))
            
    return posiciones


def what(level:str, row: int, col:int):
    #Devuelve lo que hay en la celda (row, col)
    indice = row*6 + col
    return level[indice]

def vehicle_size(level:str, vehicle: str) -> int:
    #Devuelve el tamaño del vehículo
    count = 0
    for c in level:
        if c == vehicle:
            count +=1

    return count

def how_many(level:str) -> int:
    #Devuelve el número de vehículos en el nivel
    vehiculos = []
    for c in level:
        if c!= "o" and c not in vehiculos:
            vehiculos.append(c)

    return len(vehiculos)

def question(level:str, option:str, value:str = None):
    if option == "--whereis":
        return where_is(level, value)
    elif option == "--what":
        row, col = map(int, value.split(","))
        return what(level, row, col)
    elif option == "--size":
        return vehicle_size(level, value)
    elif option == "--howmany":
        return how_many(level)
    else:
        return "Opcion no válida"
    
def main():
    args = sys.argv

    if len(args) <3:
        print("Uso: python rushhour.py <verify|question> -s <nivel> [opciones]")
        return
    
    accion= args[1]
    level= None

    #Comprobamos si -s aparece en los argumentos y localizamos su posicion
    if "-s" in args:
        index=args.index("-s")
        level= args[index+1] #Cadena del tablero (lo siguiente a -s)

    #Verificamos que haya cadena
    if not level:
        print("Nivel no proporcionado")
        return
    
    #Comprobamos que accion realizar
    if accion == "verify":
        print(verify(level))

    elif accion == "question":
        #Nos aseguramos de que después de la cadena venga la pregunta
        if len(args) > index + 2:
            option = args[index + 2]
            #Guardamos los valores correspondientes a la pregunta
            value = args[index + 3] if len(args) > index + 3 else None
            print(question(level, option, value))


if __name__ == "__main__":
    main()