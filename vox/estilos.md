# Estilo de edición de cada vídeo

Cada vídeo cambia y mejora el montaje respecto al anterior para que el canal no parezca
contenido repetitivo. El estilo va en `Guion(..., estilo={...})` (planos.py) y llega al spec
como `marca.estilo` (tipo `Estilo` en `remotion/src/vox/video/base.tsx`).

Opciones: `fuentes` (familia → fichero de assets/fonts: cambia la letra de todo el vídeo),
`trans` (corte · barrido · cortina · zoom, en cartelas y planos con `trans=True`), `colores`,
`golpe` (empujón de entrada en cada corte), `resalta` (color · marcador · subraya), `mayus`,
`cartela` (capas · franja), `tinta`, `grano`, `vineta`, `filtro`.
Piezas nuevas (dic. 2026): `ticket` (tique de caja con dos columnas), `lineal` (estantería en la
que los productos caen y dejan un cartel), `circulo` (trazo a mano), `nota` (letra a mano).

| Vídeo | Letra títulos / cifras | Resalte | Transición | Cartela | Novedad |
|---|---|---|---|---|---|
| Mercadona, Primark, Chupa Chups y los 10 de nov. 2026 | Playfair / Poppins Black | color ámbar | corte seco | capas (número dorado) | — |
| Lidl vs Mercadona (dic. 2026) | Anton en mayúsculas / Archivo Black | marcador amarillo | barrido azul-amarillo-verde + golpe | franja inclinada | tique de caja comparado |
| Mercadona quitó marcas (dic. 2026) | (ver su guion técnico) | subrayado | cortina | capas | estantería que se vacía, anotaciones a mano |
