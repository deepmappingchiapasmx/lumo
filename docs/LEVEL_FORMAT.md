# Formato de niveles de Lumo / Lumo Level Format

Los niveles del juego se definen en `index.html` dentro de la constante `LEVEL_DATA` (un arreglo JSON). Esto permite agregar o modificar mundos sin tocar la lógica del juego.

*English summary: Levels are defined as JSON in the `LEVEL_DATA` constant inside `index.html`. Each entry describes one world. Edit or append entries to create new worlds.*

## Estructura / Structure

```json
[
  {
    "name": "Prado de las Linternas",
    "theme": "meadow",
    "cols": 200,
    "rows": [
      "................................................................",
      "... (15 filas en total, una por línea de la cuadrícula) ..."
    ],
    "signs": [
      { "x": 6, "y": 12, "text": "Muévete con ← →  ·  Salta con ✕ / Espacio / OK" }
    ]
  }
]
```

### Campos

| Campo | Tipo | Descripción |
|---|---|---|
| `name` | string | Nombre del mundo, tal como se muestra en el mapa y en la introducción. |
| `theme` | string | Tema visual/musical. Valores actuales: `meadow`, `cave`, `sky`, `volcano`. Define paleta, fondo y música. |
| `cols` | number | Ancho del nivel en tiles (columnas). Debe coincidir con la longitud de cada fila en `rows`. |
| `rows` | string[] | La cuadrícula del nivel: exactamente 15 filas (de arriba `y=0` a abajo `y=14`). Cada fila es una cadena de `cols` caracteres. Cada carácter es un tile o una entidad (ver leyenda). |
| `signs` | {x,y,text}[] | Texto de los carteles de ayuda. Cada entrada debe apuntar a una celda que contenga `i` en `rows` (misma `x`, `y`). |

Notas:
- El tamaño de tile es de 40x40 px (constante `T` en el juego). La pantalla muestra 24x13.5 tiles.
- La fila 14 es la más baja (fondo del mundo). La fila 0 es el techo.
- Las coordenadas `x` (columna) y `y` (fila) son índices de tile, base 0, con origen en la esquina superior izquierda.

## Leyenda de caracteres / Tile legend

| Carácter | Significado | Notas |
|---|---|---|
| `.` | Vacío | Aire. |
| `#` | Suelo (superficie) | Sólido. Usa el aspecto "tierra con pasto" del tema. |
| `S` | Piedra / bloque sólido | Sólido. |
| `B` | Ladrillo rompible | Sólido; se rompe al golpearlo desde abajo. |
| `?` | Caja-runa con gema | Sólido; al golpearla suelta una gema y queda usada. |
| `P` | Caja-runa con premio | Sólido; suelta una bellota (vida) o fruta (poder) según la vida actual. |
| `*` | Caja-runa con fruta | Sólido; suelta siempre una Fruta Brasa (poder de chispas). |
| `U` | Caja usada | Sólido, ya vacía. |
| `D` | Puerta del jefe | Sólido; se abre al derrotar al Gólem (`Z`). |
| `L` | Lava | Peligro (daña al jugador). Se dibuja en la mitad inferior del tile. |
| `^` | Púas | Peligro. |
| `T` | Trampolín | Lanza al jugador hacia arriba al pisarlo. |
| `c` | Gema | Coleccionable (+puntos). |
| `O` | Linterna | Coleccionable especial: 3 por mundo, guardadas en el progreso. |
| `@` | Inicio del jugador | Punto de aparición. Debe haber exactamente 1 por nivel. |
| `C` | Farolito (checkpoint) | Punto de control; al tocarlo se activa y reapareces aquí. |
| `F` | Faro (meta) | Al tocarlo se completa el nivel. |
| `i` | Cartel de ayuda | Muestra el texto definido en `signs` para esta posición. |
| `g` | Musgón | Enemigo caminante; se derrota saltando encima. |
| `e` | Erizo | Enemigo con púas; NO se puede pisar (daña). Se salta por encima. |
| `b` | Murcielux | Enemigo volador; se derrota saltando encima. |
| `Z` | Gólem de Magma | Jefe. Camina, salta y al caer queda mareado: ahí se le puede pisar. 3 golpes. |
| `h` | Plataforma móvil horizontal | Se mueve de lado a lado. |
| `v` | Plataforma móvil vertical | Sube y baja. |
| `f` | Plataforma que se cae | Se cae poco después de pisarla y reaparece. |

## Cómo agregar un mundo nuevo / How to add a new world

1. Elige un `theme` existente (`meadow`, `cave`, `sky`, `volcano`) o agrega uno nuevo en el objeto `THEMES` de `index.html` (paleta de colores) y en `THEME_MUSIC` (música).
2. Dibuja tu mapa como 15 cadenas de igual longitud (`cols`). Usa `.` para el aire y la leyenda de arriba para colocar suelo, enemigos y objetos.
3. Agrega un objeto al arreglo `LEVEL_DATA` con `name`, `theme`, `cols`, `rows` y `signs`.
4. Verifica:
   - Cada fila tiene exactamente `cols` caracteres y hay exactamente 15 filas.
   - Hay un solo `@` y al menos un `F`.
   - Hay 3 linternas `O` (el juego soporta cualquier cantidad, pero la UI muestra 3).
   - Cada cartel `i` tiene una entrada correspondiente en `signs` con el mismo `x`,`y`.
5. Abre `index.html` en el navegador y prueba el mundo completo.

### Consejos de diseño

- El primer mundo debe enseñar una mecánica a la vez (ver mundo 1 como referencia).
- Mantén huecos saltables (el salto cubre ~4 tiles en horizontal y ~4 en vertical corriendo).
- Los enemigos con púas (`e`) deben tener espacio para saltarlos por encima.
- Coloca un `C` (checkpoint) a mitad de nivel y antes de secciones difíciles.
- Para un jefe, encierra la arena con suelo y usa `D` como puerta que se abre al vencerlo (ver mundo 4).

## Ejemplo mínimo (esqueleto)

```json
{
  "name": "Mi mundo",
  "theme": "meadow",
  "cols": 60,
  "rows": [
    "............................................................",
    "............................................................",
    "............................................................",
    "............................................................",
    "............................................................",
    "............................................................",
    "............................................................",
    "............................................................",
    "............................................................",
    "............................................................",
    "............................................................",
    "............................................................",
    "  @                      g        c   O   C            F   ",
    "############    ############################    ############",
    "############    ############################    ############"
  ],
  "signs": []
}
```

(Nota: las filas del ejemplo están abreviadas visualmente; en un nivel real cada fila debe medir exactamente `cols` caracteres.)
