# Prompt para ChatGPT — personajes y sprites de "Lumo y el Reino de las Linternas"

Copia todo lo que está entre las líneas y pégalo en ChatGPT. Guarda cada PNG que te dé en la carpeta `sprites/`, con el nombre exacto.

---

Eres un director de arte de videojuegos. Diseña personajes 100% ORIGINALES para un juego de plataformas 2D llamado "Lumo y el Reino de las Linternas". No deben parecerse a ningún personaje existente de Nintendo ni de otras franquicias (nada de fontaneros, gorras rojas con letra, hongos, tortugas con caparazón, tuberías ni princesas en castillos).

ESTILO: pixel art HD moderno (tipo indie actual), contornos limpios oscuros, colores vivos, sombreado suave con luz desde arriba a la izquierda. Fondo 100% TRANSPARENTE (PNG). Todos los fotogramas de una hoja en UNA sola fila horizontal, mismo tamaño, sin separación ni bordes, personaje centrado y apoyado en el borde inferior de cada fotograma, mirando a la DERECHA.

PERSONAJES (primero entrégame una hoja de concepto con los 6 personajes y sus colores, luego cada hoja de sprites por separado):
1. Lumo (héroe): pequeño zorro explorador, pelaje naranja, túnica verde azulada con cinturón café, gafas de aviador en la frente, bufanda amarilla brillante como una linterna.
   - hero_small.png: 8 fotogramas de 64x64 → 0 quieto, 1-3 correr, 4 saltar (subiendo), 5 cayendo, 6 agachado, 7 derrotado.
   - hero_big.png: los mismos 8 fotogramas a 64x128 (Lumo más alto y adulto).
   - hero_fire.png: igual que hero_big pero túnica roja con bordes dorados y un brillo de brasas.
2. Musgón: roca gris enojona con musgo verde encima, patitas cortas. musgon.png: 3 fotogramas 64x64 → 0-1 caminar, 2 aplastado (aplanado).
3. Erizo de Cristal: erizo morado con púas de cristal lila brillantes. erizo.png: 2 fotogramas 64x64 (caminar).
4. Bólido: escarabajo azul con pico amarillo que embiste. bolido.png: 3 fotogramas 64x64 → 0-1 caminar, 2 embistiendo (con líneas de velocidad).
5. Murcielux: murciélago morado con ojos que brillan amarillo como luciérnaga. murcielux.png: 2 fotogramas 64x64 (alas arriba / abajo).
6. Gólem de Magma (jefe): gólem de roca oscura con grietas de lava naranja y ojos amarillos. golem.png: 4 fotogramas 128x128 → 0-1 caminar, 2 saltando, 3 herido (parpadeo blanco).

OBJETOS: items.png, 5 fotogramas 64x64 → 0 Bellota Solar dorada (hace crecer), 1 Fruta Brasa roja con llama (da fuego), 2 Cometa estrella blanca-amarilla (invencibilidad), 3 libre, 4 Gema celeste facetada.

TERRENO: tiles.png, 10 fotogramas 64x64 → 0 suelo con pasto arriba, 1 tierra, 2 ladrillo, 3 caja-runa azul brillante con símbolo de rama, 4 caja usada gris, 5 bloque de piedra, 6 lava, 7 púas, 8 plataforma flotante, 9 libre.

Entrega cada hoja como PNG independiente con el nombre de archivo exacto indicado, respetando los tamaños en píxeles.

---

Nota: si un fotograma queda corrido, ajusta el lienzo en Photopea o Aseprite para que cada cuadro mida exactamente lo indicado. Los sprites que falten se siguen dibujando por código.
