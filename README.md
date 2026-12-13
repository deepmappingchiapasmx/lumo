# Lumo y el Reino de las Linternas

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) ![HTML5](https://img.shields.io/badge/HTML5-Canvas-E34F26) ![Smart TV](https://img.shields.io/badge/Samsung%20Tizen-TV-1428A0)

> Juego de plataformas 2D en **un solo archivo HTML** (Canvas + JavaScript, sin dependencias), jugable en PC con teclado o mando y en **Smart TV Samsung (Tizen)** con el control remoto.
> *A dependency-free 2D platformer in a single HTML file, playable in the browser (keyboard/gamepad) and on Samsung Tizen Smart TVs. English below.*

![Personajes de Lumo](sprites/concepto_personajes.png)

## Características

- Un solo `index.html` (~90 KB): sin motor, sin build, sin dependencias.
- Controles mínimos: **moverse y saltar**. Apto para niñas y niños; sin "game over" ni límite de tiempo.
- Enemigos (Musgón, Erizo, Murcielux), jefe (**Gólem de Magma**), objetos (Bellota Solar, Fruta Brasa), trampolines, plataformas móviles y agrietadas.
- 3 linternas escondidas por mundo, mapa con progreso y récords guardados.
- Compatible con teclado, mando (Gamepad API) y control remoto de TV.
- Sprites en PNG con *fallback*: si falta un sprite, se dibuja por código.
- Empaquetado como app **Tizen (.wgt)** para Smart TV Samsung.

## Instalación paso a paso

Lumo es **un solo archivo HTML**: no hay nada que instalar ni compilar para jugar en PC. Elige tu caso:

### Opción A · Jugar en tu PC (la más fácil, 2 minutos)

**Paso 1. Descarga el juego.** Abre <https://github.com/deepmappingchiapasmx/lumo>, pulsa el botón verde **Code → Download ZIP** (o entra directo a <https://github.com/deepmappingchiapasmx/lumo/archive/refs/heads/main.zip>).

**Paso 2. Descomprime el ZIP** (clic derecho → *Extraer todo…* en Windows; doble clic en macOS). Importante: no abras `index.html` desde dentro del ZIP; primero extráelo.

**Paso 3. Abre `index.html`** con **Google Chrome**, **Microsoft Edge** o **Firefox** (doble clic suele bastar; si se abre con otro programa, clic derecho → *Abrir con* → tu navegador).

**Paso 4. Juega.** Debe aparecer la pantalla de título de la captura. Pulsa **Enter** o **Espacio** sobre *JUGAR*. Si tienes mando USB/Bluetooth, conéctalo y pulsa un botón (el navegador no lo detecta hasta que lo haces).

![Pantalla de título](docs/capturas/01-pantalla-de-titulo.png)

### Opción B · Con servidor local (recomendado si quieres jugar desde la TV o el celular)

Necesitas [Python 3](https://www.python.org/downloads/) (en Windows marca *Add python.exe to PATH*).

```bash
git clone https://github.com/deepmappingchiapasmx/lumo.git      # o descarga el ZIP como en la Opción A
cd lumo
python servidor_tv.py 8080      # en Windows también: doble clic a Jugar_en_TV_navegador.bat
```

El programa imprime las direcciones, por ejemplo `http://localhost:8080` (en este equipo) y `http://192.168.x.x:8080` (para otro dispositivo de tu red). Ábrela en el navegador. Para cerrar el servidor pulsa **Ctrl + C**. Si no pasas número, intenta el puerto 80 y luego el 8080.

> Si desde la TV o el celular no conecta, permite **Python** en el Firewall de Windows (red privada).

### Opción C · Instalar como app en una Smart TV Samsung (Tizen)

1. **Encuentra tu TV** en la red: `python buscar_tv.py` (o doble clic a `Buscar_TV.bat`). Muestra IP, modelo y si el *Modo desarrollador* está activo.
2. **Activa el Modo desarrollador** en la TV: *Apps* → ajustes → pulsa **1 2 3 4 5** → *Developer mode* **ON** → escribe la **IP de tu PC** → reinicia la TV.
3. **Genera el paquete** (solo Windows 10/11, usa `tar`): doble clic en `Crear_App_TV.bat`. Crea `Lumo.wgt`. *(Si usas Linux/macOS, ver el issue "Script multiplataforma" o empaqueta con `zip` los archivos `config.xml`, `icon.png`, `index.html` y `sprites/` de `TV_App/` y renombra a `.wgt`.)*
4. **Instala el .wgt** con [Apps2Samsung](https://github.com/Apps2Samsung/Apps2Samsung/releases): elige tu TV → *Custom WGT* → `Lumo.wgt` → instalar.
5. En la TV abre **Apps** → **Lumo**.

Detalles, modo juego sin lag y trucos: [GUIA_TV.md](GUIA_TV.md). *Los pasos de TV están documentados leyendo los scripts; no se probaron con una TV física en esta revisión.*

### Verificar que funciona

- La pantalla de título aparece con el zorro Lumo y el menú *JUGAR / Configurar mando / Gráficos*.
- Al pulsar *JUGAR* se ve el **Mapa del Reino** y luego el nivel *Prado de las Linternas*.
- Si la pantalla queda en blanco, abre la consola del navegador (**F12**) y revisa la sección *Solución de problemas*.

## Primeros pasos: cómo se juega

**Controles**

| Acción | Teclado | Mando / TV |
| --- | --- | --- |
| Moverse | ← → (o A / D) | Cruceta o stick / flechas del control |
| Saltar / aceptar | ↑, Espacio, Z, X, Enter | Cualquier botón / OK |
| Pausa | P o Esc | Start / Atrás |
| Silenciar música | M | Botón azul |
| Configurar mando | C (en la pantalla de título) | — |

**1. Pantalla de título.** Elige *JUGAR*. En *Gráficos* puedes alternar Automático / Alta / Baja si tu equipo va lento.

![1. Título](docs/capturas/01-pantalla-de-titulo.png)

**2. Mapa del Reino.** Elige mundo con ← → y pulsa saltar para entrar. Al inicio solo está abierto el mundo 1; los demás se desbloquean al pasar el anterior. Arriba verás cuántas **linternas** llevas (3 escondidas por mundo, 12 en total).

![2. Mapa](docs/capturas/02-mapa-de-mundos.png)

**3. Inicio del nivel.** Aparece el nombre del mundo y tus 3 linternas por encontrar.

![3. Inicio de nivel](docs/capturas/03-inicio-de-nivel.png)

**4. Juega.** Mantén → para correr (Lumo acelera y salta más lejos) y salta sobre los enemigos: **pisa** al Musgón, **salta** al Erizo (¡tiene púas!). Recoge gemas, golpea cajas desde abajo y busca las linternas. Tienes **3 corazones**; si caes vuelves al último farolito (punto de control). No hay "game over" ni límite de tiempo.

![4. Jugando](docs/capturas/04-jugando.png)
![5. Avanzando por el nivel](docs/capturas/05-avanzando.png)

**5. Pausa.** Pulsa **P** o **Esc** para *Continuar*, *Empezar el mundo de nuevo* o *Volver al mapa*. Tu progreso y récords se guardan en el navegador (`localStorage`).

![6. Pausa](docs/capturas/06-menu-de-pausa.png)

*Capturas reales tomadas con Chrome (1280×720) sobre `index.html`.*

## Solución de problemas

| Síntoma | Solución |
| --- | --- |
| Al abrir `index.html` no pasa nada o se abre un editor de texto | Clic derecho → *Abrir con* → Chrome/Edge/Firefox. Primero extrae el ZIP. |
| Pantalla en blanco | Actualiza el navegador y pulsa **F12 → Consola** para ver el error; abre un [issue](https://github.com/deepmappingchiapasmx/lumo/issues) con ese texto. |
| No hay música/sonido | Los navegadores exigen una interacción: pulsa una tecla o haz clic. Revisa que no esté silenciado (**M**). |
| El mando no responde | Pulsa un botón con el juego abierto; si sigue sin responder, desconéctalo y conéctalo de nuevo, y usa *Configurar mando* en el título (tecla **C**). |
| Va a tirones | En el título cambia *Gráficos* a **Baja**; cierra otras pestañas; en la TV activa el *Modo juego*. |
| Los sprites se ven "dibujados con formas simples" | Falta alguna imagen de `sprites/`; el juego tiene un modo de respaldo. Verifica que descomprimiste **toda** la carpeta. |
| Desde la TV no conecta al servidor | Permite **Python** en el Firewall de Windows (red privada); PC y TV deben estar en la misma red; usa la IP que muestra el servidor. |
| *No pude abrir ningún puerto* | Ya hay otro servidor abierto; ciérralo o usa `python servidor_tv.py 8090`. |
| `Crear_App_TV.bat` falla | Requiere Windows 10/11 (usa `tar`). En otros sistemas, empaqueta manualmente (paso 3 de la Opción C). |
| Quiero borrar mi progreso | En el título elige la opción de borrar progreso, o borra los datos del sitio en el navegador. |

## English quick start

**Lumo and the Kingdom of Lanterns** is a dependency-free 2D platformer in a single HTML file.

1. Download the ZIP from <https://github.com/deepmappingchiapasmx/lumo/archive/refs/heads/main.zip> and **extract it**.
2. Open `index.html` in Chrome, Edge or Firefox. Press **Enter** on *JUGAR* (Play).
3. Move with **← →** (or A/D), jump with **↑ / Space / Z / Enter**, pause with **P / Esc**, mute with **M**. Gamepads work after pressing any button (configure with **C** on the title screen).
4. Optional local server (for TVs/phones on your network): `python servidor_tv.py 8080`, then open the printed address.
5. Samsung Tizen TV: enable *Developer mode*, run `Crear_App_TV.bat` (Windows) to build `Lumo.wgt`, install it with Apps2Samsung. See [GUIA_TV.md](GUIA_TV.md) (Spanish).

Troubleshooting: extract the ZIP first; if the screen is blank press **F12** and open an issue with the console error; no sound → press a key first (browser autoplay rules).

## Estructura

```
index.html          # todo el juego (Canvas 2D + JS)
sprites/            # hojas de sprites PNG
TV_App/             # config.xml + icono para el paquete Tizen (.wgt)
servidor_tv.py      # servidor HTTP local para jugar desde la TV
buscar_tv.py        # localiza la TV en la red local
docs/arte/          # prompts usados para generar el arte con IA
docs/capturas/      # capturas reales del juego
```

## Arte

Los personajes y sprites son **originales** y se generaron con asistencia de IA a partir de los prompts de [docs/arte/](docs/arte/) (con indicaciones explícitas para no imitar personajes de otras franquicias). Se distribuyen bajo la misma licencia MIT del proyecto.

## Roadmap

- [ ] Selector de idioma (español / inglés / tsotsil o tseltal) / Language selector.
- [ ] Mundos inspirados en Chiapas (ver `docs/arte/PROMPT_CHATGPT_CHIAPAS.md`).
- [ ] Editor de niveles en JSON / JSON level format & editor.
- [ ] Versión instalable como PWA (offline) / Installable PWA.
- [ ] Separar `index.html` en módulos sin perder el modo "un solo archivo" en la build.

## Contribuir · Contributing

¿Quieres ayudar? Revisa los issues marcados como [`good first issue`](https://github.com/deepmappingchiapasmx/lumo/issues?q=is%3Aopen+label%3A%22good+first+issue%22), lee [CONTRIBUTING.md](CONTRIBUTING.md) y abre un Pull Request. Las preguntas e ideas van en [Discussions](https://github.com/deepmappingchiapasmx/lumo/discussions). Este proyecto sigue el [Código de Conducta](CODE_OF_CONDUCT.md) (Contributor Covenant).

Want to help? Check the `good first issue` label, read CONTRIBUTING.md and open a Pull Request. Spanish and English are both welcome.

## Créditos · Credits

Creado por **Estanyol · Deep Mapping** — estudio de videomapping y arte audiovisual en San Cristóbal de las Casas, Chiapas, México.
🌐 [deepmapping-chiapas.mx](https://deepmapping-chiapas.mx) · ✉️ deepmapping.chiapas@gmail.com

## Licencia · License

**MIT** — ver [LICENSE](LICENSE).
