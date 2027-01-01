import random

def VerDeRango1(a):
    a = VerDeIngreso(a)
    while a > 10 or a < 1:
        a = input("Cantidad de partidas no validas(Max 10), ingresa de nuevo: ")
        a = VerDeIngreso(a)
    return a

def VerDeRango2(a):
    a = VerDeIngreso(a)
    while a > 3 or a < 1:
        a = input("Opcion no valida, ingresa de nuevo: ")
        a = VerDeIngreso(a)
    return a

def VerDeIngreso(a):
    while True:
        try:
            a = int(a)
            return a
        except ValueError:
            a = input("Caracteres invalidos, ingresa de nuevo: ")
        


CantDePart = input("Ingresa la cantidad de partidas que quieras jugar(1-10): ")
CantDePart = VerDeIngreso(CantDePart)
CantDePart = VerDeRango1(CantDePart)
MarcadorIA = 0
MarcadorJug = 0
Vueltas = 0
print(" 1 -- > Piedra" "\t 2 --> Papel" "\t 3 --> Tijera")

while True:    
    EleccionIA= random.randint(1,3)
    if Vueltas == CantDePart:
        break
    EleccionJug = input("Elije tu opcion: ")
    EleccionJug = VerDeIngreso(EleccionJug)
    EleccionJug = VerDeRango2(EleccionJug)
    if EleccionJug == 1: #Piedra
        if EleccionIA == 2:
            print("La IA elijio papel!!! Perdiste esta ronda.")
            MarcadorIA += 1
            print(MarcadorJug,"-",MarcadorIA)
        elif EleccionIA == 1:
            print("La IA tambien elijio piedra!! Empate.")
            MarcadorIA += 1
            MarcadorJug += 1
            print(MarcadorJug,"-",MarcadorIA)
        else:
            print("La IA elijio tijera!! Ganaste esta ronda.")
            MarcadorJug += 1 
            print(MarcadorJug,"-",MarcadorIA)
    if EleccionJug == 2: #Papel
        if EleccionIA == 1:
            print("La IA elijio piedra!!! Ganaste esta ronda.")
            MarcadorJug += 1
            print(MarcadorJug,"-",MarcadorIA)
        elif EleccionIA == 2:
            print("La IA tambien elijio papel!! Empate.")
            MarcadorIA += 1
            MarcadorJug += 1
            print(MarcadorJug,"-",MarcadorIA)
        else:
            print("La IA elijio tijera!!! Perdiste esta ronda.")
            MarcadorIA += 1
            print(MarcadorJug,"-",MarcadorIA)
    if EleccionJug == 3: #Tijera
        if EleccionIA == 1:
            print("La IA elijio piedra!!! Perdiste esta ronda.")
            MarcadorIA += 1
            print(MarcadorJug,"-",MarcadorIA)
        elif EleccionIA == 3:
            print("La IA tambien elijio tijera!! Empate.")
            MarcadorIA += 1
            MarcadorJug += 1
            print(MarcadorJug,"-",MarcadorIA)
        else:
            print("La IA elijio papel!!! Ganaste esta ronda.")
            MarcadorJug += 1
            print(MarcadorJug,"-",MarcadorIA)
    Vueltas += 1
if MarcadorIA == MarcadorJug:
    print("El marcador final fue de",MarcadorJug,"-",MarcadorIA,". Por lo que el termino en empate!!")
elif MarcadorJug > MarcadorIA:
    print("El marcador final fue de",MarcadorJug,"-",MarcadorIA,". Por lo que ganaste!!")
else:
    print("El marcador final fue de",MarcadorJug,"-",MarcadorIA,". Por lo que perdiste!!")