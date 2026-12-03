# Estilo «lienzo» (Vox × Johnny Harris) — guía para rehacer un vídeo

Aprobado por el usuario el 2026-12-03 («si aplicalo y sigue») tras rechazar el estilo «libre denso»
(«esta edición no es de calidad. La manera de colocar los elementos y los efectos. No.»).

**Referencia obligatoria:** `vox/ryanair.py` (vídeo completo, 58 planos) y `vox/ryanair_jh.py` (la muestra
aprobada). Motor: `remotion/src/vox/video/lienzo.tsx`; helpers `L_*` y `G.lienzo` en `vox/planos.py`.
**No toques el motor** (lienzo.tsx, planos.py, Animado.tsx, base.tsx…): solo `vox/<tema>.py`. Si te falta algo,
resuélvelo con las piezas que hay o dilo en el informe.

## La gramática

- Fondo de **papel** con textura y una **cámara** que viaja por un lienzo grande (coordenadas de mundo; la
  pantalla es 1920×1080 cuando `z=1` y la cámara está en `x,y`). `cam=[dict(x,y,z), dict(p=k, dt, x, y, z, dur)]`.
- **Metraje a sangre sin oscurecer** (`abre(...)` en ryanair.py) para abrir, situar (rótulo de lugar · fecha,
  estilo Johnny Harris) o dar respiro. Texto blanco con `sombra=True`, `fijo=True`.
- Cada dato se **enseña como prueba**: recorte de prensa recreado (`L_recorte`, palabra clave `*así*` subrayada
  en amarillo cuando la voz la dice), barras (`L_barra`), tablas a trazo (`L_tabla`), líneas de tiempo
  (`L_traza` + `L_punto` + rótulos), cifra grande (`L_cifra`, cuenta sola salvo `fija=True`), ecuación
  (cifra + cifra = cifra con `L_circulo`), mapa (`L_mapa_espana`, `geo(lon, lat)`), debate a dos columnas,
  píldoras (`L_pildora`), nota a mano (`L_nota`), flechas (`L_flecha`).
- **Imagen real en cada plano de papel**: `L_archivo` (clip del stock en marco redondeado) o `L_foto`
  (capa `g_*` de `vox/media/<tema>/`, foto de estudio recortada). Solo gráficos sobre color es «muy pobre».
- Capítulos con `capitulo(...)` (metraje a sangre + «Parte N» + título con subrayado).
- Cierre: recapitulación que vuelve a enseñar las pruebas clave; última frase con titular grande.
- Plano medio 8–10 s, ninguno de más de ~25 s; 1 plano por párrafo, 2 si el párrafo es largo o cambia de idea.

## Prohibido (rechazado por el usuario)

Sellos torcidos, chips sueltos por todas partes, clip-art que cae, capas que se bambolean, metraje oscurecido o
borroso de fondo, rejilla en perspectiva, tarjetas de colores, iconos planos, recortes automáticos (rembg),
estilo doodle/stickman/toon/papel apilado. Nada rebota. Nada decorativo sin significado.

## Reglas de contenido (siempre)

- La imagen es **lo que dice la voz en ese momento**. Si no hay imagen del concepto, rótulo/píldora propia; nunca
  un objeto «parecido» (dijo «baño» y salía una mochila: rechazado).
- Cifras y fuentes: **solo** las de `<CARPETA>/locucion.txt`, `<CARPETA>/investigacion.md` y los `fuente=` del
  `<tema>.py` anterior (copia en `vox/flujo/viejos/`). No inventes. Estimaciones marcadas como tales. `fuente=` en
  cada plano con datos.
- **Dinero solo en euros** en pantalla. Si la voz dice dólares, no pongas la cifra en dólares en pantalla.
- Marcas solo como texto; nada de logos dibujados. Sin caras generadas de personas reales.
- No acusar a nadie no condenado (p. ej. Glovo: investigado, la Fiscalía pide juicio, el juez no ha decidido).
- **Metraje**: revisa con un fotograma (`ffmpeg -ss 2 -i clip -frames:v 1 -vf scale=480:270 x.jpg`, varios en
  mosaico con `tile`) **cada** clip que uses. Fuera: libreas/logos de otras marcas (aviones de Lufthansa,
  American…), contenido que no corresponde al nombre del fichero (muchos están mal etiquetados), famosos.
  El alias del clip tiene que coincidir con **un solo** fichero de las carpetas `medios` (usa el nombre completo
  con el número final si hace falta).

## Técnica (errores que ya cometí en Ryanair)

- Referencias de paso: `(párrafo, "trozo literal")` — el trozo tiene que estar en ese párrafo y dentro de un
  mismo fragmento de la voz (no cruces comas largas); si falla la aserción, acorta el trozo. `(párrafo, 0.3)` =
  fracción. Los pasos de un plano van en orden creciente.
- `dtMarca` **positivo** = retraso (fotogramas) del subrayado tras su paso.
- `L_foto(src, x, y, w)`: `y` es la **base** de la foto; las capas `g_*` suelen ser altas: maleta/monedas/reloj
  con `w` 140–260 o taparán todo. Mira siempre el fotograma.
- Al mover la cámara, lo que queda a medias en el borde queda feo: dale `sale=k` (se funde en el paso k) a lo que
  se va a cortar, o colócalo para que salga entero.
- `L_pildora` mide ≈ `tam × 0.55 × letras`; cuidado con que no se salga de pantalla ni pise otra.
- Etiquetas de mapa: separa las que están cerca (Barcelona/Reus se pisaban).
- Varios clips de fondo en un plano: el primero arranca en 0; los siguientes `("alias", paso)` con paso > 0.
- `fijo=True` = coordenadas de pantalla (no se mueve con la cámara).

## Pasos

1. `mkdir -p vox/flujo/viejos && cp vox/<tema>.py vox/flujo/viejos/<tema>_libre.py`.
2. Lee entera la locución (`<CARPETA>/locucion.txt`, párrafos sin líneas vacías numerados desde 0), la
   investigación y el `<tema>.py` viejo (MARCA, medios, `fuente=`, capas `g_*`, clips ya usados).
3. Escribe el nuevo `vox/<tema>.py` siguiendo la estructura de `vox/ryanair.py` (copia sus helpers `abre`,
   `capitulo` y lo que te sirva), con `G.relevo = False`, `estilo=dict(nombre="vox_jh_<tema>", cortes=["corte"], grano=0.06, vineta=0.2)`
   y `G.paleta = {...}` (la que te asignen). Cambia los recursos para que no sea igual que Ryanair (otras
   metáforas visuales, otros tipos de gráfico, otro ritmo de cámara).
4. `cd vox && python <tema>.py` (sin errores; mira «plano medio» y «mas largo»).
5. `bash flujo/mira.sh <tema> 0.3,0.92` y haz hojas grandes (4 columnas a 480 px, 24 por hoja, como en
   `flujo/m_ryanair/hoja_*.jpg`); **mira todas** y corrige solapes, cortes en el borde, planos vacíos, fotos que
   tapan, textos ilegibles, clips que no corresponden. Repite hasta que esté limpio.
6. **No hagas commit ni push ni lances renders**: el render en la nube lo lanza el agente principal.
   Informa: nº de planos, duración, clips descartados y por qué, dudas de datos.
