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

## Jugar

- **PC:** abre `index.html` en Chrome o Edge. Conecta un mando y pulsa un botón (opcional).
- **TV por navegador:** `python servidor_tv.py` (o `Jugar_en_TV_navegador.bat`) y abre en la TV la dirección que muestra.
- **TV como app:** `Crear_App_TV.bat` genera `Lumo.wgt`; instálalo con Apps2Samsung (opción *Custom WGT*). Guía completa en [GUIA_TV.md](GUIA_TV.md).
- **Encontrar la TV en la red:** `python buscar_tv.py`.

Controles y reglas: ver [LEEME.md](LEEME.md).

## Estructura

```
index.html          # todo el juego (Canvas 2D + JS)
sprites/            # hojas de sprites PNG
TV_App/             # config.xml + icono para el paquete Tizen (.wgt)
servidor_tv.py      # servidor HTTP local para jugar desde la TV
buscar_tv.py        # localiza la TV en la red local
docs/arte/          # prompts usados para generar el arte con IA
```

## Arte

Los personajes y sprites son **originales** y se generaron con asistencia de IA a partir de los prompts de [docs/arte/](docs/arte/) (con indicaciones explícitas para no imitar personajes de otras franquicias). Se distribuyen bajo la misma licencia MIT del proyecto.

## English

**Lumo and the Kingdom of Lanterns** is a family-friendly 2D platformer written as a single HTML5 file. Open `index.html` in a browser to play (arrows + Space, or any gamepad). It can also be packaged as a Samsung Tizen TV app (`Crear_App_TV.bat` → `Lumo.wgt`). The UI is in Spanish; translations, new levels and accessibility improvements are welcome.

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
