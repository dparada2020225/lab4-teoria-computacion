# Pruebas rápidas (no forman parte de la entrega interactiva)
from arbol import parsear
from thompson import construir_afn
from simulacion import simular

CASOS = {
    "(a*|b*)+": {
        "": True, "a": True, "b": True, "aaa": True, "bbb": True,
        "ab": True, "abab": True, "c": False, "abc": False,
    },
    "((ε|a)|b*)*": {
        "": True, "a": True, "b": True, "ab": True, "aabb": True, "c": False,
    },
    "(a|b)*abb(a|b)*": {
        "abb": True, "aabb": True, "abba": True, "babbab": True,
        "": False, "ab": False, "ba": False, "aab": False,
    },
    "0?(1?)?0*": {
        "": True, "0": True, "1": True, "01": True, "010": True,
        "0100": True, "00": True, "10": True, "11": False, "0101": False,
    },
}

fallos = 0
for regex, casos in CASOS.items():
    afn = construir_afn(parsear(regex))
    for w, esperado in casos.items():
        r = simular(afn, w)
        estado = "OK " if r == esperado else "FALLO"
        if r != esperado:
            fallos += 1
        print(f"{estado} {regex!r:24} w={w!r:10} -> {'sí' if r else 'no'} (esperado {'sí' if esperado else 'no'})")

print(f"\n{'TODO OK' if fallos == 0 else f'{fallos} fallos'}")
