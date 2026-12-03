"""Perfumes · «Por qué Primor y Druni pueden vender el mismo perfume más barato que El Corte Inglés» — estilo «lienzo»
(Vox x Johnny Harris, remotion/src/vox/video/lienzo.tsx).

Recurso propio del tema: el FRASCO dibujado a trazo y desglosado en capas de coste (líquido, frasco y caja,
publicidad, IVA, tienda) como diagrama de etiquetas; el mismo frasco sirve de unidad para las ventas de Druni
(frascos que crecen) y vuelve en el cierre. Mapas de la península (Carlet, Málaga, Lugo, Alicante), rejillas de
100 casillas (Francia frente a España), la red de sociedades de Primor y los 127 puntos de Sephora.
La versión anterior («lujo», rechazada) está en vox/flujo/viejos/perfumes_libre.py. Fuentes: PERFUMES/notas.md.

    python perfumes.py      -> vox/perfumes.spec.json
"""
import math
from planos import *

MARCA = {"nombre": "PERFUMES", "color": "#8E2C48", "claro": "#F3ECF0", "oscuro": "#2A0E18", "acento": "#E9D8A6"}
G = Guion("perfumes", MARCA, medios=["parallax2/proyecto/stock_mercadona", "parallax2/proyecto/stock_farmacia",
                                     "parallax2/proyecto/stock_peluqueria", "parallax2/proyecto/stock_hotel",
                                     "parallax2/proyecto/stock_banco"],
          estilo=dict(nombre="vox_jh_perfumes", cortes=["corte"], grano=0.06, vineta=0.2))
G.relevo = False
G.paleta = dict(papel="#ECE5DA", rojo="#8E2C48", azul="#2F3E46", ama="#E9D8A6", serif="C Old", texto="#6B6155")
P = por_parrafos(G, "PERFUMES")


def _aplana(xs):
    for x in xs:
        if isinstance(x, list):
            yield from _aplana(x)
        else:
            yield x


def LZ(de, pasos, items, **k):
    """G.lienzo con las piezas aplanadas a cualquier profundidad (helpers que devuelven listas de listas)."""
    return G.lienzo(de, pasos, list(_aplana(items)), **k)

# metraje (nombre completo: un solo fichero)
TIENDAS, REBAJAS = "queue_people_waiting_shop_29", "price_tag_label_product_hand_60"
BOTES, ESPEJO = "hair_products_shelf_22", "woman_looking_mirror_20"
PASILLO, FACHADA = "supermarket_aisle_shelves_products_mercadona_interior_923", "mercadona_store_facade_street_entrance_951"
MONEDA1, CAJAS, DATAFONO = "euro_coin_spinning_white_140", "packaging_conveyor_rollers_cardboard_113", "card_terminal_payment_counter_105"
NAVE, LEYES, LIBRO = "warehouse_shelves_boxes_stacked_18", "law_books_35", "legal_text_book_pages_law_47"
MOVIL, CALLE, PUEBLO = "online_shopping_phone_hands_parcel_62", "city_street_shops_pedestrians_40", "spanish_town_street_old_buildings_36"
NOCHE, CUENTAS, PACTO = "empty_street_night_shop_lights_34", "hands_laptop_papers_calculator_charts_144", "handshake_deal_white_background_149"
ARCHIVO, LUJO, BILLETES = "folder_archive_documents_shelves_51", "hotel_lobby_chandelier_marble_5", "euro_banknotes_hanging_clips_139"
EMBOTELLA, MEZCLA, BOLSA, CAIDA = "bottling_line_factory_conveyor_112", "factory_worker_gloves_mixing_105", "stock_market_chart_screen_315", "declining_graph_red_screen_61"
CARROS, AEREO = "shopping_carts_supermarket_floor_shoppers_85", "illuminated_lettering_building_top_109"


def abre(de, pasos, clip, rotulo=None, sub=None, extra=(), fuente=None, clips=()):
    """Metraje a sangre sin oscurecer + rotulo abajo a la izquierda (Johnny Harris)."""
    it = []
    if rotulo:
        it += [L_rotulo(rotulo, 120, 900, a="i", tam=76, color="blanco", fijo=True, sombra=True, dt=8),
               L_traza([[122, 952], [122 + min(1500, 30 * len(rotulo)), 952]], color="ama", w=5, dt=16, dur=14, fijo=True)]
    if sub:
        it.append(L_texto(sub, 124, 994, a="i", color="blanco", fijo=True, sombra=True, dt=20))
    LZ(de, pasos, it + list(extra), fondo="clip", clips=[clip, *clips], fuente=fuente)


def capitulo(de, n, titulo, sub, clip, pasos=None):
    pasos = pasos or [de if isinstance(de, tuple) else (de, 0)]
    LZ(de, pasos, [
        L_pildora("Parte %d" % n, 120, 690, a="i", color="ama", tinta="tinta", tam=40, fijo=True, dt=4),
        L_titulo(titulo, 116, 820, a="i", tam=124, color="blanco", sombra=True, fijo=True, dt=8, marca=0, dtMarca=30),
        L_texto(sub, 124, 940, a="i", color="blanco", sombra=True, fijo=True, dt=22)],
       fondo="clip", clips=[clip])


# ------------------------------------------------------------------ el frasco a trazo y sus capas
# capas de abajo arriba: (nombre, % del precio orientativo, color). ESQUEMA con estimaciones del sector
# (líquido 3-8 %; publicidad x2-3 sobre líquido+frasco+caja; IVA 21 % = 17,4 % del precio final; el resto, la tienda).
CAPAS = [("Líquido", 5, "oro"), ("Frasco y caja", 10, "#B9AE9C"), ("Publicidad", 35, "azul"), ("IVA", 17, "#8A867F"), ("Tienda", 33, "rojo")]


def _rrect(x0, y0, x1, y1, r):
    pts = []
    for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        for j in range(5):
            a = math.radians(a0 + 22.5 * j)
            pts.append([round(cx + r * math.cos(a)), round(cy + r * math.sin(a))])
    return pts + [pts[0]]


def frasco(cx, base, w, h, p=0, dt=0, sale=None, color="tinta", lw=5, dur=30):
    """Frasco de perfume a trazo: cuerpo redondeado, cuello y tapon (tapon relleno)."""
    top = base - h
    cw, ch = w * 0.42, h * 0.16
    nw, nh = w * 0.24, h * 0.08
    tapon = [[cx - cw / 2, top - nh - ch], [cx + cw / 2, top - nh - ch], [cx + cw / 2, top - nh], [cx - cw / 2, top - nh]]
    return [L_traza(_rrect(cx - w / 2, top, cx + w / 2, base, max(8, w * 0.06)), p=p, dt=dt, sale=sale, color=color, w=lw, dur=dur),
            L_traza([[cx - nw / 2, top], [cx - nw / 2, top - nh], [cx + nw / 2, top - nh], [cx + nw / 2, top]], p=p, dt=dt + dur * 0.6, sale=sale, color=color, w=lw, dur=10),
            L_mancha(tapon, p=p, dt=dt + dur * 0.8, sale=sale, color=color)]


def capa(cx, base, w, h, k, p=0, dt=0, sale=None, op=0.92, color=None):
    """Banda k del frasco (de abajo arriba) rellena segun CAPAS."""
    pad = max(6, w * 0.03)
    H = h - 2 * pad
    a = sum(c[1] for c in CAPAS[:k])
    b = a + CAPAS[k][1]
    y0, y1 = base - pad - H * a / 100, base - pad - H * b / 100
    x0, x1 = cx - w / 2 + pad, cx + w / 2 - pad
    return L_mancha([[x0, y1], [x1, y1], [x1, y0], [x0, y0]], p=p, dt=dt, sale=sale, color=color or CAPAS[k][2], op=op)


def ycapa(base, h, k, w=520):
    pad = max(6, w * 0.03)
    H = h - 2 * pad
    a = sum(c[1] for c in CAPAS[:k])
    return base - pad - H * (a + CAPAS[k][1] / 2) / 100


def guia(x0, y0, x1, y1, p=0, dt=0, sale=None):
    """Linea de etiqueta: sale horizontal del frasco y quiebra hasta la etiqueta."""
    return L_traza([[x0, y0], [x0 + 40, y0], [x1 - 16, y1]], p=p, dt=dt, sale=sale, color="tinta", w=2, dur=12)


def tick(x, y, p=0, dt=0, color="azul"):
    return L_traza([[x - 36, y], [x - 8, y + 28], [x + 40, y - 34]], p=p, dt=dt, w=10, color=color, dur=10)


def tacha(x, y, p=0, dt=0, s=34):
    return [L_traza([[x - s, y - s], [x + s, y + s]], p=p, dt=dt, w=9, color="rojo", dur=8),
            L_traza([[x + s, y - s], [x - s, y + s]], p=p, dt=dt + 6, w=9, color="rojo", dur=8)]


# frasco grande de los planos del coste (mismas coordenadas en todos: continuidad)
FX, FB, FW, FH = 600, 980, 520, 600
QUIETO = -60   # dt negativo: la pieza ya esta dibujada al entrar al plano

HEM = "Problemas Millonarios · Hemeroteca"
KANTAR = "Worldpanel by Numerator (antes Kantar) vía elEconomista"

# ============================================================ 0-4 · la mayor perfumeria de Espana
LZ(0, [(0, 0), (0, "seguramente pienses"), (0, "O en Séfora"), (0, "O en esa tienda")], [
    L_rotulo("¿La mayor perfumería de España?", 120, 170, a="i", tam=84, color="blanco", fijo=True, sombra=True, dt=6),
    L_traza([[122, 226], [1080, 226]], color="ama", w=5, dt=16, dur=16, fijo=True),
    L_pildora("¿El Corte Inglés?", 124, 760, a="i", p=1, color="azul", tam=46, fijo=True),
    L_pildora("¿Sephora?", 124, 860, a="i", p=2, color="azul", tam=46, fijo=True),
    L_pildora("¿La tienda de tu barrio?", 124, 960, a="i", p=3, color="rojo", tam=46, fijo=True)],
   fondo="clip", clips=[TIENDAS, (REBAJAS, 3)])

LZ(1, [(1, 0), (1, "Según los datos"), (1, "fue Mercadona"), (1, "Con el dieciséis")], [
    L_rotulo("Pues no", 960, 180, tam=130, color="rojo"),
    L_recorte("El primer vendedor de perfumes de España en 2025 es un supermercado: *Mercadona*", 960, 640, w=1140, tam=62, marca=2, dtMarca=6, rot=-1.2, p=1,
              cabecera=HEM, fecha="2026", fuente=KANTAR, lineas=3),
    L_cifra("16,2 %", 2600, 380, p=3, tam=240, color="rojo"),
    L_texto("de la venta de perfume en España · 2025", 2600, 530, p=3, dt=10),
    L_archivo(2600, 830, w=720, c=0, p=3, dt=4)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=1, x=960, y=600, z=1.0, dur=24), dict(p=3, x=2600, y=600, z=1.0, dur=32)],
   clips=[PASILLO], fuente=KANTAR)

CUOTAS = [("Mercadona", 16.2, "rojo"), ("Druni", 8.9, "azul"), ("Carrefour", 8.2, "#8A867F"), ("Primor", 7.8, "azul"), ("El Corte Inglés", 4.1, "tinta")]
LZ(2, [(2, 0), (2, "Y en quinto")], [
    L_texto("Cuota de la venta de perfume en España · 2025", 560, 230, a="i"),
    [L_barra(560, 330 + 130 * j, round(62 * v), p=1 if j == 4 else 0, dt=0 if j == 4 else 4 + 16 * j, color=c, etiqueta=n,
             valor=("%.1f %%" % v).replace(".", ","), h=64) for j, (n, v, c) in enumerate(CUOTAS)],
    L_circulo(780, 850, 240, 60, p=1, dt=18),
    L_foto("g_edificio", 1400, 920, 300, p=1, dt=10),
    L_nota("quinto", 980, 950, p=1, dt=26, tam=56)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=1, x=980, y=600, z=1.04, dur=26)], fuente=KANTAR)

LZ(3, [(3, 0), (3, "El Corte Inglés es dueño"), (3, "El gran rival")], [
    L_rotulo("Lo curioso", 960, 150, tam=80),
    L_pildora("El Corte Inglés", 500, 330, p=1, color="azul", tam=48),
    L_foto("g_edificio", 500, 720, 520, p=1, dt=6),
    L_pildora("Sephora España", 1400, 250, p=1, dt=8, color="rojo", tam=44),
    L_tabla(1100, 310, 2, 1, 300, 220, p=1, dt=10, color="tinta", w=3),
    L_mancha([[1100, 310], [1400, 310], [1400, 530], [1100, 530]], p=1, dt=24, color="azul", op=0.85),
    L_rotulo("50 %", 1250, 420, p=1, dt=30, tam=80, color="papel"),
    L_rotulo("50 %", 1550, 420, p=1, dt=34, tam=80, color="gris"),
    L_flecha([[790, 330], [1080, 400]], p=1, dt=16, w=5),
    L_nota("son, en parte, la misma empresa", 1380, 680, p=2, tam=58)],
   cam=[dict(x=960, y=470, z=1.04), dict(p=2, x=960, y=540, z=1.0, dur=26)], fuente="Alimarket")

LZ(4, [(4, 0), (4, "¿Y cómo han"), (4, "Para entenderlo")], [
    L_mapa_espana(),
    L_punto(*geo(-0.52, 39.23), dt=20), L_rotulo("Carlet", geo(-0.52, 39.23)[0] - 30, geo(-0.52, 39.23)[1] - 10, a="d", dt=20, tam=50),
    L_pildora("Druni", geo(-0.52, 39.23)[0] + 40, geo(-0.52, 39.23)[1] - 60, a="i", dt=26, color="rojo", tam=40),
    L_punto(*geo(-4.42, 36.72), dt=34), L_rotulo("Málaga", geo(-4.42, 36.72)[0] - 30, geo(-4.42, 36.72)[1] + 50, a="d", dt=34, tam=50),
    L_pildora("Primor", geo(-4.42, 36.72)[0] + 40, geo(-4.42, 36.72)[1] - 40, a="i", dt=40, color="rojo", tam=40),
    L_titulo("¿El mismo perfume, de la misma marca, *más barato*?", 1190, 300, a="i", tam=66, ancho=680, marca=0, dtMarca=110, fijo=True, dt=6),
    L_pildora("¿Y ganar a los gigantes?", 1194, 560, a="i", p=1, color="azul", tam=40, fijo=True),
    L_archivo(1520, 830, w=600, c=0, p=2, fijo=True),
    L_nota("hay que abrir el frasco", 1520, 1040, p=2, dt=10, tam=50, fijo=True)],
   cam=[dict(x=1250, y=600, z=0.75), dict(p=0, dt=30, x=1240, y=610, z=0.78, dur=90)],
   clips=[BOTES])

# ============================================================ 5-12 · parte 1: abre el frasco
capitulo(5, 1, "Abre *el frasco*", "Lo que hay dentro", ESPEJO)

LZ((5, "Cuánto cuesta"), [(5, "Cuánto cuesta"), (6, 0), (6, "Las marcas no"), (6, "Pero hay")], [
    frasco(FX, FB, FW, FH),
    L_rotulo("?", FX, 690, dt=30, tam=300, color="gris"),
    L_titulo("¿Cuánto cuesta de verdad *el líquido*?", 1000, 260, a="i", tam=74, ancho=820, marca=0, dtMarca=40, dt=6),
    L_pildora("No hay cifra oficial", 1004, 470, a="i", p=1, color="rojo", tam=44),
    L_texto("Las marcas no la publican", 1004, 560, a="i", p=2),
    L_archivo(1480, 860, w=580, c=0, p=3),
    L_nota("solo hay estimaciones", 1000, 630, a="i", p=3, dt=8, tam=54)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=1, x=990, y=580, z=1.03, dur=40)],
   clips=[BOTES])

LZ(7, [(7, 0), (7, "el líquido costaría"), (7, "Entre el tres")], [
    frasco(FX, FB, FW, FH, dt=QUIETO),
    L_pildora("Perfume de diseñador · 120 €", 1004, 250, a="i", color="azul", tam=44, dt=6),
    capa(FX, FB, FW, FH, 0, p=1),
    guia(FX + FW / 2, ycapa(FB, FH, 0), 1004, 900, p=1, dt=6),
    L_cifra("3,60–9,60 €", 1004, 880, a="i", p=1, dt=10, tam=96, color="oro", fija=True),
    L_texto("el líquido, según el blog de una marca", 1008, 960, a="i", p=1, dt=16),
    L_cifra("3–8 %", 1004, 560, a="i", p=2, tam=170, color="rojo", fija=True),
    L_texto("del precio", 1008, 680, a="i", p=2, dt=8),
    L_foto("g_moneda", 1680, 700, 200, p=2, dt=10)],
   cam=[dict(x=960, y=580, z=1.0), dict(p=1, x=990, y=640, z=1.05, dur=26)],
   fuente="Premiere Peau, blog de una marca de perfumería (estimación)")

LZ(8, [(8, 0), (8, "cincuenta y cinco"), (8, "rondaría")], [
    L_texto("Otra estimación · web de cupones Picodi", 960, 170),
    frasco(500, 880, 300, 360, p=1),
    capa(500, 880, 300, 360, 0, p=1, dt=24),
    L_pildora("Perfume de 55 €", 500, 330, p=1, dt=6, color="azul", tam=46),
    L_flecha([[760, 700], [1080, 700]], p=2, w=5),
    L_cifra("≈ 1 €", 1450, 340, p=2, dt=6, tam=200, color="oro"),
    L_texto("de líquido", 1450, 470, p=2, dt=12),
    L_archivo(1450, 760, w=540, c=0, p=2, dt=8)],
   cam=[dict(x=960, y=540, z=1.0)],
   clips=[MONEDA1], fuente="Picodi (estimación)")

ETQ = 1004   # columna de etiquetas de las capas
LZ(9, [(9, 0), (9, "Pagas el frasco"), (9, "Pagas la publicidad")], [
    L_titulo("Entonces, *¿qué pagas?*", 1004, 200, a="i", tam=70, marca=0, dtMarca=12),
    frasco(FX, FB, FW, FH, dt=QUIETO), capa(FX, FB, FW, FH, 0, dt=QUIETO),
    guia(FX + FW / 2, ycapa(FB, FH, 0), ETQ, 1010, dt=QUIETO), L_pildora("Líquido", ETQ, 1010, a="i", color="oro", tinta="tinta", tam=36, dt=QUIETO),
    capa(FX, FB, FW, FH, 1, p=1),
    guia(FX + FW / 2, ycapa(FB, FH, 1), ETQ, 910, p=1, dt=6), L_pildora("Frasco y caja", ETQ, 910, a="i", p=1, dt=10, color="#B9AE9C", tinta="tinta", tam=36),
    L_archivo(1500, 520, w=520, c=0, p=1, dt=4),
    capa(FX, FB, FW, FH, 2, p=2),
    guia(FX + FW / 2, ycapa(FB, FH, 2), ETQ, 760, p=2, dt=6), L_pildora("Publicidad", ETQ, 760, a="i", p=2, dt=10, tam=40),
    L_cifra("× 2–3", 1310, 760, a="i", p=2, dt=20, tam=86, color="azul", fija=True),
    L_texto("lo que cuestan juntos perfume, frasco y caja", ETQ + 4, 830, a="i", p=2, dt=28, tam=22)],
   cam=[dict(x=960, y=600, z=1.0), dict(p=2, x=960, y=580, z=1.0, dur=24)],
   clips=[CAJAS], fuente="Premiere Peau · Picodi (estimaciones)")

LZ(10, [(10, 0), (10, "Y pagas el margen")], [
    frasco(FX, FB, FW, FH, dt=QUIETO), [capa(FX, FB, FW, FH, k, dt=QUIETO) for k in range(3)],
    [guia(FX + FW / 2, ycapa(FB, FH, k), ETQ, yy, dt=QUIETO) for k, yy in ((0, 1010), (1, 910), (2, 760))],
    L_pildora("Líquido", ETQ, 1010, a="i", color="oro", tinta="tinta", tam=36, dt=QUIETO),
    L_pildora("Frasco y caja", ETQ, 910, a="i", color="#B9AE9C", tinta="tinta", tam=36, dt=QUIETO),
    L_pildora("Publicidad", ETQ, 760, a="i", tam=40, dt=QUIETO),
    capa(FX, FB, FW, FH, 3, dt=4),
    guia(FX + FW / 2, ycapa(FB, FH, 3), ETQ, 630, dt=10), L_pildora("IVA 21 %", ETQ, 630, a="i", dt=14, color="#8A867F", tam=40),
    L_cifra("20,83 €", 1290, 630, a="i", dt=22, tam=70, color="tinta", fija=True),
    L_texto("de 120 € · cuenta nuestra", 1294, 690, a="i", dt=28, tam=22),
    capa(FX, FB, FW, FH, 4, p=1),
    guia(FX + FW / 2, ycapa(FB, FH, 4), ETQ, 480, p=1, dt=6), L_pildora("Margen de la tienda", ETQ, 480, a="i", p=1, dt=10, color="rojo", tam=40),
    L_nota("«enorme»", 1510, 490, a="i", p=1, dt=22, tam=60),
    L_archivo(1600, 250, w=440, c=0, dt=6),
    L_texto("Esquema orientativo · estimaciones del sector", FX, 180, dt=30, tam=20)],
   cam=[dict(x=1000, y=600, z=0.98), dict(p=1, x=1000, y=560, z=1.0, dur=24)],
   clips=[DATAFONO], fuente="Premiere Peau · Picodi (estimaciones) · IVA: cuenta nuestra")

LZ(11, [(11, 0), (11, "Unos pocos euros")], [
    frasco(FX, FB, FW, FH, dt=QUIETO), [capa(FX, FB, FW, FH, k, dt=QUIETO, op=0.5 if k else 0.95) for k in range(5)],
    L_titulo("El líquido: *un solo dígito*", 1000, 330, a="i", tam=72, ancho=820, marca=0, dtMarca=30, sale=1),
    L_texto("del precio del frasco", 1004, 450, a="i", dt=10, sale=1),
    L_circulo(FX, ycapa(FB, FH, 0), 320, 46, dt=20),
    L_flecha([[1000, 860], [FX + 340, ycapa(FB, FH, 0) - 6]], p=1, w=5),
    L_nota("unos pocos euros", 1010, 820, a="i", p=1, dt=10, tam=60),
    L_texto("en un frasco de más de 100 €", 1016, 900, a="i", p=1, dt=20),
    L_foto("g_moneda", 1560, 1060, 140, p=1, dt=24)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=1, x=1000, y=680, z=1.04, dur=30)],
   fuente="Premiere Peau · Picodi (estimaciones)")

LZ(12, [(12, 0), (12, "Espacio para la marca"), (12, "Y para que una tienda")], [
    L_texto("Lo que cuesta fabricarlo", 300, 300, a="i"),
    L_barra(300, 370, 150, color="oro", h=70),
    L_texto("Lo que pagas", 300, 480, a="i", dt=10),
    L_barra(300, 550, 1320, color="tinta", h=70, dt=10),
    L_mancha([[470, 335], [1620, 335], [1620, 405], [470, 405]], dt=40, color="ama", op=0.95),
    L_rotulo("Muchísimo espacio", 1045, 372, dt=46, tam=50, color="rojo"),
    L_pildora("Marca", 500, 720, p=1, color="azul", tam=44, sale=2),
    L_pildora("Publicidad", 900, 720, p=1, dt=10, color="azul", tam=44, sale=2),
    L_pildora("Tienda", 1300, 720, p=1, dt=20, color="rojo", tam=44, sale=2),
    L_texto("Ganar un poco menos por frasco…", 260, 1060, a="i", p=2),
    frasco(330, 1360, 80, 110, p=2, dt=6, lw=4, dur=14), capa(330, 1360, 80, 110, 0, p=2, dt=16),
    L_flecha([[450, 1300], [600, 1300]], p=2, dt=24, w=5),
    [frasco(680 + 110 * (j % 5), 1250 + 170 * (j // 5), 70, 96, p=2, dt=14 + 2 * j, lw=3, dur=10) for j in range(10)],
    L_nota("…a cambio de vender muchos más", 560, 1505, a="i", p=2, dt=30, tam=54),
    L_archivo(1520, 1290, w=560, c=0, p=2, dt=10)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=1, x=960, y=560, z=1.0, dur=20), dict(p=2, x=960, y=1270, z=1.0, dur=30)],
   clips=[NAVE])

# ============================================================ 13-18 · parte 2: quien puede venderlo
capitulo(13, 2, "Quién *puede venderlo*", "La sentencia de 2017", LEYES)

LZ((13, "Porque las marcas"), [(13, "Porque las marcas"), (13, "Y los tribunales")], [
    L_circulo(760, 560, 470, 320, dur=30, color="tinta", w=4),
    [L_foto("g_tienda", 560 + 200 * j, 640, 170, dt=12 + 6 * j) for j in range(3)],
    L_pildora("Tiendas autorizadas", 760, 760, dt=30, color="azul", tam=40),
    L_nota("la marca elige", 760, 280, dt=36, tam=60),
    [L_pildora("Otra tienda", 1500, 360 + 150 * j, dt=40 + 6 * j, color="#B9AE9C", tinta="tinta", tam=36) for j in range(2)],
    tacha(1500, 360, dt=52, s=26), tacha(1500, 510, dt=58, s=26),
    L_foto("g_balanza", 1500, 980, 340, p=1),
    L_pildora("Los tribunales europeos: sí", 1500, 680, p=1, dt=10, color="rojo", tam=40)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=1, x=1060, y=600, z=1.0, dur=26)])

LZ(14, [(14, 0), (14, "a Cóti"), (14, "con una perfumería")], [
    L_pildora("Tribunal de Justicia de la UE · 2017", 960, 200, color="tinta", tam=44),
    L_foto("g_mazo", 960, 640, 380, dt=10),
    L_pildora("Coty", 400, 420, p=1, color="rojo", tam=60),
    L_texto("gran fabricante de perfumes", 400, 520, p=1, dt=8),
    L_pildora("Una perfumería alemana", 1520, 420, p=2, color="azul", tam=48),
    L_texto("vendía sus productos", 1520, 520, p=2, dt=8),
    L_nota("contra", 960, 740, p=2, dt=14, tam=60),
    L_archivo(960, 900, w=460, c=0, dt=20)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=2, x=960, y=600, z=0.97, dur=40)],
   clips=[LIBRO], fuente="TJUE, asunto C-230/16")

LZ(15, [(15, 0), (15, "para preservar"), (15, "Y quería impedir")], [
    L_circulo(700, 560, 420, 290, dur=30, color="tinta", w=4),
    L_pildora("Coty", 700, 420, color="rojo", tam=50, dt=8),
    [L_foto("g_tienda", 540 + 160 * j, 700, 140, dt=14 + 6 * j) for j in range(3)],
    L_texto("Red de tiendas autorizadas", 700, 900, dt=30),
    L_nota("«para preservar su imagen de lujo»", 700, 230, p=1, tam=54),
    L_foto("g_movil", 1520, 940, 250, p=2),
    L_pildora("Plataformas como Amazon", 1520, 360, p=2, dt=6, color="azul", tam=40),
    L_flecha([[1130, 620], [1360, 620]], p=2, dt=14, w=5),
    tacha(1250, 620, p=2, dt=30)],
   cam=[dict(x=900, y=540, z=1.02), dict(p=2, x=1060, y=560, z=1.0, dur=26)],
   fuente="TJUE, C-230/16 · ECIJA")

LZ(16, [(16, 0), (16, "Una marca de lujo"), (16, "Eso sí"), (16, "Y la tienda sigue")], [
    L_recorte("El TJUE avala que una marca de lujo prohíba vender en *plataformas de terceros*", 800, 440, w=1060, tam=58, marca=1, dtMarca=20, rot=1.1,
              cabecera=HEM, fecha="6 dic. 2017", fuente="TJUE, asunto C-230/16", lineas=2),
    L_pildora("Con criterios objetivos y proporcionados", 800, 830, p=2, color="azul", tam=40),
    L_foto("g_portatil", 1620, 980, 440, p=3),
    L_pildora("En su propia web: sí", 1620, 560, p=3, dt=8, color="rojo", tam=42),
    tick(1620, 760, p=3, dt=18, color="rojo")],
   cam=[dict(x=900, y=560, z=1.02), dict(p=2, x=900, y=620, z=1.0, dur=24), dict(p=3, x=1100, y=600, z=0.96, dur=26)],
   fuente="TJUE, asunto C-230/16, 6-12-2017 (nota 132/17)")

LZ(17, [(17, 0), (17, "Lo que no decide")], [
    L_texto("Lo que decide la sentencia", 780, 280),
    L_tabla(300, 360, 2, 2, 480, 180, color="tinta", w=3, dt=4),
    L_rotulo("Quién vende y dónde", 540, 450, tam=48, dt=14),
    tick(1020, 450, dt=24),
    L_rotulo("El precio del frasco", 540, 630, p=1, tam=48),
    tacha(1020, 630, p=1, dt=10),
    L_archivo(1610, 560, w=500, c=0, p=1, dt=6),
    L_nota("eso no", 1100, 800, p=1, dt=24, tam=60)],
   cam=[dict(x=960, y=540, z=1.04), dict(p=1, x=1000, y=580, z=1.0, dur=24)],
   clips=[REBAJAS], fuente="TJUE, asunto C-230/16")

LZ(18, [(18, 0), (18, "sección de fragancias"), (18, "y dice tener"), (18, "Es su propia versión")], [
    L_rotulo("Las perfumerías españolas", 960, 140, tam=70, sale=3),
    L_foto("g_portatil", 700, 900, 860, dt=6),
    L_pildora("Druni · fragancias low cost", 700, 470, p=1, color="rojo", tam=40),
    L_nota("«los precios más bajos del mercado»", 1180, 360, a="i", p=2, tam=48, sale=3),
    L_texto("lo dice su web", 1190, 440, a="i", p=2, dt=14, sale=3),
    L_circulo(2700, 560, 460, 300, p=3, color="tinta", w=4, dur=26),
    L_texto("El club de las tiendas autorizadas", 2700, 220, p=3, dt=6),
    [L_foto("g_tienda", 2520 + 180 * j, 650, 150, p=3, dt=10 + 5 * j) for j in range(3)],
    L_pildora("Druni", 1960, 560, p=3, dt=24, color="rojo", tam=44),
    L_flecha([[2080, 560], [2330, 560]], p=3, dt=30, w=5),
    L_nota("dentro, compite con el precio", 2700, 950, p=3, dt=40, tam=54)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=3, x=2500, y=560, z=1.0, dur=32)],
   fuente="druni.es")

# ============================================================ 19-23 · parte 3: la excepcion espanola
capitulo(19, 3, "La excepción *española*", "Francia frente a España", CALLE)


def rejilla100(x, y, n, ntenue=0, p=0, dt=0, color="azul"):
    """Rejilla de 100 casillas (10x10, 40 px): n casillas llenas, ntenue mas a medio tono (de una cifra a otra)."""
    it = [L_tabla(x, y, 10, 10, 40, 40, p=p, dt=dt, color="tinta", w=2, sobra=0)]
    for j in range(n + ntenue):
        cx, cy = x + 40 * (j % 10), y + 40 * (j // 10)
        it.append(L_mancha([[cx + 3, cy + 3], [cx + 37, cy + 3], [cx + 37, cy + 37], [cx + 3, cy + 37]], p=p, dt=dt + 30 + 2 * j,
                           color=color, op=0.9 if j < n else 0.35))
    return it


LZ(20, [(20, 0), (20, "En España")], [
    L_texto("De cada 100 euros de perfume, las cadenas internacionales", 960, 180),
    L_pildora("Francia", 520, 300, color="azul", tam=48),
    rejilla100(320, 380, 20, dt=6),
    L_cifra("≈ 20 %", 520, 880, tam=110, color="azul", dt=50),
    L_texto("cadenas como Sephora", 520, 960, dt=56),
    L_pildora("España", 1240, 300, p=1, color="rojo", tam=48),
    rejilla100(1040, 380, 5, 2, p=1, color="rojo"),
    L_cifra("5–7 %", 1240, 880, p=1, dt=40, tam=110, color="rojo", fija=True),
    L_texto("los operadores internacionales", 1240, 960, p=1, dt=46),
    L_foto("g_globo", 1640, 900, 240, dt=20)],
   cam=[dict(x=880, y=580, z=1.04), dict(p=1, x=1000, y=580, z=1.0, dur=26)],
   fuente="Modaes, «La excepción española»")

LZ(21, [(21, 0), (21, "Y en el primer")], [
    L_rotulo("Douglas", 200, 220, a="i", tam=120),
    L_texto("La gran cadena alemana", 204, 310, a="i", dt=8),
    L_foto("g_persiana", 480, 900, 420, dt=10),
    L_pildora("Cierra tiendas en España", 820, 470, a="i", dt=30, color="rojo", tam=42),
    L_pildora("Expediente de regulación de empleo", 820, 580, a="i", dt=60, color="rojo", tam=42),
    L_cifra("< 1 %", 1350, 800, p=1, tam=200, color="rojo", fija=True),
    L_texto("de cuota · 1.er semestre de 2024", 1350, 920, p=1, dt=10),
    L_archivo(1500, 260, w=480, c=0, dt=20)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=1, x=1000, y=620, z=1.0, dur=24)],
   clips=[NOCHE], fuente="Merca2, 16-2-2023 · Alimarket")

LZ(22, [(22, 0), (22, "Según la patronal"), (22, "Un siete coma"), (22, "Y en dos mil veinticinco")], [
    L_rotulo("El mercado no deja de crecer", 960, 150, tam=74),
    L_texto("Perfumería y cosmética · ventas en España", 400, 280, a="i", p=1),
    L_barra(400, 380, 896, p=1, dt=6, color="azul", etiqueta="2024", valor="11.200 M€", h=72),
    L_pildora("+7,7 %", 1380, 470, p=2, color="azul", tam=44),
    L_barra(400, 560, 944, p=3, color="rojo", etiqueta="2025", valor="≈ 11.800 M€", h=72),
    L_archivo(960, 860, w=520, c=0, dt=10)],
   cam=[dict(x=960, y=540, z=1.02), dict(p=1, x=1000, y=560, z=1.0, dur=24)],
   clips=[ESPEJO], fuente="Stanpa vía Modaes · Modaes, 2026")

LZ(23, [(23, 0), (23, "Y dos de las que")], [
    L_texto("Venta en tienda · España y Portugal", 960, 240),
    L_traza([[300, 340], [1620, 340], [1620, 450], [300, 450], [300, 340]], color="tinta", w=3, dur=20),
    L_mancha([[300, 340], [1026, 340], [1026, 450], [300, 450]], dt=20, color="rojo", op=0.9),
    [L_traza([[300 + 72.6 * k, 344], [300 + 72.6 * k, 446]], dt=30 + 3 * k, color="papel", w=4, dur=6) for k in range(1, 10)],
    L_rotulo("10 empresas: 55 %", 663, 520, dt=40, tam=54, color="rojo"),
    L_rotulo("el resto", 1323, 520, dt=46, tam=54, color="gris"),
    L_pildora("Españolas", 420, 1060, p=1, color="azul", tam=44),
    L_pildora("Familiares", 420, 1170, p=1, dt=10, color="azul", tam=44),
    L_pildora("Lejos de los grandes almacenes", 420, 1280, p=1, dt=20, color="rojo", tam=44),
    L_archivo(1350, 1170, w=640, c=0, p=1, dt=6)],
   cam=[dict(x=960, y=470, z=1.0), dict(p=1, x=960, y=1150, z=1.0, dur=30)],
   clips=[PUEBLO], fuente="DBK (Informa) vía Modaes")

# ============================================================ 24-29 · parte 4: Druni
capitulo(24, 4, "La perfumería *de pueblo*", "Druni", AEREO)

CARLET, MALAGA, LUGO, ALICANTE, BCN = geo(-0.52, 39.23), geo(-4.42, 36.72), geo(-7.56, 43.01), geo(-0.48, 38.35), geo(2.17, 41.39)
LZ((24, "La fundó"), [(24, "La fundó"), (24, "en Carlet")], [
    L_mapa_espana(),
    L_punto(*CARLET, p=1), L_rotulo("Carlet", CARLET[0] - 40, CARLET[1] - 10, a="d", p=1, tam=56),
    L_texto("un pueblo de Valencia", CARLET[0] - 44, CARLET[1] + 44, a="d", p=1, dt=8),
    L_pildora("1987 · familia Casp", 160, 900, a="i", color="rojo", tam=44, fijo=True, dt=10),
    L_archivo(1600, 860, w=480, c=0, fijo=True, dt=20)],
   cam=[dict(x=760, y=600, z=0.82), dict(p=1, x=980, y=640, z=1.5, dur=34)],
   clips=[PUEBLO], fuente="Noticias Belleza, 4-5-2026")

EJE = 820
ANIO = {2020: 450, 2022: 850, 2024: 1250, 2025: 1450}


def eje_druni(dt=0):
    return [L_traza([[200, EJE], [1700, EJE]], dt=dt, color="tinta", w=3, dur=24),
            [L_traza([[x, EJE - 14], [x, EJE + 14]], dt=dt + 10, color="tinta", w=3, dur=6) for x in ANIO.values()],
            [L_rotulo(str(a), x, EJE + 60, dt=dt + 12, tam=44, color="gris") for a, x in ANIO.items()]]


LZ(25, [(25, 0), (25, "Cayó"), (25, "En dos mil veintidós")], [
    L_texto("Ventas de Druni", 200, 180, a="i"),
    eje_druni(),
    frasco(ANIO[2020], EJE - 10, 90, 116, dt=16, lw=4, dur=16), capa(ANIO[2020], EJE - 10, 90, 116, 0, dt=30, color="rojo", op=0.85),
    L_cifra("≈ 332 M€", ANIO[2020], 500, dt=24, tam=90, color="rojo"),
    L_texto("el año de la pandemia", ANIO[2020], 580, dt=30),
    L_pildora("−14 %", ANIO[2020], 380, p=1, color="rojo", tam=44),
    L_punto(ANIO[2022], EJE, p=2, color="azul"),
    L_pildora("+35 % en ventas", ANIO[2022], 615, p=2, dt=6, color="azul", tam=40),
    L_texto("casi 17 M€ de beneficio", ANIO[2022], 690, p=2, dt=14),
    L_archivo(1500, 400, w=520, c=0, dt=10)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=2, x=1000, y=580, z=1.0, dur=24)],
   clips=[CUENTAS], fuente="Valencia Plaza")

PORTUGAL = [40, 540]
LZ(26, [(26, 0), (26, "En dos mil veinticuatro integró"), (26, "Y ese año"), (26, "La familia Casp")], [
    L_mapa_espana(),
    L_rotulo("Y entonces aceleró", 1840, 130, a="d", tam=70, color="rojo", fijo=True, dt=6),
    L_punto(*CARLET, dt=10), L_rotulo("Druni", CARLET[0] + 40, CARLET[1] - 10, a="i", dt=10, tam=50),
    L_punto(*LUGO, p=1, color="azul"), L_rotulo("Lugo", LUGO[0] + 40, LUGO[1] - 20, a="i", p=1, tam=50),
    L_pildora("Perfumerías Arenal", LUGO[0] + 40, LUGO[1] + 50, a="i", p=1, dt=6, color="azul", tam=36),
    L_flecha([[LUGO[0] + 40, LUGO[1] + 100], [CARLET[0] - 40, CARLET[1] - 30]], p=1, dt=14, w=5, color="azul"),
    L_flecha([PORTUGAL, [CARLET[0] - 50, CARLET[1] + 10]], p=2, w=6, color="rojo", dur=26),
    L_pildora("Sonae (Portugal)", 60, 640, a="i", p=2, dt=8, color="rojo", tam=40),
    L_mancha([[1180, 840], [1500, 840], [1500, 910], [1180, 910]], p=2, dt=20, color="rojo", op=0.9, fijo=True),
    L_mancha([[1500, 840], [1820, 840], [1820, 910], [1500, 910]], p=3, color="azul", op=0.9, fijo=True),
    L_texto("Sonae 50 %", 1340, 950, p=2, dt=26, fijo=True),
    L_texto("Familia Casp 50 %", 1660, 950, p=3, dt=6, fijo=True),
    L_texto("Bernardo Casp sigue de consejero delegado", 1500, 1010, p=3, dt=30, fijo=True, tam=22),
    L_foto("g_escritura", 1500, 780, 440, p=2, dt=10, fijo=True)],
   cam=[dict(x=900, y=600, z=0.8), dict(p=1, x=780, y=420, z=1.0, dur=30), dict(p=2, x=900, y=600, z=0.8, dur=30)], fuente="L'Express Franchise · Expansión")

LZ(27, [(27, 0), (27, "y ganó")], [
    L_texto("Ventas de Druni", 200, 180, a="i", dt=QUIETO),
    eje_druni(dt=QUIETO),
    frasco(ANIO[2020], EJE - 10, 90, 116, dt=QUIETO, lw=4), capa(ANIO[2020], EJE - 10, 90, 116, 0, dt=QUIETO, color="rojo", op=0.85),
    L_rotulo("≈ 332 M€", ANIO[2020], 620, dt=QUIETO, tam=50, color="rojo"),
    frasco(ANIO[2025], EJE - 10, 190, 455, dt=6, lw=5, dur=26), capa(ANIO[2025], EJE - 10, 190, 455, 0, dt=30, color="rojo", op=0.85),
    L_cifra("+1.300 M€", 1290, 300, a="d", dt=20, tam=110, color="rojo"),
    L_texto("ventas en 2025 · +24 %", 1290, 390, a="d", dt=28),
    L_texto("según la prensa económica", 1290, 430, a="d", dt=32),
    L_pildora("50 M€ de beneficio", 1290, 520, a="d", p=1, color="azul", tam=44)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=1, x=1000, y=580, z=1.02, dur=24)],
   fuente="L'Express Franchise, 11-9-2026 (Expansión, Registro Mercantil)")

LZ((27, "Ojo, porque"), [(27, "Ojo, porque"), (27, "probablemente"), (27, "y otras el grupo")], [
    L_titulo("Ojo: otras fuentes dan *otras cifras*", 960, 200, tam=80, marca=0, dtMarca=30),
    L_foto("g_escritura", 1400, 760, 640, dt=10),
    L_pildora("¿Solo la sociedad?", 560, 480, p=1, color="azul", tam=46),
    L_pildora("¿El grupo con Arenal?", 560, 640, p=2, color="rojo", tam=46),
    L_texto("Para el año anterior, elEconomista da otra cifra", 560, 800, dt=30)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=960, y=560, z=1.0, dur=24)],
   fuente="elEconomista · L'Express Franchise")

LZ(28, [(28, 0), (28, "Treinta"), (28, "Casi seis"), (28, "Y ya ha")], [
    L_tabla(330, 270, 2, 2, 600, 300, color="tinta", w=3),
    L_cifra("+520", 630, 380, tam=150, color="rojo"), L_texto("tiendas", 630, 480, dt=10),
    L_cifra("30", 1230, 380, p=1, tam=150, color="azul"), L_texto("aperturas en un año", 1230, 480, p=1, dt=10),
    L_cifra("≈ 6.000", 630, 680, p=2, tam=150, color="azul"), L_texto("empleados", 630, 780, p=2, dt=10),
    L_cifra("8", 1230, 680, p=3, tam=150, color="rojo"), L_texto("tiendas en Portugal", 1230, 780, p=3, dt=10),
    L_foto("g_tienda", 1720, 900, 280, dt=16)],
   cam=[dict(x=960, y=540, z=1.04), dict(p=3, x=1000, y=560, z=1.0, dur=24)],
   fuente="L'Express Franchise, 11-9-2026")

LZ(29, [(29, 0), (29, "Una perfumería de pueblo")], [
    frasco(520, 960, 120, 140, dt=4, lw=4, dur=16), capa(520, 960, 120, 140, 0, dt=16, color="rojo"),
    L_rotulo("≈ 330 M€", 520, 700, dt=12, tam=60), L_texto("2020", 520, 1010, dt=12),
    frasco(1080, 960, 260, 560, dt=20, lw=6, dur=30), capa(1080, 960, 260, 560, 0, dt=50, color="rojo"),
    L_rotulo("+1.300 M€", 1080, 200, dt=40, tam=60), L_texto("2025", 1080, 1010, dt=40),
    L_flecha([[600, 640], [760, 470], [920, 440]], dt=50, w=5),
    L_nota("× 4 en cinco años", 700, 360, p=1, tam=70),
    L_archivo(1620, 560, w=480, c=0, p=1, dt=6)],
   cam=[dict(x=900, y=600, z=1.0), dict(p=1, x=1000, y=580, z=1.0, dur=24)],
   clips=[PUEBLO], fuente="Valencia Plaza · L'Express Franchise")

# ============================================================ 30-37 · parte 5: Primor
capitulo(30, 5, "Todavía *más curiosa*", "Primor", NOCHE)

LZ(31, [(31, 0), (31, "Su dueño")], [
    L_mapa_espana(),
    L_punto(*MALAGA), L_rotulo("Málaga", MALAGA[0] - 30, MALAGA[1] - 40, a="d", tam=56, dt=4),
    L_pildora("1953 · perfumería familiar", 1120, 760, a="i", dt=10, color="rojo", tam=40),
    L_texto("en el centro · allí sigue la sede", 1124, 840, a="i", dt=20),
    L_pildora("Juan Ricardo Hidalgo, nieto del fundador", 1120, 1180, a="i", p=1, color="azul", tam=36),
    L_foto("g_tienda", 800, 1400, 280, p=1, dt=8)],
   cam=[dict(x=760, y=600, z=0.82), dict(p=0, dt=4, x=1050, y=900, z=1.15, dur=34), dict(p=1, x=1100, y=1060, z=1.1, dur=24)],
   fuente="elDiario.es, 29-11-2020 · web de Primor")

LZ(32, [(32, 0), (32, "Es difícil"), (32, "Primor no presenta")], [
    L_rotulo("¿Cuánto vende?", 160, 220, a="i", tam=110),
    L_rotulo("?", 1500, 520, tam=520, color="gris", dt=10, sale=2),
    L_nota("difícil de saber", 170, 360, a="i", p=1, tam=60),
    L_foto("g_escritura", 620, 900, 760, p=2),
    L_pildora("Sin cuentas consolidadas", 1460, 620, p=2, dt=10, color="rojo", tam=48)],
   cam=[dict(x=960, y=540, z=1.0)])

SOC = ["Coral Vainilla", "Rosa Crema", "Rojo Nieve", "Blanco Limón", "Negro Divino", "Persian Melon"]
LZ(33, [(33, 0), (33, "Coral Vainilla"), (33, "Y la central")], [
    L_texto("Según elDiario.es · datos de 2020", 960, 140, sale=2),
    L_pildora("Primor", 960, 520, color="rojo", tam=60, dt=6),
    L_nota("muchas sociedades limitadas", 1260, 360, a="i", dt=30, tam=50),
    [L_traza([[960 + 90 * math.cos(math.radians(a)), 520 + 70 * math.sin(math.radians(a))],
              [960 + 400 * math.cos(math.radians(a)), 520 + 280 * math.sin(math.radians(a))]], p=1, dt=16 * j, w=3, color="tinta", dur=10)
     for j, a in enumerate((200, 160, 250, 110, 290, 70))],
    [L_pildora(n, 960 + 470 * math.cos(math.radians(a)), 520 + 320 * math.sin(math.radians(a)), p=1, dt=16 * j + 8, color="azul", tam=34)
     for j, (n, a) in enumerate(zip(SOC, (200, 160, 250, 110, 290, 70)))],
    L_traza([[960, 560], [960, 900]], p=2, w=4, color="rojo", dur=14),
    L_pildora("China Red · central de compras", 960, 960, p=2, dt=12, color="rojo", tam=44),
    L_archivo(1560, 960, w=420, c=0, p=2, dt=6)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=1, x=960, y=540, z=0.98, dur=24), dict(p=2, x=960, y=640, z=1.0, dur=26)],
   clips=[ARCHIVO], fuente="elDiario.es, 29-11-2020")

LZ(34, [(34, 0), (34, "Y que esperaba"), (34, "Hoy la prensa")], [
    L_texto("Ventas de Primor, según su dueño y la prensa", 600, 200, a="i"),
    L_barra(600, 320, 320, color="azul", etiqueta="2019", valor="≈ 400 M€", h=64, dt=4),
    L_texto("lo dijo su dueño, sumando sociedades", 604, 380, a="i", dt=14, tam=22),
    L_traza([[600, 438], [1000, 438], [1000, 502], [600, 502], [600, 438]], p=1, w=3, color="azul", dur=18),
    L_rotulo("500 M€ esperados en 2020", 1030, 470, a="i", p=1, dt=12, tam=44, color="azul"),
    L_rotulo("2020", 576, 470, a="d", p=1, tam=40),
    L_barra(600, 620, 420, p=2, color="rojo", etiqueta="Hoy", valor="+500 M€", h=64),
    L_traza([[600, 718], [1400, 718], [1400, 782], [600, 782], [600, 718]], p=2, dt=30, w=3, color="rojo", dur=20),
    L_rotulo("Objetivo: 1.000 M€", 1420, 750, a="i", p=2, dt=44, tam=44, color="rojo"),
    L_foto("g_monedas", 1700, 560, 110, p=2, dt=10)],
   cam=[dict(x=1000, y=480, z=1.06), dict(p=2, x=1050, y=540, z=1.0, dur=26)],
   fuente="elDiario.es, 29-11-2020 · Noticias Belleza, 4-5-2026")

LZ(35, [(35, 0), (35, "Hoy su web"), (35, "Abrió catorce"), (35, "Y según la prensa")], [
    L_cifra("149", 420, 420, tam=200, color="azul", sale=3), L_texto("tiendas en 2020", 420, 560, dt=10, sale=3),
    L_flecha([[640, 420], [800, 420]], p=1, w=5, sale=3),
    L_cifra("+200", 1080, 420, p=1, dt=6, tam=200, color="rojo", sale=3), L_texto("hoy en España, según su web", 1080, 560, p=1, dt=14, sale=3),
    L_pildora("+14 en 2024", 860, 730, p=2, color="azul", tam=42, sale=3), L_pildora("+13 en 2025", 1260, 730, p=2, dt=12, color="azul", tam=42, sale=3),
    L_foto("g_globo", 2680, 900, 300, p=3, dt=6),
    L_pildora("Italia", 2100, 420, p=3, color="rojo", tam=50),
    L_cifra("100 tiendas", 2100, 580, p=3, dt=8, tam=110, color="rojo"),
    L_texto("objetivo, según la prensa del sector", 2100, 690, p=3, dt=16)],
   cam=[dict(x=900, y=540, z=1.0), dict(p=3, x=2250, y=600, z=1.0, dur=30)],
   fuente="elDiario.es · web de Primor · Noticias Belleza / Alimarket")

LZ(36, [(36, 0), (36, "unas sesenta"), (36, "buenos precios"), (36, "un diseño")], [
    L_texto("Su explicación, según la empresa", 960, 150),
    L_foto("g_lineal", 560, 930, 820, dt=4),
    L_cifra("≈ 60.000", 1420, 380, p=1, tam=160, color="rojo"), L_texto("referencias", 1420, 490, p=1, dt=10),
    L_pildora("Buenos precios", 1420, 640, p=2, color="azul", tam=44),
    L_pildora("Tiendas para pasear", 1420, 760, p=3, color="azul", tam=44)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=1, x=1000, y=560, z=1.02, dur=24)],
   fuente="elDiario.es, 2020 (explicación de la empresa)")

LZ(37, [(37, 0), (37, "rotar rápido"), (37, "y vivir del volumen"), (37, "Según los mismos")], [
    L_rotulo("El modelo", 960, 140, tam=74),
    L_pildora("Comprar a lo bestia", 480, 330, color="azul", tam=44, dt=8),
    L_pildora("Rotar rápido", 1440, 330, p=1, color="azul", tam=44),
    L_foto("g_lineal", 3450, 1000, 380, p=3, dt=24),
    L_pildora("Vivir del volumen", 960, 860, p=2, color="rojo", tam=48),
    L_flecha([[730, 330], [1270, 330]], p=1, dt=6, w=5),
    L_flecha([[1440, 390], [1300, 700], [1180, 820]], p=2, w=5, dur=16),
    L_flecha([[740, 820], [600, 700], [480, 400]], p=2, dt=14, w=5, dur=16),
    L_foto("g_pale", 960, 730, 300, dt=14),
    L_texto("Cuota de la venta de perfume · 2025", 2560, 260, p=3),
    L_barra(2560, 380, round(62 * 16.2), p=3, dt=4, color="#B9AE9C", etiqueta="Mercadona", valor="16,2 %"),
    L_barra(2560, 510, round(62 * 8.9), p=3, dt=12, color="rojo", etiqueta="Druni", valor="8,9 %"),
    L_barra(2560, 640, round(62 * 7.8), p=3, dt=20, color="rojo", etiqueta="Primor", valor="7,8 %")],
   cam=[dict(x=960, y=540, z=1.0), dict(p=3, x=2900, y=470, z=1.0, dur=30)],
   fuente=KANTAR)

# ============================================================ 38-41 · parte 6: el otro lado
capitulo(38, 6, "El otro *lado*", "El Corte Inglés y Sephora", LUJO)

LZ((38, "El Corte Inglés no juega"), [(38, "El Corte Inglés no juega"), (38, "Juega a la alta")], [
    L_foto("g_edificio", 620, 860, 820, dt=4),
    L_titulo("No juega *al descuento*", 1100, 300, a="i", tam=72, ancho=760, marca=0, dtMarca=30, dt=8),
    L_pildora("Alta perfumería", 1104, 520, a="i", p=1, color="azul", tam=48),
    L_pildora("Perfume nicho", 1104, 650, a="i", p=1, dt=12, color="azul", tam=48)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=1, x=1000, y=560, z=1.03, dur=30)])

LZ(39, [(39, 0), (39, "Vende servicio")], [
    L_cifra("4.811", 560, 380, tam=220, color="rojo"),
    L_texto("productos solo en alta perfumería, en su web", 560, 520, dt=10),
    L_foto("g_portatil", 1440, 700, 600, dt=6),
    L_pildora("Servicio", 420, 760, p=1, color="azul", tam=44),
    L_pildora("Experiencia", 760, 760, p=1, dt=10, color="azul", tam=44),
    L_pildora("Surtido de lujo", 600, 880, p=1, dt=20, color="rojo", tam=44)],
   cam=[dict(x=960, y=540, z=1.0)], fuente="elcorteingles.es")

LZ(40, [(40, 0), (40, "La filial española"), (40, "La otra mitad"), (40, "Según Alimarket")], [
    L_titulo("Y además, *Sephora*", 960, 140, tam=86, marca=0, dtMarca=20, sale=3),
    L_tabla(560, 280, 2, 1, 400, 200, color="tinta", w=3, dt=10, sale=3),
    L_mancha([[560, 280], [960, 280], [960, 480], [560, 480]], p=1, color="rojo", op=0.9, sale=3),
    L_rotulo("El Corte Inglés 50 %", 760, 380, p=1, dt=8, tam=44, color="papel", sale=3),
    L_mancha([[960, 280], [1360, 280], [1360, 480], [960, 480]], p=2, color="azul", op=0.9, sale=3),
    L_rotulo("LVMH 50 %", 1160, 380, p=2, dt=8, tam=44, color="papel", sale=3),
    L_texto("el grupo francés del lujo", 1160, 530, p=2, dt=16, sale=3),
    [L_mancha([[300 + 58 * (j % 16), 760 + 58 * (j // 16)], [348 + 58 * (j % 16), 760 + 58 * (j // 16)],
               [348 + 58 * (j % 16), 808 + 58 * (j // 16)], [300 + 58 * (j % 16), 808 + 58 * (j // 16)]],
              p=3, dt=4 + 3 * (j // 8), color="rojo" if j < 69 else "#B9AE9C", op=0.92) for j in range(127)],
    L_texto("Puntos de venta de Sephora en España", 300, 700, a="i", p=3),
    L_cifra("69", 1580, 920, p=3, dt=40, tam=200, color="rojo"),
    L_texto("de unos 127 · dentro de El Corte Inglés", 1580, 1060, p=3, dt=48),
    L_foto("g_edificio", 1580, 790, 260, p=3, dt=30)],
   cam=[dict(x=960, y=420, z=1.0), dict(p=3, x=1000, y=860, z=1.0, dur=30)],
   fuente="Alimarket")

LZ(41, [(41, 0), (41, "Tiene una pata")], [
    L_titulo("No necesita ganar *la guerra del descuento*", 960, 150, tam=66, marca=0, dtMarca=30),
    L_foto("g_edificio", 960, 540, 520, dt=6),
    L_traza([[860, 560], [520, 820]], p=1, w=6, color="tinta", dur=14),
    L_traza([[1060, 560], [1400, 820]], p=1, dt=14, w=6, color="tinta", dur=14),
    L_pildora("Lujo propio", 520, 880, p=1, dt=10, color="azul", tam=48), L_texto("su alta perfumería", 520, 960, p=1, dt=16),
    L_pildora("Lujo francés", 1400, 880, p=1, dt=24, color="rojo", tam=48), L_texto("Sephora, a medias con LVMH", 1400, 960, p=1, dt=30)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=1, x=960, y=570, z=1.0, dur=24)])

# ============================================================ 42-47 · parte 7: el numero uno
capitulo(42, 7, "El número *uno*", "Perfume a precio de súper", PASILLO)

LZ(43, [(43, 0), (43, "No las anuncia"), (43, "Pero la prensa"), (43, "Y el resultado")], [
    L_archivo(560, 400, w=780, c=0),
    L_titulo("Fragancias propias, a precio de *supermercado*", 1040, 260, a="i", tam=62, ancho=800, marca=0, dtMarca=40, dt=6),
    L_pildora("No las anuncia como copia de nadie", 1044, 480, a="i", p=1, color="azul", tam=36),
    L_nota("la prensa y las redes las comparan", 1040, 600, a="i", p=2, tam=48),
    L_texto("con perfumes de marca", 1050, 670, a="i", p=2, dt=14),
    L_cifra("16,2 %", 960, 900, p=3, tam=200, color="rojo"),
    L_texto("de la venta de perfume en España", 960, 1020, p=3, dt=10)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=3, x=960, y=680, z=1.0, dur=26)],
   clips=[FACHADA], fuente=KANTAR)

LZ(44, [(44, 0), (44, "entre la leche")], [
    L_titulo("Millones compran su perfume *entre la leche y el pan*", 960, 200, tam=62, ancho=1760, marca=1, dtMarca=20),
    L_traza([[200, 840], [1720, 840]], color="tinta", w=6, dur=24),
    L_foto("g_leche", 480, 836, 210, dt=20),
    frasco(960, 836, 170, 230, p=1, dt=10, lw=5, dur=16), [capa(960, 836, 170, 230, k, p=1, dt=24) for k in range(5)],
    L_foto("g_pan2", 1440, 836, 440, dt=30)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=1, x=960, y=600, z=1.08, dur=30)])

LZ(45, [(45, 0), (45, "Equivalenza, fundada"), (45, "facturó"), (45, "con más de")], [
    L_rotulo("Tiendas de equivalencias", 960, 160, tam=74),
    L_rotulo("Equivalenza", 300, 360, a="i", p=1, tam=90, color="rojo"), L_pildora("Desde 2011", 304, 460, a="i", p=1, dt=10, color="azul", tam=40),
    L_cifra("26,6 M€", 300, 650, a="i", p=2, tam=150, color="azul"), L_texto("en su último ejercicio", 304, 750, a="i", p=2, dt=10),
    L_foto("g_globo", 1450, 880, 330, p=3),
    L_pildora("+500 puntos de venta · 20 países", 1450, 300, p=3, dt=10, color="rojo", tam=40)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=3, x=1000, y=540, z=1.0, dur=24)],
   fuente="Modaes (ejercicio cerrado el 30-6-2024)")

LZ(46, [(46, 0), (46, "Imitar un olor"), (46, "Lo que han castigado")], [
    L_texto("La regla, según las sentencias", 960, 150),
    L_foto("g_balanza", 960, 880, 640, dt=6),
    L_pildora("Imitar un olor", 420, 420, p=1, color="azul", tam=48), L_texto("no está prohibido como tal", 420, 500, p=1, dt=10),
    L_pildora("Usar la marca ajena", 1500, 420, p=2, color="rojo", tam=48), L_texto("lo que castigan los tribunales", 1500, 500, p=2, dt=10)],
   cam=[dict(x=960, y=540, z=1.0)], fuente="WIPO Lex · OCU")

LZ((46, "Por ejemplo"), [(46, "Por ejemplo"), (46, "y el Supremo")], [
    L_recorte("Alicante: prohíben a un grupo usar las marcas de Puig para vender *fragancias de imitación*", 820, 460, w=1080, tam=56, marca=0, dtMarca=70, rot=-1,
              cabecera=HEM, fecha="", fuente="WIPO Lex · OCU", lineas=2),
    L_foto("g_mazo", 1580, 860, 380, p=1),
    L_pildora("El Supremo no admite el recurso", 820, 860, p=1, dt=8, color="rojo", tam=44)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=1, x=1000, y=600, z=1.0, dur=24)],
   fuente="WIPO Lex · OCU")

LZ(47, [(47, 0), (47, "Si no lo hacen"), (47, "Al supermercado")], [
    L_pildora("Perfumerías", 700, 260, color="azul", tam=56),
    L_pildora("Supermercado", 520, 900, dt=6, color="rojo", tam=48), L_pildora("Equivalencias", 900, 900, dt=12, color="rojo", tam=48),
    L_flecha([[700, 820], [700, 340]], dt=20, w=8, dur=22),
    L_nota("presión: a descontar", 760, 560, a="i", dt=40, tam=56),
    L_pildora("El cliente que compra por precio", 1400, 260, p=1, color="tinta", tam=36),
    L_flecha([[1000, 260], [1100, 260]], p=1, dt=6, w=5),
    L_flecha([[1500, 330], [1500, 600], [1150, 860]], p=2, w=6, dur=20),
    L_foto("g_carro", 1560, 1040, 360, p=2, dt=10)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=2, x=1050, y=600, z=1.0, dur=24)])

# ============================================================ 48-51 · parte 8: los que fabrican
capitulo(48, 8, "Los que *fabrican*", "Puig", EMBOTELLA)

LZ((48, "Puch, la empresa"), [(48, "Puch, la empresa"), (48, "es dueña")], [
    L_archivo(560, 420, w=760, c=0),
    L_rotulo("Puig", 1140, 300, a="i", tam=130, color="rojo"),
    L_texto("empresa de Barcelona", 1144, 400, a="i", dt=10),
    L_traza([[1140, 500], [1140, 900]], p=1, w=3, color="tinta", dur=14),
    [L_traza([[1140, 580 + 120 * j], [1190, 580 + 120 * j]], p=1, dt=10 + 10 * j, w=3, color="tinta", dur=6) for j in range(3)],
    [L_pildora(n, 1210, 580 + 120 * j, a="i", p=1, dt=14 + 10 * j, color="azul", tam=42) for j, n in enumerate(("Rabanne", "Carolina Herrera", "Jean Paul Gaultier"))],
    L_texto("según el diario Ara", 1144, 960, a="i", p=1, dt=40)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=1, x=1050, y=600, z=1.0, dur=26)],
   clips=[MEZCLA], fuente="Ara, 18-2-2026")

LZ(49, [(49, 0), (49, "Fue la mayor"), (49, "La empresa valía")], [
    L_recorte("Puig sale a bolsa a *24,50 € por acción*", 820, 420, w=1000, tam=66, marca=0, dtMarca=60, rot=1.2,
              cabecera=HEM, fecha="3 may. 2024", fuente="BME · FashionUnited", lineas=2),
    L_pildora("La mayor salida a bolsa en España desde 2015", 820, 790, p=1, color="azul", tam=40),
    L_cifra("≈ 13.920 M€", 2500, 440, p=2, tam=150, color="rojo"),
    L_texto("valía la empresa", 2500, 560, p=2, dt=10),
    L_archivo(2500, 820, w=640, c=0, p=2, dt=6)],
   cam=[dict(x=900, y=540, z=1.0), dict(p=1, x=900, y=600, z=1.0, dur=24), dict(p=2, x=2500, y=600, z=1.0, dur=30)],
   clips=[BOLSA], fuente="SIX / BME · FashionUnited")

LZ(50, [(50, 0), (50, "y ganó"), (50, "Las fragancias y la moda")], [
    L_texto("Puig · 2025", 960, 150),
    L_cifra("5.042 M€", 560, 330, tam=140, color="azul"), L_texto("de ventas", 560, 430, dt=10),
    L_cifra("594 M€", 1380, 330, p=1, tam=140, color="rojo"), L_pildora("Beneficio récord", 1380, 450, p=1, dt=10, color="rojo", tam=40),
    L_traza([[300, 620], [1620, 620], [1620, 730], [300, 730], [300, 620]], p=2, color="tinta", w=3, dur=16),
    L_mancha([[300, 620], [1250, 620], [1250, 730], [300, 730]], p=2, dt=14, color="rojo", op=0.9),
    L_rotulo("Fragancias y moda: 72 %", 775, 675, p=2, dt=22, tam=48, color="papel"),
    L_texto("el resto", 1435, 675, p=2, dt=26),
    L_archivo(960, 910, w=400, c=0, dt=10)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=2, x=960, y=600, z=1.0, dur=24)],
   clips=[EMBOTELLA], fuente="Ara, 18-2-2026 · Modaes")

LZ((50, "Pero ese negocio"), [(50, "Pero ese negocio"), (50, "cuando el año"), (50, "Y en el primer semestre")], [
    L_texto("Cuánto crecen fragancias y moda", 500, 240, a="i"),
    L_barra(500, 560, 190, color="rojo", etiqueta="2025", valor="+3,8 %", h=70, dt=6),
    L_barra(500, 400, 680, p=1, color="azul", etiqueta="2024", valor="+13,6 %", h=70),
    L_barra(500, 720, 95, p=2, color="rojo", etiqueta="1.er sem. 2026", valor="+1,9 %", h=70),
    L_nota("se frena", 1000, 760, p=2, dt=20, tam=64),
    L_archivo(1560, 830, w=460, c=0, dt=10)],
   cam=[dict(x=1000, y=520, z=1.04), dict(p=2, x=1000, y=560, z=1.0, dur=24)],
   clips=[BOTES], fuente="Ara, 18-2-2026 · Modaes")


def ybolsa(v):
    return round(1180 - 32 * v)


LZ(51, [(51, 0), (51, "Y en febrero"), (51, "Más de un treinta")], [
    L_nota("«normalización», dice la empresa", 300, 160, a="i", tam=56),
    L_texto("Acción de Puig", 300, 260, a="i", dt=10),
    L_traza([[300, ybolsa(24.5)], [1500, ybolsa(24.5)]], dt=10, w=2, color="gris", dur=30),
    L_texto("precio de salida", 1520, ybolsa(24.5), a="i", dt=30),
    L_punto(400, ybolsa(24.5), dt=14, pulso=False, color="azul"), L_rotulo("24,50 €", 400, ybolsa(24.5) - 70, dt=14, tam=56, color="azul"),
    L_texto("mayo de 2024", 400, ybolsa(24.5) + 60, dt=18),
    L_traza([[400, ybolsa(24.5)], [1300, ybolsa(16.6)]], p=1, w=6, color="rojo", dur=30),
    L_punto(1300, ybolsa(16.6), p=1, dt=28), L_rotulo("≈ 16,60 €", 1300, ybolsa(16.6) + 80, p=1, dt=28, tam=56),
    L_texto("febrero de 2026", 1300, ybolsa(16.6) + 140, p=1, dt=32),
    L_traza([[1300, ybolsa(24.5) + 10], [1300, ybolsa(16.6) - 20]], p=2, w=3, color="rojo", dur=12),
    L_cifra("−30 %", 1560, 560, p=2, dt=8, tam=150, color="rojo", fija=True),
    L_texto("más de un 30 % por debajo", 1560, 670, p=2, dt=14),
    L_archivo(1660, 900, w=400, c=0, p=2, dt=10)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=2, x=1040, y=600, z=1.0, dur=24)],
   clips=[CAIDA], fuente="Ara, febrero de 2026")

# ============================================================ 52-55 · cierre
abre(52, [(52, 0)], TIENDAS, extra=[
    L_titulo("¿Por qué Primor y Druni pueden vender *más barato*?", 116, 880, a="i", tam=84, ancho=1500, color="blanco", sombra=True, fijo=True, marca=0, dtMarca=50, dt=6)])

LZ(53, [(53, 0), (53, "Porque la marca"), (53, "Porque compran"), (53, "Y porque, desde abajo")], [
    frasco(700, 860, 300, 360, dt=4), [capa(700, 860, 300, 360, k, dt=20, op=0.95 if k == 0 else 0.4) for k in range(5)],
    L_pildora("1 · Poco coste, mucho margen", 1050, 500, a="i", dt=14, color="rojo", tam=40),
    L_circulo(2700, 560, 380, 260, p=1, color="tinta", w=4, dur=24),
    [L_foto("g_tienda", 2560 + 140 * j, 640, 120, p=1, dt=8 + 4 * j) for j in range(3)],
    L_pildora("La marca elige quién vende", 2700, 340, p=1, dt=14, color="azul", tam=36),
    L_rotulo("Precio", 3280, 560, p=1, dt=24, tam=80, color="gris"), tacha(3280, 560, p=1, dt=30, s=50),
    L_pildora("2 · …no cuánto cobra la tienda", 2700, 920, p=1, dt=36, color="rojo", tam=40),
    L_foto("g_pale", 4700, 760, 360, p=2),
    L_pildora("3 · Compran a lo grande y viven del volumen", 4700, 920, p=2, dt=10, color="rojo", tam=40),
    L_cifra("16,2 %", 6600, 420, p=3, tam=180, color="rojo", fija=True),
    L_foto("g_carro", 6600, 860, 340, p=3, dt=6),
    L_pildora("4 · Un súper vende más perfume que nadie", 6600, 960, p=3, dt=12, color="rojo", tam=40)],
   cam=[dict(x=1000, y=640, z=1.0), dict(p=1, x=2800, y=620, z=1.0, dur=30), dict(p=2, x=4700, y=620, z=1.0, dur=30),
        dict(p=3, x=6600, y=620, z=1.0, dur=30)])

LZ(54, [(54, 0), (54, "Druni y Primor"), (54, "Y Mercadona")], [
    L_foto("g_edificio", 360, 760, 460),
    L_pildora("El Corte Inglés", 360, 300, color="azul", tam=40), L_rotulo("La experiencia", 360, 860, tam=54, dt=10),
    frasco(960, 760, 170, 260, p=1, lw=5, dur=16), [capa(960, 760, 170, 260, k, p=1, dt=16) for k in range(5)],
    L_pildora("Druni y Primor", 960, 300, p=1, dt=6, color="rojo", tam=40), L_rotulo("El frasco", 960, 860, p=1, dt=12, tam=54),
    L_foto("g_carro", 1560, 760, 400, p=2),
    L_pildora("Mercadona", 1560, 300, p=2, dt=6, color="rojo", tam=40), L_rotulo("El carro de la compra", 1560, 860, p=2, dt=12, tam=54)],
   cam=[dict(x=500, y=560, z=1.15), dict(p=1, x=760, y=560, z=1.05, dur=24), dict(p=2, x=960, y=560, z=1.0, dur=24)])

LZ(55, [(55, 0), (55, "El líquido"), (55, "El resto es marca")], [
    L_archivo(960, 520, w=1000, c=0, sale=1),
    L_texto("La próxima vez que pruebes un perfume…", 960, 140, sale=1),
    frasco(2600, 1000, FW, FH, p=1), capa(2600, 1000, FW, FH, 0, p=1, dt=20),
    L_circulo(2600, ycapa(1000, FH, 0), 320, 46, p=1, dt=30),
    L_nota("el líquido: unos pocos euros", 3000, 1000, a="i", p=1, dt=34, tam=56),
    [capa(2600, 1000, FW, FH, k, p=2, dt=4 * k) for k in range(1, 5)],
    L_titulo("El resto: marca, publicidad… y lo que cada tienda *decida quedarse*", 3000, 560, a="i", tam=66, ancho=880, p=2, dt=10, marca=2, dtMarca=50)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=1, x=2900, y=760, z=1.0, dur=34), dict(p=2, x=3100, y=640, z=0.92, dur=30)],
   clips=[ESPEJO])

if __name__ == "__main__":
    G.escribe("PERFUMES")
