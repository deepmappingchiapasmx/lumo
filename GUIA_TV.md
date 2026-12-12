# Lumo en tu Samsung TV — guía rápida

## 1. Encuentra tu TV
Doble clic en **Buscar_TV.bat**. Te dice la IP, el modelo, si admite mandos y si el Modo desarrollador está activo.

## 2. Instalar el juego como APP de la TV (recomendado)
Queda como icono en la TV, **no necesita el PC encendido** y responde mejor que el navegador.

1. **Modo desarrollador en la TV:** abre **Apps**, entra a ajustes de Apps y pulsa **1 2 3 4 5** en el control
   (si tu control no tiene números, usa el botón **123** para el teclado en pantalla).
   Pon *Developer mode* en **ON**, escribe la **IP de tu PC** (la muestra Buscar_TV.bat) y acepta. **Reinicia la TV** (apágala y desenchúfala 30 s).
2. **Descarga Apps2Samsung** (gratis): https://github.com/Apps2Samsung/Apps2Samsung/releases
3. Ábrelo en el PC, elige tu TV, selecciona **Custom WGT** y escoge **Lumo.wgt** de esta carpeta. Pulsa instalar.
   La primera vez puede pedirte iniciar sesión con una cuenta Samsung (para firmar la app para tu TV).
4. En la TV abre **Apps** y busca **Lumo**. Puedes moverlo a la barra de inicio.

Cuando cambies el juego o los sprites: doble clic en **Crear_App_TV.bat** y vuelve a instalar Lumo.wgt.

Plan B (si Apps2Samsung falla): Tizen Studio + extensiones *TV Extensions* y *Samsung Certificate Extension*,
crea un certificado Samsung para TV, conecta la TV en *Device Manager* y usa *Permit to install applications*;
luego `tizen package -t wgt -s TU_PERFIL -- TV_App` y `tizen install -n Lumo.wgt -t NOMBRE_TV`.

## 3. Alternativa sin instalar: navegador de la TV
Doble clic en **Jugar_en_TV_navegador.bat**, abre la app **Internet** de la TV, escribe la dirección que aparece
(con puerto 80 basta la IP, p. ej. `http://192.168.1.50`) y guárdala en **Favoritos**.
Para que la dirección no cambie, reserva la IP del PC en tu router (DHCP reservado).

## 4. Tu mando USB genérico
- **PC:** conéctalo y pulsa cualquier botón (el navegador no lo detecta hasta que pulsas uno).
- **TV:** conéctalo al USB de la TV. En la app suele funcionar mejor que en el navegador.
  Si no lo detecta, desconéctalo y vuelve a conectarlo con el juego ya abierto.
- Si un botón hace otra cosa: menú del juego **Configurar mando** y pulsa cada botón cuando te lo pida. Se guarda.
- Samsung tiene una lista de mandos compatibles; los genéricos baratos suelen ir, pero no está garantizado.

## 5. Sin lag: Modo Juego
**Configuración > Conexión > Administrador de dispositivos externos > Modo de juego: Activado**
(en algunos modelos está en Configuración > General). Reduce mucho el retraso entre botón y pantalla.
Si el modelo lo tiene, apaga también *Game Motion Plus* y *Mejora de movimiento*.
En el juego, *Gráficos: Automático* baja efectos solo si la TV no llega a 60 fps; *Máximo rendimiento* lo fuerza.

## 6. Menos publicidad y más velocidad
Los nombres cambian según el año del modelo; busca palabras parecidas.
- **Privacidad:** Configuración > General y privacidad (o Soporte) > Términos y privacidad / Opciones de privacidad:
  apaga **Servicios de información de visualización** y **Publicidad basada en intereses**; restablece el ID de anuncios (PSID).
- **Smart Hub:** apaga *Personalización de Smart Hub*, *Iniciar Smart Hub automáticamente* y *Ejecutar última app automáticamente*.
- **Samsung TV Plus:** si no lo usas, desactiva que se abra solo al encender.
- **Reconocimiento de voz / Bixby:** desactívalo si no lo usas (libera memoria).
- **Mantenimiento:** Configuración > Soporte > **Cuidado del dispositivo** > Iniciar / Administrar almacenamiento (borra caché);
  desinstala apps que no uses; actualiza el software.
- **Reinicio en frío** de vez en cuando: mantén el botón de encendido del control hasta que salga el logo de Samsung.
- **Cable de red** en vez de Wi-Fi si puedes.
- **Bloqueo de anuncios por DNS (opcional):** Configuración > General > Red > Estado de red > Configuración IP >
  DNS manual: `94.140.14.14` (AdGuard DNS). Bloquea muchos anuncios y rastreadores; si alguna app deja de funcionar,
  vuelve a DNS automático. Ojo: Samsung reactiva a veces estas opciones tras una actualización; revísalas.
