# Ejercicio 2 — Lema de Bombeo

> Rama `ejercicio2` · [Volver a `main`](https://github.com/dparada2020225/lab4-teoria-computacion/tree/main) · [Ir a `ejercicio1`](https://github.com/dparada2020225/lab4-teoria-computacion/tree/ejercicio1)

**Problema 2 (25%):** utilizar el **Lema de Bombeo** (*Pumping Lemma*) para demostrar que el siguiente lenguaje no es regular:

$$A = \lbrace yy \mid y \in \lbrace 0,1 \rbrace^* \rbrace$$

tomando como cadena $S = 0^P 1 0^P 1$, donde $P$ es la longitud de bombeo.

## Archivos

- [`ejercicio 2 lab 4.pdf`](./ejercicio%202%20lab%204.pdf) — demostración desarrollada a mano (con los casos trabajados sobre $P = 4$).

## Demostración

Supongamos, por contradicción, que $A$ es regular. Entonces existe una longitud de bombeo $P \geq 1$ tal que toda cadena de $A$ con longitud mayor o igual a $P$ puede escribirse como $S = xyz$ con:

1. $|xy| \leq P$
2. $|y| \geq 1$
3. $xy^iz \in A$ para todo $i \geq 0$

**Elección de la cadena.** Tomamos $S = 0^P 1 0^P 1$. Nótese que $S = yy$ con $y = 0^P 1$, por lo que $S \in A$, y $|S| = 2P + 2 \geq P$.

**Descomposición.** Sea $S = xyz$ cualquier descomposición que cumpla (1) y (2). Como los primeros $P$ símbolos de $S$ son todos `0`, la condición $|xy| \leq P$ obliga a que $x$ y $y$ estén dentro del primer bloque de ceros:

$$x = 0^a, \qquad y = 0^k \enspace (k \geq 1), \qquad z = 0^{P-a-k} 1 0^P 1$$

**Bombeo.** Tomamos $i = 2$:

$$S' = xy^2z = 0^{P+k} 1 0^P 1, \qquad |S'| = 2P + k + 2$$

Veamos que $S' \notin A$:

- **Caso $k$ impar:** $|S'| = 2P + k + 2$ es impar, y toda cadena de la forma $ww$ tiene longitud par. Por lo tanto $S' \notin A$.

- **Caso $k$ par:** si $S' = ww$, entonces $|w| = P + \tfrac{k}{2} + 1$. Como $S'$ termina en `1`, la segunda mitad $w$ termina en `1`; para que la primera mitad sea igual, el símbolo en la posición $P + \tfrac{k}{2} + 1$ de $S'$ también debería ser `1`. Pero los únicos `1` de $S'$ están en las posiciones $P + k + 1$ y $2P + k + 2$. Igualando:

$$P + \tfrac{k}{2} + 1 = P + k + 1 \iff k = 0$$

  lo cual contradice $|y| = k \geq 1$ (y la segunda posición es imposible porque $|w| < |S'|$). Por lo tanto $S' \notin A$.

**Conclusión.** En todos los casos $xy^2z \notin A$, lo que contradice la condición (3) del Lema de Bombeo. La suposición era falsa: el lenguaje **A = { yy : y ∈ {0,1}\* } no es regular**. ∎

## Autor

Denil José Parada — 24761
