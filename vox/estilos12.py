"""Estilos de edicion de los 12 videos de diciembre de 2026 (uno por video, todos distintos).

Cada estilo combina: letra (fuentes), como entra cada pieza (entrada), camara por plano (camaras),
transicion en cada corte (cortes), tratamiento del metraje (fondo), resalte, cartela, acabado
(grano, vineta, filtro, luces, particulas, cine) y la pieza propia del video (ver la clave «firma»,
que solo es una nota para el guion tecnico). Registro en vox/estilos.md.
"""

ESTILOS = {
    # IKEA: manual de instrucciones. Amable, redondeada, azul y amarillo. Mascara + marco flotante.
    "ikea": dict(nombre="manual", fuentes={"M Serif": "Nunito-Black.ttf", "M Black": "Nunito-Black.ttf"},
                 entrada="mascara", camaras=["empuje", "paneo", "fija", "grua"], cortes=["whip", "corte", "whip", "corte"],
                 fondo="marco", titulo="palabras", resalta="marcador", tinta="#FFDA1A", cartela="capas",
                 trans="cortina", colores=["#0058A3", "#FFDA1A", "#0058A3", "#FFDA1A", "#0B0C10"], grano=0.1,
                 firma="pasos numerados de montaje, flechas a trazos, tique de caja"),
    # Burger King: parrilla. Archivo Black en mayusculas, elastico, flash, chispas, duotono rojo.
    "burger": dict(nombre="parrilla", fuentes={"M Serif": "ArchivoBlack-Regular.ttf", "M Black": "ArchivoBlack-Regular.ttf"},
                   entrada="elastico", camaras=["empuje", "alejar"], cortes=["flash", "zoom"], fondo="duotono",
                   mayus=True, resalta="color", tinta="#FFB800", cartela="franja", trans="barrido",
                   colores=["#D62300", "#FFB800", "#502314"], particulas=True, luces=True, grano=0.16,
                   firma="tablon de menu oscuro con neon, margen por producto"),
    # Perfumes: lujo. Playfair, enfoque lento, zoom, luces doradas, poco movimiento.
    "perfumes": dict(nombre="lujo", fuentes={}, entrada="enfoque", camaras=["empuje", "orbita", "alejar"],
                     cortes=["zoom", "corte", "corte"], fondo="duotono", titulo="palabras", resalta="subraya",
                     tinta="#E8C77A", cartela="contorno", trans="zoom", luces=True, grano=0.08, vineta=0.45,
                     firma="etiqueta de precio colgante, desglose del frasco"),
    # Decathlon: deporte. Barrido, whip, pantalla partida azul, rapido.
    "decathlon": dict(nombre="deporte", fuentes={"M Serif": "Anton-Regular.ttf", "M Black": "ArchivoBlack-Regular.ttf"},
                      entrada="barrido", camaras=["paneo", "paneo", "grua"], cortes=["whip", "whip", "whipv"], fondo="partido",
                      mayus=True, resalta="marcador", tinta="#7AFF3D", cartela="franja", trans="barrido",
                      colores=["#0082C3", "#7AFF3D", "#0B0C10"], golpe=True, grano=0.12,
                      firma="marcador deportivo, lineas de velocidad"),
    # Ryanair: aeropuerto. Panel split-flap, metraje real de aeropuerto, flip, whip vertical.
    "ryanair": dict(nombre="aeropuerto", fuentes={"M Serif": "Poppins-Bold.ttf", "M Black": "Poppins-Black.ttf"},
                    entrada="flip", camaras=["grua", "empuje", "paneo"], cortes=["whipv", "zoom", "whipv"], fondo="clip",
                    resalta="marcador", tinta="#F1C933", cartela="capas", trans="cortina",
                    colores=["#073590", "#F1C933", "#073590", "#F1C933", "#0B0C10"], grano=0.1,
                    firma="panel de salidas split-flap, tarjeta de embarque (tique)"),
    # Shein: feed del movil. Redondeada, elastico, whip vertical, particulas rosas.
    "shein": dict(nombre="feed", fuentes={"M Serif": "Fredoka-SemiBold.ttf", "M Black": "Baloo2-ExtraBold.ttf"},
                  entrada="elastico", camaras=["grua", "fija", "empuje"], cortes=["whipv", "whipv", "flash"], fondo="marco",
                  resalta="marcador", tinta="#FF6FB0", cartela="franja", trans="cortina",
                  colores=["#111111", "#FF6FB0", "#FFFFFF", "#111111", "#FF6FB0"], particulas=True, grano=0.1,
                  firma="movil con feed infinito, notificaciones"),
    # Netflix: cine. Bandas negras, duotono rojo, enfoque, zoom, Archivo + Playfair.
    "netflix": dict(nombre="cine", fuentes={"M Black": "ArchivoBlack-Regular.ttf"}, entrada="enfoque",
                    camaras=["empuje", "alejar", "orbita"], cortes=["zoom", "flash", "corte"], fondo="duotono", cine=True,
                    titulo="palabras", resalta="color", tinta="#E50914", cartela="contorno", trans="zoom", luces=True,
                    grano=0.2, vineta=0.5, firma="carrusel de posters, bandas de cine"),
    # Embutidos: charcuteria. Old Standard (rotulo de tienda clasica), giro, calido.
    "embutidos": dict(nombre="charcuteria", fuentes={"M Serif": "OldStandard-Bold.ttf"}, entrada="giro",
                      camaras=["empuje", "paneo"], cortes=["corte", "whip"], fondo="clip", resalta="subraya", tinta="#FFB347",
                      cartela="capas", trans="barrido", colores=["#7A1E1E", "#FFB347", "#0B0C10"],
                      filtro="sepia(0.12) saturate(1.1)", grano=0.18, firma="etiqueta de precio de super, balanza"),
    # Glovo: mapa. Mapa de ciudad con ruta, amarillo-verde, elastico, whip.
    "glovo": dict(nombre="reparto", fuentes={"M Serif": "Baloo2-ExtraBold.ttf", "M Black": "Baloo2-ExtraBold.ttf"},
                  entrada="elastico", camaras=["paneo", "empuje", "grua"], cortes=["whip", "giro", "whip"], fondo="duotono",
                  resalta="marcador", tinta="#FFC244", cartela="franja", trans="barrido",
                  colores=["#FFC244", "#00A082", "#0B0C10"], grano=0.1, firma="ruta sobre plano de ciudad, movil de seguimiento"),
    # Vapeadores: neon. Morado y turquesa, humo (particulas), luces, flash.
    "vapers": dict(nombre="neon", fuentes={"M Serif": "MPLUSRounded1c-Black.ttf", "M Black": "MPLUSRounded1c-Black.ttf"},
                   entrada="enfoque", camaras=["orbita", "empuje", "paneo"], cortes=["flash", "giro", "flash"], fondo="duotono",
                   resalta="color", tinta="#3DF5E0", cartela="contorno", trans="zoom", particulas=True, luces=True,
                   grano=0.14, vineta=0.42, firma="rotulos de neon, calle de tiendas que se multiplican"),
    # Peluquerias: agenda. Quicksand, mascara, giro 3D en los cortes, luz suave.
    "peluquerias": dict(nombre="agenda", fuentes={"M Serif": "Quicksand-Bold.ttf", "M Black": "Fredoka-SemiBold.ttf"},
                        entrada="mascara", camaras=["empuje", "fija", "orbita"], cortes=["giro", "corte", "giro"], fondo="marco",
                        titulo="palabras", resalta="subraya", tinta="#FF8FA3", cartela="contorno", trans="cortina",
                        colores=["#2B1B2E", "#FF8FA3", "#F4F5F7", "#2B1B2E", "#FF8FA3"], grano=0.1,
                        firma="agenda semanal que se llena, calendario"),
    # Gimnasio: entrenamiento. Mapa de calor de enero, partido, barrido, flash, golpe.
    "gimnasio": dict(nombre="entreno", fuentes={"M Serif": "ArchivoBlack-Regular.ttf", "M Black": "Anton-Regular.ttf"},
                     entrada="barrido", camaras=["empuje", "grua", "paneo"], cortes=["whip", "flash", "whipv"], fondo="partido",
                     mayus=True, resalta="marcador", tinta="#FF5A1F", cartela="franja", trans="barrido",
                     colores=["#FF5A1F", "#0B0C10", "#FFFFFF"], golpe=True, grano=0.14,
                     firma="calendario mapa de calor (enero lleno, febrero vacio), barras de progreso"),
}


# objetos que cruzan la pantalla en los cortes (conectan escenas): los mas reconocibles de cada video
OBJETOS = {"ryanair": ["g_avion", "g_maleta"], "glovo": ["g_repartidor", "g_mochila"], "ikea": [], "decathlon": [], "burger": [],
           "perfumes": [], "shein": [], "netflix": [], "embutidos": [], "vapers": [], "peluquerias": [], "gimnasio": []}


def estilo(tema, objetos=None):
    e = dict(ESTILOS[tema])
    e.pop("firma", None)
    e.setdefault("profundidad", True)
    obs = objetos if objetos is not None else OBJETOS.get(tema, [])
    if obs:
        e["objetos"] = obs
        e.setdefault("cadaObjeto", 2)
    return e
