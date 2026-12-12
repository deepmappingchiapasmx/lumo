# Prompt para ChatGPT — Lumo en Chiapas (mundos nuevos)

**Cómo usarlo**
1. En ChatGPT, adjunta `sprites/concepto_personajes.png` (para que respete el estilo de Lumo).
2. Pega el **MENSAJE 1** completo.
3. Después pide una imagen a la vez: *"Imagen 2"*, *"Imagen 3"*… (ChatGPT hace mejor una imagen por mensaje).
4. Guarda cada PNG con el **nombre exacto** en la carpeta indicada:
   - Fondos y mapa → `fondos\`
   - Tiles y enemigos → `sprites\`
5. Si alguna sale con otro tamaño o desalineada, guárdala igual: yo la recorto y ajusto.

---

## MENSAJE 1 (pegar completo)

Eres el director de arte de un videojuego de plataformas 2D llamado **"Lumo y el Reino de las Linternas"**. Te adjunto la hoja de concepto de los personajes que ya existen: respeta exactamente ese estilo (pixel art HD moderno tipo indie, contornos oscuros limpios, colores vivos, sombreado suave con luz desde arriba a la izquierda). El protagonista es **Lumo**, un pequeño zorro explorador con gafas de aviador y bufanda amarilla. **No lo redibujes**: ya existe.

Ahora el juego viaja por **Chiapas, México**. Cada mundo está inspirado en un lugar real de Chiapas, con su vegetación, rocas, agua, luz y fauna. Todo debe ser **original** (no copies otros videojuegos ni personajes conocidos) y **respetuoso**: no dibujes personas indígenas ni caricaturas culturales; si usas motivos decorativos, que sean florales genéricos inspirados en los bordados de los Altos de Chiapas, sin copiar diseños tradicionales concretos. Los animales emblemáticos y protegidos (quetzal, pavón, jaguar, guacamaya roja, mono aullador, tucán, tapir, garzas, mariposas) aparecen **solo en los fondos, como fauna amistosa**, nunca como enemigos.

### Los 6 mundos
| # | Mundo (carpeta/nombre corto) | Lugar real que lo inspira | Ambiente |
|---|---|---|---|
| 1 | Selva Lacandona (`selva`) | Selva Lacandona y las ruinas mayas de Palenque al fondo | Selva tropical húmeda, ceibas gigantes, lianas, helechos, cascadas pequeñas, luz verde y dorada |
| 2 | Grutas Mágicas (`grutas`) | Grutas de Rancho Nuevo y la Sima de las Cotorras | Cueva de piedra caliza con estalactitas, cristales azules, agua quieta; un rayo de luz entra por la sima con cotorras volando |
| 3 | Lagunas de Colores (`lagunas`) | Lagunas de Montebello y cascadas de Agua Azul | Mundo **acuático**: agua turquesa y azul intenso, bajo el agua con plantas, piedras redondeadas, pinos en la orilla, cascadas escalonadas color turquesa |
| 4 | Bosque de Niebla (`niebla`) | Reserva El Triunfo, Sierra Madre de Chiapas | Mundo de **cielo y nubes**: bosque nuboso con árboles cubiertos de musgo y bromelias, mar de nubes, plataformas de nube, quetzales y pavones a lo lejos |
| 5 | Cumbre del Tacaná (`tacana`) | Volcán Tacaná, la montaña más alta de Chiapas | Mundo de **hielo**: cumbre helada al amanecer, escarcha, carámbanos, rocas volcánicas con nieve, nubes por debajo (el hielo es exagerado a propósito para el juego) |
| 6 | Volcán Chichonal (`chichonal`) | Volcán Chichonal y su lago de cráter | Roca volcánica oscura, grietas de lava, vapor, el lago turquesa del cráter al fondo. Aquí vive el jefe ya existente: el Gólem de Magma |

### Enemigos (siempre 3 por mundo, con las mismas reglas)
- **Caminante** (se puede pisar): redondito, simpático-gruñón, sin nada puntiagudo encima.
- **Púas** (NO se puede pisar): SIEMPRE con púas o picos visibles y **acentos rojos brillantes** para avisar peligro.
- **Volador / nadador** (se puede pisar): se mueve en el aire o el agua, alas o aletas bien visibles.

| Mundo | Caminante | Púas | Volador / nadador |
|---|---|---|---|
| selva | Tejón (coatí) gruñón | Puercoespín tropical | Escarabajo volador verde metálico |
| grutas | *(ya existen: Musgón, Erizo de Cristal, Murcielux — no hacer)* | | |
| lagunas | Caracol de laguna | Cangrejo de pinzas espinosas | Pejelagarto nadador |
| niebla | Nubecilla gruñona | Bolita de cardo espinosa | Colibrí travieso |
| tacana | Bolita de escarcha con ojos | Carámbano andante | Copo de nieve gruñón |
| chichonal | Piedrita de lava | Erizo de brasas | Murciélago de ceniza |

### Reglas técnicas (muy importantes)
- PNG. Las hojas de sprites y los "cerca_" con **fondo 100 % transparente**.
- Hojas de sprites: **una sola fila horizontal**, cuadros de **64×64 px** exactos, sin separación ni bordes, cada elemento centrado y **apoyado en el borde inferior** de su cuadro, personajes mirando a la **DERECHA**.
- Fondos: **1920×1080 px**, y que el **borde izquierdo empalme perfecto con el derecho** (se repiten en bucle al avanzar).
- Nada de texto, letras, logotipos ni marcas de agua dentro de las imágenes.

### Lista de imágenes (te las pediré una por una)
**Imagen 1 — `concepto_chiapas.png`**: hoja de concepto con los 6 mundos (una viñeta de paisaje por mundo) y los 15 enemigos nuevos con su nombre debajo. (Esta es la única con texto permitido.)

**Imagen 2 — `mapa_chiapas.png`** (1920×1080, sin transparencia): mapa ilustrado del estado de Chiapas visto desde arriba, estilo libro de aventuras, con un camino punteado que une 6 lugares en este orden: Selva Lacandona (este) → Grutas (Altos, centro) → Lagunas de Montebello (sureste, frontera) → El Triunfo (Sierra Madre, suroeste) → Volcán Tacaná (extremo suroeste) → Volcán Chichonal (noroeste). Cada lugar marcado con un pequeño dibujo de su paisaje. Sin texto.

**Para cada mundo** (`selva`, `grutas`, `lagunas`, `niebla`, `tacana`, `chichonal`), en ese orden, 3 o 4 imágenes:
- **`fondo_<mundo>.png`** (1920×1080, sin transparencia): cielo o fondo lejano + montañas/paisaje lejano del lugar, colores suaves y algo desaturados para que no compitan con el juego. La mitad inferior más tranquila. Empalme izquierda-derecha.
- **`cerca_<mundo>.png`** (1920×1080, transparente): solo elementos cercanos en el **tercio inferior** (árboles, rocas, plantas, corales, carámbanos…), más oscuros y con más contraste. Arriba, todo transparente. Empalme izquierda-derecha.
- **`tiles_<mundo>.png`** (640×64, 10 cuadros de 64×64, transparente) en este orden exacto:
  0 bloque de suelo con superficie (pasto/musgo/nieve/arena… según el mundo) · 1 bloque de relleno de suelo · 2 bloque rompible · 3 caja brillante mágica con un símbolo de rama luminosa · 4 caja ya usada (apagada, gris) · 5 bloque sólido decorativo (piedra del mundo) · 6 líquido del mundo, sin bordes para repetirse (agua de río, agua de gruta, agua turquesa, nube densa, agua helada, lava) · 7 púas del mundo (peligro, con rojo) · 8 trozo de plataforma flotante · 9 trampolín del mundo (resorte, flor elástica, hongo, nube, bloque de hielo elástico, roca con vapor).
- **`enemigos_<mundo>.png`** (448×64, 7 cuadros de 64×64, transparente) — no para `grutas`:
  0–1 caminante caminando · 2 caminante aplastado (plano, ojos en X o mareado) · 3–4 púas caminando (con acentos rojos) · 5–6 volador/nadador moviendo alas o aletas.

Orden de pedidos: Imagen 3 = `fondo_selva`, 4 = `cerca_selva`, 5 = `tiles_selva`, 6 = `enemigos_selva`, 7 = `fondo_grutas`, 8 = `cerca_grutas`, 9 = `tiles_grutas`, 10 = `fondo_lagunas`, 11 = `cerca_lagunas`, 12 = `tiles_lagunas`, 13 = `enemigos_lagunas`, 14 = `fondo_niebla`, 15 = `cerca_niebla`, 16 = `tiles_niebla`, 17 = `enemigos_niebla`, 18 = `fondo_tacana`, 19 = `cerca_tacana`, 20 = `tiles_tacana`, 21 = `enemigos_tacana`, 22 = `fondo_chichonal`, 23 = `cerca_chichonal`, 24 = `tiles_chichonal`, 25 = `enemigos_chichonal`.

Confírmame que entendiste y empieza con la **Imagen 1**.

---

## Mensajes siguientes
Escribe solo: **"Imagen 2"**, luego **"Imagen 3"**, y así. Si una sale mal, pide: *"Repite la imagen N respetando 64×64 por cuadro, una sola fila, fondo transparente"*.
