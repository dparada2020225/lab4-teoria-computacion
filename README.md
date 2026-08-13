# Ejercicio 1 — AFN por construcción de Thompson

> Rama `ejercicio1` · [Volver a `main`](https://github.com/dparada2020225/lab4-teoria-computacion/tree/main) · [Ir a `ejercicio2`](https://github.com/dparada2020225/lab4-teoria-computacion/tree/ejercicio2)

**Problema 1 (90%):** construir el AFN resultante de aplicar el algoritmo de Thompson al árbol de sintaxis de una expresión regular, mostrar su dibujo en pantalla y simular el AFN para reconocer cadenas.

El video de demostración está enlazado en el README de la rama [`main`](https://github.com/dparada2020225/lab4-teoria-computacion/tree/main).

## Descripción

El programa lee un archivo de texto (`expresiones.txt`) donde cada línea es una expresión regular. Por cada expresión `r`:

1. Se tokeniza y se convierte a notación postfix (shunting yard) para construir el **árbol de sintaxis**.
2. Se aplica el **algoritmo de Thompson** sobre el árbol para obtener el AFN con transiciones ε.
3. Se genera y muestra en pantalla una **imagen del AFN** (carpeta `salidas/`) señalando el estado inicial (azul), los estados adicionales, el estado de aceptación (verde, doble círculo) y las transiciones con sus símbolos.
4. Se **simula el AFN** con las cadenas `w` que el usuario ingrese: imprime `sí` si `w ∈ L(r)` y `no` en caso contrario.

Operadores soportados: `|` (unión), concatenación implícita, `*` (cerradura de Kleene), `+` (cerradura positiva), `?` (opcional), `ε` y paréntesis.

## Requisitos

- Python 3.10+
- [Graphviz](https://graphviz.org/download/) instalado y en el PATH (en Windows: `winget install graphviz` o el instalador oficial marcando "Add Graphviz to PATH")
- Paquete de Python:

```bash
pip install -r requirements.txt
```

## Ejecución

```bash
python main.py              # usa expresiones.txt
python main.py otro.txt     # o un archivo distinto
```

Por cada expresión el programa abre la imagen del AFN y luego pide cadenas `w`:

- Enter sin texto (o `ε`) prueba la cadena vacía
- `:s` pasa a la siguiente expresión

## Estructura del proyecto

| Archivo | Descripción |
|---|---|
| `main.py` | Punto de entrada: lectura del archivo, flujo por expresión |
| `arbol.py` | Tokenización, postfix (shunting yard) y árbol de sintaxis |
| `thompson.py` | Algoritmo de Thompson (árbol → AFN) |
| `simulacion.py` | Cerradura-ε, mover y simulación de cadenas |
| `dibujo.py` | Dibujo del AFN con Graphviz |
| `expresiones.txt` | Expresiones regulares de entrada |
| `test_lab.py` | Pruebas automáticas de aceptación/rechazo |

## Autor

Denil José Parada — 24761
