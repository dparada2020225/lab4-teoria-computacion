# arbol.py
# Parseo de una expresión regular a su árbol de sintaxis.
# Pasos: tokenizar -> insertar concatenación explícita (·) -> shunting yard (postfix) -> árbol.

EPSILON = "ε"
OPERADORES = {"|", "·", "*", "+", "?"}


class Nodo:
    """Nodo del árbol de sintaxis de la expresión regular."""

    def __init__(self, valor, izq=None, der=None):
        self.valor = valor  # símbolo (hoja) u operador: | · * + ?
        self.izq = izq
        self.der = der

    def es_hoja(self):
        return self.izq is None and self.der is None

    def __repr__(self):
        if self.es_hoja():
            return self.valor
        if self.der is None:
            return f"({self.izq}){self.valor}"
        return f"({self.izq}{self.valor}{self.der})"


def tokenizar(regex):
    """Convierte la cadena de la regex en una lista de tokens."""
    tokens = []
    for c in regex:
        if c.isspace():
            continue
        tokens.append(c)
    return tokens


def insertar_concatenacion(tokens):
    """Inserta el operador de concatenación explícito '·' donde aplica."""
    resultado = []
    for i, tok in enumerate(tokens):
        resultado.append(tok)
        if i + 1 < len(tokens):
            sig = tokens[i + 1]
            # concatena si: (símbolo, ')', '*', '+', '?')  seguido de  (símbolo, '(')
            if tok not in {"(", "|"} and sig not in {")", "|", "*", "+", "?"}:
                resultado.append("·")
    return resultado


def a_postfix(tokens):
    """Shunting yard: convierte los tokens (infix) a notación postfix."""
    precedencia = {"|": 1, "·": 2, "*": 3, "+": 3, "?": 3}
    salida = []
    pila = []
    for tok in tokens:
        if tok == "(":
            pila.append(tok)
        elif tok == ")":
            while pila and pila[-1] != "(":
                salida.append(pila.pop())
            if not pila:
                raise ValueError("Paréntesis desbalanceados")
            pila.pop()  # descarta '('
        elif tok in {"*", "+", "?"}:
            # operadores unarios postfix: van directo a la salida
            salida.append(tok)
        elif tok in {"|", "·"}:
            while pila and pila[-1] != "(" and precedencia.get(pila[-1], 0) >= precedencia[tok]:
                salida.append(pila.pop())
            pila.append(tok)
        else:
            # símbolo del alfabeto (incluye ε)
            salida.append(tok)
    while pila:
        if pila[-1] == "(":
            raise ValueError("Paréntesis desbalanceados")
        salida.append(pila.pop())
    return salida


def construir_arbol(postfix):
    """Construye el árbol de sintaxis a partir de la notación postfix."""
    pila = []
    for tok in postfix:
        if tok in {"*", "+", "?"}:
            if not pila:
                raise ValueError(f"Operador '{tok}' sin operando")
            hijo = pila.pop()
            pila.append(Nodo(tok, izq=hijo))
        elif tok in {"|", "·"}:
            if len(pila) < 2:
                raise ValueError(f"Operador '{tok}' sin operandos suficientes")
            der = pila.pop()
            izq = pila.pop()
            pila.append(Nodo(tok, izq=izq, der=der))
        else:
            pila.append(Nodo(tok))
    if len(pila) != 1:
        raise ValueError("Expresión regular mal formada")
    return pila[0]


def parsear(regex):
    """Regex (str) -> árbol de sintaxis (Nodo)."""
    tokens = tokenizar(regex)
    if not tokens:
        raise ValueError("Expresión regular vacía")
    tokens = insertar_concatenacion(tokens)
    postfix = a_postfix(tokens)
    return construir_arbol(postfix)
