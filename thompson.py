# thompson.py
# Construcción de Thompson: árbol de sintaxis -> AFN con transiciones ε.

from arbol import EPSILON, Nodo


class AFN:
    """Autómata Finito No determinista con un estado inicial y uno de aceptación."""

    def __init__(self):
        self.transiciones = {}  # estado -> {símbolo -> set(estados)}
        self.inicial = None
        self.aceptacion = None
        self._contador = 0

    def nuevo_estado(self):
        q = self._contador
        self._contador += 1
        self.transiciones.setdefault(q, {})
        return q

    def agregar_transicion(self, origen, simbolo, destino):
        self.transiciones.setdefault(origen, {}).setdefault(simbolo, set()).add(destino)

    @property
    def estados(self):
        return sorted(self.transiciones.keys())

    @property
    def alfabeto(self):
        simbolos = set()
        for trans in self.transiciones.values():
            simbolos.update(trans.keys())
        simbolos.discard(EPSILON)
        return sorted(simbolos)


def construir_afn(arbol):
    """Aplica el algoritmo de Thompson sobre el árbol y devuelve el AFN."""
    afn = AFN()
    inicio, fin = _thompson(arbol, afn)
    afn.inicial = inicio
    afn.aceptacion = fin
    return afn


def _thompson(nodo, afn):
    """Devuelve (estado_inicial, estado_final) del sub-AFN para este nodo."""
    if nodo.es_hoja():
        # símbolo del alfabeto o ε
        s = afn.nuevo_estado()
        f = afn.nuevo_estado()
        afn.agregar_transicion(s, nodo.valor, f)
        return s, f

    if nodo.valor == "·":  # concatenación
        s1, f1 = _thompson(nodo.izq, afn)
        s2, f2 = _thompson(nodo.der, afn)
        afn.agregar_transicion(f1, EPSILON, s2)
        return s1, f2

    if nodo.valor == "|":  # unión
        s = afn.nuevo_estado()
        s1, f1 = _thompson(nodo.izq, afn)
        s2, f2 = _thompson(nodo.der, afn)
        f = afn.nuevo_estado()
        afn.agregar_transicion(s, EPSILON, s1)
        afn.agregar_transicion(s, EPSILON, s2)
        afn.agregar_transicion(f1, EPSILON, f)
        afn.agregar_transicion(f2, EPSILON, f)
        return s, f

    if nodo.valor == "*":  # cerradura de Kleene
        s = afn.nuevo_estado()
        s1, f1 = _thompson(nodo.izq, afn)
        f = afn.nuevo_estado()
        afn.agregar_transicion(s, EPSILON, s1)
        afn.agregar_transicion(s, EPSILON, f)      # cero repeticiones
        afn.agregar_transicion(f1, EPSILON, s1)    # repetir
        afn.agregar_transicion(f1, EPSILON, f)
        return s, f

    if nodo.valor == "+":  # cerradura positiva (una o más)
        s = afn.nuevo_estado()
        s1, f1 = _thompson(nodo.izq, afn)
        f = afn.nuevo_estado()
        afn.agregar_transicion(s, EPSILON, s1)
        afn.agregar_transicion(f1, EPSILON, s1)    # repetir
        afn.agregar_transicion(f1, EPSILON, f)     # sin salto directo: mínimo una vez
        return s, f

    if nodo.valor == "?":  # opcional (cero o una)
        s = afn.nuevo_estado()
        s1, f1 = _thompson(nodo.izq, afn)
        f = afn.nuevo_estado()
        afn.agregar_transicion(s, EPSILON, s1)
        afn.agregar_transicion(s, EPSILON, f)      # cero apariciones
        afn.agregar_transicion(f1, EPSILON, f)
        return s, f

    raise ValueError(f"Operador desconocido: {nodo.valor}")
