print("Palabras Vocales")

import random


def generar_palabra():
    return ''.join(chr(random.randint(97, 122)) for _ in range(4))


def contar_vocales_dividir(matriz):
   
    if len(matriz) == 1 and len(matriz[0]) == 1:
        return 1 if tiene_vocal(matriz[0][0]) else 0

    n = len(matriz)

    
    if n == 1:
        mid = len(matriz[0]) // 2
        return (contar_vocales_dividir([matriz[0][:mid]]) +
                contar_vocales_dividir([matriz[0][mid:]]))

   
    mid = n // 2
    sup_izq = [fila[:mid] for fila in matriz[:mid]]
    sup_der = [fila[mid:] for fila in matriz[:mid]]
    inf_izq = [fila[:mid] for fila in matriz[mid:]]
    inf_der = [fila[mid:] for fila in matriz[mid:]]

    
    return (contar_vocales_dividir(sup_izq) +
            contar_vocales_dividir(sup_der) +
            contar_vocales_dividir(inf_izq) +
            contar_vocales_dividir(inf_der))


def tiene_vocal(palabra):
    vocales = {'a','e','i','o','u'}
    return any(letra in vocales for letra in palabra)


def main():
    n = int(input("Ingrese el tamaño de la matriz (por ejemplo 8): "))
    matriz = [[generar_palabra() for _ in range(n)] for _ in range(n)]

    print("\n--- MATRIZ GENERADA ---")
    for fila in matriz:
        print("  ".join(fila))

    total = contar_vocales_dividir(matriz)
    print(f"\nTotal de palabras con al menos una vocal: {total}")

main()