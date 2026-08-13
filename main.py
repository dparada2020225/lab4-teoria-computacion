# main.py
# Laboratorio 4 - Teoría de la Computación
# Lee un archivo con expresiones regulares (una por línea), construye el árbol
# de sintaxis, aplica el algoritmo de Thompson para obtener el AFN, dibuja el
# AFN y simula cadenas w indicando "sí" si w ∈ L(r), "no" en caso contrario.
#
# Uso:  python main.py [archivo_de_expresiones]
#       (por defecto usa expresiones.txt)

import os
import sys

from arbol import parsear
from thompson import construir_afn
from simulacion import simular
from dibujo import dibujar_afn

CARPETA_SALIDA = "salidas"


def procesar_expresion(indice, regex):
    print("\n" + "=" * 60)
    print(f"Expresión regular #{indice}:  r = {regex}")
    print("=" * 60)

    # 1. árbol de sintaxis
    arbol = parsear(regex)
    print(f"Árbol de sintaxis (recorrido): {arbol}")

    # 2. AFN por construcción de Thompson
    afn = construir_afn(arbol)
    print(f"Estados: {len(afn.estados)} | inicial: {afn.inicial} | "
          f"aceptación: {afn.aceptacion} | alfabeto: {{{', '.join(afn.alfabeto)}}}")

    # 3. dibujo del AFN (se guarda y se muestra en pantalla)
    nombre = os.path.join(CARPETA_SALIDA, f"afn_{indice}")
    ruta = dibujar_afn(afn, nombre, titulo=f"AFN de  {regex}", abrir=True)
    print(f"Imagen del AFN guardada en: {ruta}")

    # 4. simulación de cadenas
    print("\nSimulación — escribe una cadena w y presiona Enter.")
    print("  · Enter sin texto (o 'ε') prueba la cadena vacía")
    print("  · escribe :s para pasar a la siguiente expresión")
    while True:
        try:
            w = input("w = ").strip()
        except EOFError:
            return
        if w == ":s":
            return
        if w == "ε":
            w = ""
        acepta = simular(afn, w)
        mostrada = w if w else "ε"
        print(f"  w = {mostrada}  ∈ L({regex})?  ->  {'sí' if acepta else 'no'}")


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stdin.reconfigure(encoding="utf-8")
    except Exception:
        pass

    archivo = sys.argv[1] if len(sys.argv) > 1 else "expresiones.txt"
    if not os.path.exists(archivo):
        print(f"No se encontró el archivo: {archivo}")
        sys.exit(1)

    os.makedirs(CARPETA_SALIDA, exist_ok=True)

    with open(archivo, encoding="utf-8") as f:
        expresiones = [linea.strip() for linea in f if linea.strip()]

    print(f"Se leyeron {len(expresiones)} expresiones regulares de '{archivo}'.")

    for i, regex in enumerate(expresiones, start=1):
        try:
            procesar_expresion(i, regex)
        except ValueError as e:
            print(f"Error en la expresión '{regex}': {e}")

    print("\nListo: se procesaron todas las expresiones.")


if __name__ == "__main__":
    main()
