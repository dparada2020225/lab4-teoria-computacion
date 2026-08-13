# simulacion.py
# Simulación del AFN: determina si w ∈ L(r) usando cerradura-ε y movimientos.

from arbol import EPSILON


def cerradura_epsilon(afn, estados):
    """Conjunto de estados alcanzables desde 'estados' usando solo transiciones ε."""
    pila = list(estados)
    resultado = set(estados)
    while pila:
        q = pila.pop()
        for destino in afn.transiciones.get(q, {}).get(EPSILON, set()):
            if destino not in resultado:
                resultado.add(destino)
                pila.append(destino)
    return resultado


def mover(afn, estados, simbolo):
    """Conjunto de estados alcanzables desde 'estados' consumiendo 'simbolo'."""
    resultado = set()
    for q in estados:
        resultado.update(afn.transiciones.get(q, {}).get(simbolo, set()))
    return resultado


def simular(afn, cadena):
    """True si la cadena es aceptada por el AFN."""
    actuales = cerradura_epsilon(afn, {afn.inicial})
    for simbolo in cadena:
        actuales = cerradura_epsilon(afn, mover(afn, actuales, simbolo))
        if not actuales:
            return False
    return afn.aceptacion in actuales
