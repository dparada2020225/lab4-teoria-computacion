# dibujo.py
# Dibujo del AFN con Graphviz: estado inicial, estados adicionales,
# estado de aceptación y transiciones etiquetadas con su símbolo.

from graphviz import Digraph


def dibujar_afn(afn, nombre_archivo, titulo="", abrir=False):
    """Genera una imagen PNG del AFN y devuelve la ruta del archivo generado."""
    dot = Digraph(comment=titulo, format="png")
    dot.attr(rankdir="LR", label=titulo, labelloc="t", fontsize="20")

    # flecha de entrada al estado inicial
    dot.node("__inicio__", shape="none", label="", width="0", height="0")

    for q in afn.estados:
        if q == afn.aceptacion:
            dot.node(str(q), shape="doublecircle", style="filled", fillcolor="#c6f6c6")
        elif q == afn.inicial:
            dot.node(str(q), shape="circle", style="filled", fillcolor="#cce5ff")
        else:
            dot.node(str(q), shape="circle")

    dot.edge("__inicio__", str(afn.inicial), label="inicio")

    # agrupa transiciones paralelas (mismo origen y destino) en una sola flecha
    aristas = {}
    for origen, trans in afn.transiciones.items():
        for simbolo, destinos in trans.items():
            for destino in destinos:
                aristas.setdefault((origen, destino), []).append(simbolo)

    for (origen, destino), simbolos in sorted(aristas.items()):
        dot.edge(str(origen), str(destino), label=", ".join(sorted(simbolos)))

    ruta = dot.render(nombre_archivo, cleanup=True, view=abrir)
    return ruta
