"""Embutidos · «La marca blanca vende 2 de cada 3 chorizos… y aun así ElPozo está en más casas» — estilo «lienzo»
(Vox x Johnny Harris, remotion/src/vox/video/lienzo.tsx).

Recursos propios del tema: el CHORIZO dibujado (blanco = marca del súper, rojo = marca de fabricante) como unidad
de las cuotas; la NEVERA a trazo (presencia en hogares, cierre); la CADENA DEL KILO (de la granja al súper, en €/kg)
con el hueco sin estudio oficial; el PRECIO DEL CERDO VIVO como línea que se dibuja por tramos; columnas verticales
(no barras) para las cuentas de Campofrío; mapas de la península (Alhama, La Bureba, Torrent, Utiel, Tarancón,
Gurb, Cerdanyola). La versión anterior está en vox/flujo/viejos/embutidos_libre.py. Fuentes: EMBUTIDOS/notas.md.

    python embutidos.py      -> vox/embutidos.spec.json
"""
import math
from planos import *

MARCA = {"nombre": "EMBUTIDOS", "color": "#9E2B25", "claro": "#FFF1E0", "oscuro": "#2A0C0C", "acento": "#F0C75E"}
G = Guion("embutidos", MARCA, medios=["parallax2/proyecto/stock_mercadona", "parallax2/proyecto/stock_bar",
                                      "parallax2/proyecto/stock_farmacia", "parallax2/proyecto/stock_banco"],
          estilo=dict(nombre="vox_jh_embutidos", cortes=["corte"], grano=0.06, vineta=0.2))
G.relevo = False
G.paleta = dict(papel="#E6D8C3", rojo="#9E2B25", azul="#3E4A3D", ama="#F0C75E", cond="M Archivo", texto="#5F5444")
P = por_parrafos(G, "EMBUTIDOS")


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
CHORI, BARRA = "bar_bodega_chori_03_9048", "bar_bodega_chori_01_9046"
NEVERA, PASILLO, CARROS = "seafood_salad_packs_hacendado_fridge_supermarket_949", "supermarket_aisle_shelves_products_mercadona_interior_923", "shopping_carts_supermarket_floor_shoppers_85"
CAJA, CLIENTA, PRECIOS = "hands_checkout_scanner_groceries_bag_101", "supermarket_customer_picking_product_65", "supermarket_produce_vegetables_price_labels_208"
FABRICA, EMBALA, CARNE = "food_factory_conveyor_dough_machine_110", "packaging_conveyor_rollers_cardboard_113", "raw_meat_cutting_board_91"
CAMIONES, MUELLE, PUERTO, PUERTO2 = "trucks_highway_aerial_parking_logistics_122", "aerial_flatbed_truck_loading_warehouse_326", "container_port_reach_stacker_logistics_223", "truck_container_port_crane_logistics_120"
CAMPO, VALLE, OLIVOS = "tractor_field_aerial_farmer_116", "valley_mountains_rural_landscape_141", "olive_grove_aerial_landscape_304"
GRUAS, OBRA, LLUVIA = "construction_site_cranes_timelapse_130", "concrete_frame_building_construction_131", "light_rain_window_night_136"
GOB, SELLO, REUNION = "government_building_facade_arches_145", "official_document_stamp_desk_46", "elderly_people_meeting_table_documents_132"
BILL, BILL2, HUCHA, CUENTAS, CALCU = "euro_50_banknotes_fan_348", "euro_banknotes_hanging_clips_139", "piggy_bank_50", "hands_laptop_papers_calculator_charts_144", "calculator_papers_desk_142"
PUEBLO, PIZZA = "aerial_town_street_rooftops_224", "food_factory_conveyor_dough_machine_110"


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


# ------------------------------------------------------------------ piezas propias
BLANCA = "#F7F2E8"   # chorizo de marca del super (envase blanco)


def _capsula(cx, cy, w, h, n=7):
    r = h / 2
    pts = []
    for j in range(n):
        a = math.radians(-90 + 180 * j / (n - 1))
        pts.append([round(cx + w / 2 - r + r * math.cos(a)), round(cy + r * math.sin(a))])
    for j in range(n):
        a = math.radians(90 + 180 * j / (n - 1))
        pts.append([round(cx - w / 2 + r + r * math.cos(a)), round(cy + r * math.sin(a))])
    return pts + [pts[0]]


def chorizo(cx, cy, w=260, h=70, color="rojo", p=0, dt=0, sale=None, lw=4):
    """Chorizo a trazo: capsula rellena + atadillos en las puntas. color BLANCA = marca del super."""
    return [L_mancha(_capsula(cx, cy, w, h), p=p, dt=dt, sale=sale, color=color, op=0.95),
            L_traza(_capsula(cx, cy, w, h), p=p, dt=dt, sale=sale, color="tinta", w=lw, dur=16),
            L_traza([[cx - w / 2 - 2, cy], [cx - w / 2 - 26, cy - 10]], p=p, dt=dt + 14, sale=sale, color="tinta", w=lw, dur=6),
            L_traza([[cx + w / 2 + 2, cy], [cx + w / 2 + 26, cy - 10]], p=p, dt=dt + 14, sale=sale, color="tinta", w=lw, dur=6)]


def nevera(cx, top, w=360, h=560, p=0, dt=0, sale=None, baldas=3, luz=False):
    """Nevera a trazo: cuerpo, baldas y tirador. luz=True la rellena de amarillo (nevera «encendida»)."""
    x0, x1, y1 = cx - w / 2, cx + w / 2, top + h
    it = []
    if luz:
        it.append(L_mancha([[x0, top], [x1, top], [x1, y1], [x0, y1]], p=p, dt=dt + 10, sale=sale, color="ama", op=0.55))
    it += [L_traza([[x0, top], [x1, top], [x1, y1], [x0, y1], [x0, top]], p=p, dt=dt, sale=sale, color="tinta", w=4, dur=18),
           [L_traza([[x0 + 10, top + h * (k + 1) / (baldas + 1)], [x1 - 10, top + h * (k + 1) / (baldas + 1)]], p=p, dt=dt + 12 + 3 * k, sale=sale,
                    color="tinta", w=2, dur=8) for k in range(baldas)],
           L_traza([[x1 - 26, top + 40], [x1 - 26, top + 120]], p=p, dt=dt + 14, sale=sale, color="tinta", w=6, dur=6)]
    return it


def tick(x, y, p=0, dt=0, color="azul"):
    return L_traza([[x - 36, y], [x - 8, y + 28], [x + 40, y - 34]], p=p, dt=dt, w=10, color=color, dur=10)


def tacha(x, y, p=0, dt=0, s=34):
    return [L_traza([[x - s, y - s], [x + s, y + s]], p=p, dt=dt, w=9, color="rojo", dur=8),
            L_traza([[x + s, y - s], [x - s, y + s]], p=p, dt=dt + 6, w=9, color="rojo", dur=8)]


def columna(x, base, alto, ancho=180, color="rojo", p=0, dt=0, valor=None, pie=None, tam=60, abajo=False):
    """Columna vertical (positiva hacia arriba; alto negativo = hacia abajo del eje) con su cifra y su pie."""
    y0, y1 = (base, base - alto) if alto >= 0 else (base, base - alto)
    top, bot = min(y0, y1), max(y0, y1)
    it = [L_mancha([[x - ancho / 2, top], [x + ancho / 2, top], [x + ancho / 2, bot], [x - ancho / 2, bot]], p=p, dt=dt, color=color, op=0.92)]
    if valor:
        it.append(L_rotulo(valor, x, (top - 50) if alto >= 0 else (bot + 50), p=p, dt=dt + 8, tam=tam, color=color))
    if pie:
        it.append(L_texto(pie, x, (base + 44) if alto >= 0 else (base - 40), p=p, dt=dt + 10))
    return it


def lugar(nombre, lon, lat, p=0, dt=0, a="i", dx=40, dy=0, tam=50, color="rojo"):
    x, y = geo(lon, lat)
    return [L_punto(x, y, p=p, dt=dt, color=color), L_rotulo(nombre, x + (dx if a == "i" else -dx), y + dy, a=a, p=p, dt=dt, tam=tam)]


MX, MY, MK = 40, 110, 85   # mapa pequeno a la izquierda; el panel de datos va a la derecha (x >= 1250)


def g2(lon, lat):
    return geo(lon, lat, MX, MY, MK)


def mapa2(**k):
    return L_mapa_espana(MX, MY, MK, tierra="#D7C6AC", **k)


PX = 1220


HEM = "Problemas Millonarios · Hemeroteca"
QUIETO = -60   # dt negativo: la pieza ya esta dibujada al entrar al plano
MERCASA = "Circana vía Mercasa, «Alimentación en España 2025»"
KANTAR = "Kantar Worldpanel, Brand Footprint 2026"

# ============================================================ 0-4 · la nevera
abre(0, [(0, 0)], CHORI, "Abre la nevera")

LZ((0, "Lo más probable"), [(0, "Lo más probable"), (0, "Y lo más probable"), (0, "Lleva el del")], [
    nevera(560, 220, 420, 660),
    chorizo(560, 560, 300, 80, color=BLANCA, dt=20),
    L_pildora("¿Fabricante?", 1330, 420, p=1, color="#8A867F", tam=48),
    tacha(1330, 420, p=1, dt=14, s=40),
    L_pildora("La marca del supermercado", 1330, 620, p=2, color="rojo", tam=40),
    L_flecha([[900, 612], [745, 578]], p=2, dt=10, w=5),
    L_archivo(1350, 900, w=440, c=0, dt=10)],
   cam=[dict(x=900, y=560, z=1.0), dict(p=1, x=960, y=560, z=1.0, dur=24)],
   clips=[NEVERA])

LZ(1, [(1, 0), (1, "Dos de cada tres"), (1, "En jamón cocido")], [
    L_texto("Chorizo vendido en el súper · 2024 · en kilos", 960, 170),
    [chorizo(560 + 400 * j, 400, 300, 84, color=BLANCA if j < 2 else "rojo", dt=8 + 10 * j) for j in range(3)],
    L_cifra("66,5 %", 760, 620, dt=30, tam=170, color="tinta"),
    L_texto("marca blanca", 760, 730, dt=36),
    L_nota("dos de cada tres", 1360, 580, p=1, tam=64),
    L_barra(520, 960, round(800 * 0.689), p=2, color="tinta", etiqueta="Jamón cocido", valor="≈ 69 %", h=70),
    L_traza([[520, 1010], [1320, 1010]], p=2, dt=10, color="gris", w=2, dur=14),
    L_archivo(1540, 1040, w=420, c=0, p=2, dt=10)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=960, y=760, z=1.0, dur=26)],
   clips=[NEVERA], fuente=MERCASA)


def podio(x, y, dt=0, p=0, nombres=("Coca-Cola", "ElPozo", "Campofrío"), resalta=(1, 2), w=260, tam=38):
    """Podio a trazo: 2 a la izquierda, 1 en medio, 3 a la derecha."""
    alturas = {1: 260, 2: 190, 3: 140}
    xs = {2: x - w, 1: x, 3: x + w}
    it = []
    for k in (2, 1, 3):
        x0, x1, top = xs[k] - w / 2, xs[k] + w / 2, y - alturas[k]
        col = "rojo" if (k - 1) in resalta else "tinta"
        it += [L_traza([[x0, y], [x0, top], [x1, top], [x1, y]], p=p, dt=dt + 4 * k, color="tinta", w=4, dur=14),
               L_rotulo(str(k), xs[k], top + 70, p=p, dt=dt + 10 + 4 * k, tam=80, color=col),
               L_pildora(nombres[k - 1], xs[k], top - 50, p=p, dt=dt + 30 + 14 * k, color=col if col == "rojo" else "azul", tam=tam)]
    it.append(L_traza([[x - 1.6 * w, y], [x + 1.6 * w, y]], p=p, dt=dt, color="tinta", w=4, dur=20))
    return it


LZ(2, [(2, 0), (2, "La segunda es"), (2, "Y la tercera")], [
    L_texto("Las marcas que más eligen los españoles", 960, 180),
    podio(960, 900, dt=6, tam=32, w=280),
    L_archivo(1650, 450, w=400, c=0, p=2, dt=10)],
   cam=[dict(x=960, y=600, z=1.0), dict(p=1, x=900, y=620, z=1.05, dur=24), dict(p=2, x=1000, y=620, z=1.0, dur=24)],
   clips=[CARROS], fuente=KANTAR)

LZ(3, [(3, 0), (3, "En un mercado")], [
    podio(560, 760, dt=QUIETO, w=220, tam=32),
    L_texto("2 de las 3 marcas más elegidas", 560, 830, dt=6),
    L_rotulo("y", 1000, 560, p=1, tam=90, color="gris"),
    [chorizo(1260 + 240 * j, 520, 200, 60, color=BLANCA if j < 2 else "rojo", p=1, dt=6 + 8 * j) for j in range(3)],
    L_texto("2 de cada 3 chorizos", 1500, 620, p=1, dt=30),
    L_texto("sin marca de fabricante", 1500, 660, p=1, dt=34),
    L_titulo("¿Cómo puede ser?", 960, 960, p=1, dt=50, tam=80),
    L_foto("g_cesta", 1500, 930, 260, p=1, dt=20)],
   cam=[dict(x=700, y=600, z=1.06), dict(p=1, x=960, y=640, z=1.0, dur=26)],
   fuente="Kantar Worldpanel · Circana vía Mercasa")

LZ(4, [(4, 0), (4, "¿Y por qué el cerdo"), (4, "Para entenderlo")], [
    L_rotulo("¿Quién hace el chorizo sin apellido?", 960, 200, tam=74),
    chorizo(960, 380, 300, 80, color=BLANCA, dt=10),
    L_rotulo("?", 1180, 380, dt=20, tam=120, color="rojo"),
    L_titulo("El cerdo, hundido en el campo. *Tu fuet, no.*", 960, 620, p=1, tam=70, marca=1, dtMarca=40, ancho=1500),
    L_traza([[200, 1000], [1720, 1000]], p=2, color="tinta", w=3, dur=24),
    [L_punto(380 + 380 * j, 1000, p=2, dt=6 + 14 * j, pulso=False) for j in range(4)],
    [L_pildora(t, 380 + 380 * j, 920 if j % 2 == 0 else 1080, p=2, dt=10 + 14 * j, color="rojo" if j % 2 == 0 else "azul", tam=36)
     for j, t in enumerate(("Un incendio", "Una riada", "Una guerra con China", "Dos jabalíes"))],
    L_archivo(960, 1330, w=520, c=0, p=2, dt=40)],
   cam=[dict(x=960, y=440, z=1.0), dict(p=2, x=960, y=1000, z=1.0, dur=30)],
   clips=[CAMPO])

# ============================================================ 5-15 · parte 1: el negocio y quien manda
capitulo(5, 1, "El tamaño *del negocio*", "Kilos, euros y quién manda", FABRICA)

LZ((5, "En dos mil veinticuatro"), [(5, "En dos mil veinticuatro"), (5, "Cerca del")], [
    L_texto("Elaborados cárnicos fabricados en España · 2024", 960, 200),
    L_cifra("1.498.104", 820, 420, tam=200, color="rojo"),
    L_rotulo("toneladas", 820, 590, tam=60, dt=20),
    L_foto("g_fabrica", 720, 1000, 600, dt=10),
    L_pildora("Cerca del récord", 1400, 700, p=1, color="azul", tam=48)],
   cam=[dict(x=960, y=560, z=1.0)], fuente="ANICE vía Mercasa")

LZ(6, [(6, 0), (6, "seis mil")], [
    L_archivo(560, 480, w=820, c=0),
    L_texto("Gasto en el súper · 2025", 1450, 300, dt=6),
    L_cifra("6.794 M€", 1450, 460, p=1, tam=170, color="rojo"),
    L_texto("en elaborados cárnicos", 1450, 580, p=1, dt=10)],
   cam=[dict(x=960, y=520, z=1.0)], clips=[PASILLO], fuente="Circana vía Alimarket, 18-2-2026")

LZ(7, [(7, 0), (7, "En kilos"), (7, "En euros")], [
    L_rotulo("Mira este detalle", 960, 170, tam=70),
    L_traza([[700, 300], [700, 760]], color="tinta", w=3, dur=16),
    L_barra(700, 420, round(80 * 0.8), p=1, color="azul", etiqueta="Kilos", valor="+0,8 %", h=110, tamV=90),
    L_barra(700, 640, round(80 * 6.8), p=2, color="rojo", etiqueta="Euros", valor="+6,8 %", h=110, tamV=90),
    L_texto("2025 frente a 2024", 700, 820, a="i", p=2, dt=20),
    L_foto("g_monedas", 1660, 900, 130, p=2, dt=14)],
   cam=[dict(x=960, y=520, z=1.0)], fuente="Circana vía Alimarket, 18-2-2026")

LZ(8, [(8, 0), (8, "Lo pagamos"), (8, "Guárdate")], [
    L_titulo("No comemos *más* embutido.", 960, 300, tam=90, marca=0, dtMarca=20),
    L_titulo("Lo pagamos *más caro*.", 960, 460, p=1, tam=90, marca=1, dtMarca=14),
    L_archivo(960, 790, w=560, c=0, p=1, dt=8),
    L_nota("guárdate esta idea", 1500, 980, p=2, tam=60)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=1000, y=640, z=1.0, dur=24)],
   clips=[HUCHA])

LZ(9, [(9, 0), (9, "la cooperativa"), (9, "La segunda")], [
    L_rotulo("¿Y quién manda?", 960, 140, tam=80),
    L_texto("Ventas de 2024, en millones de euros", 960, 230, dt=8),
    L_traza([[300, 900], [1500, 900]], color="tinta", w=4, dur=20),
    columna(560, 900, round(2655 * 0.2), color="rojo", p=1, valor="2.655", pie="Guissona"),
    L_texto("cooperativa catalana", 560, 990, p=1, dt=16, tam=22),
    columna(960, 900, round(2108 * 0.2), color="azul", p=2, valor="2.108", pie="Campofrío"),
    L_foto("g_nave", 1700, 900, 380, dt=10)],
   cam=[dict(x=960, y=560, z=0.98)], fuente="Alimarket vía Mercasa (ranking 2024)")

LZ(10, [(10, 0), (10, "Ojo")], [
    L_rotulo("¿Y quién manda?", 960, 140, tam=80, dt=QUIETO),
    L_texto("Ventas de 2024, en millones de euros", 960, 230, dt=QUIETO),
    L_traza([[300, 900], [1500, 900]], color="tinta", w=4, dt=QUIETO),
    columna(560, 900, round(2655 * 0.2), color="rojo", valor="2.655", pie="Guissona", dt=QUIETO),
    L_texto("cooperativa catalana", 560, 990, tam=22, dt=QUIETO),
    columna(960, 900, round(2108 * 0.2), color="azul", valor="2.108", pie="Campofrío", dt=QUIETO),
    columna(1360, 900, round(1845 * 0.2), color="azul", valor="1.845", pie="ElPozo", dt=4),
    L_foto("g_nave", 1700, 900, 380, dt=QUIETO),
    L_pildora("Ventas totales: no solo embutido", 1250, 340, p=1, color="rojo", tam=40)],
   cam=[dict(x=960, y=560, z=0.98)], fuente="Alimarket vía Mercasa (ranking 2024)")

ALHAMA = g2(-1.42, 37.85)
LZ(11, [(11, 0), (11, "Su casa"), (11, "Pertenece")], [
    mapa2(),
    L_rotulo("ElPozo", PX, 190, a="i", tam=90, color="rojo"),
    L_punto(*ALHAMA, p=1), L_rotulo("Alhama de Murcia", ALHAMA[0] - 34, ALHAMA[1] + 8, a="d", p=1, tam=44),
    L_pildora("Grupo Fuertes", PX, 330, a="i", p=2, color="azul", tam=40),
    L_texto("Lo preside el empresario", PX, 400, a="i", p=2, dt=10),
    L_texto("murciano Tomás Fuertes", PX, 436, a="i", p=2, dt=14),
    L_foto("g_fabrica", 1560, 960, 480, p=2, dt=6)],
   cam=[dict(x=960, y=540, z=1.0)],
   fuente="ESdiario")

LZ(12, [(12, 0), (12, "Y en dos mil veinticuatro")], [
    L_rotulo("ElPozo", 300, 200, a="i", tam=90, color="rojo"),
    L_pildora("70 años en 2023", 304, 330, a="i", dt=10, color="azul", tam=44),
    L_tabla(300, 460, 2, 1, 620, 300, p=1, color="tinta", w=3),
    L_cifra("1.845 M€", 610, 580, p=1, dt=6, tam=130, color="rojo"), L_texto("facturó en 2024", 610, 680, p=1, dt=14),
    L_cifra("5.234", 1230, 580, p=1, dt=20, tam=130, color="azul"), L_texto("empleados directos", 1230, 680, p=1, dt=28),
    L_archivo(1500, 260, w=440, c=0, dt=10)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=1, x=960, y=540, z=1.0, dur=24)],
   clips=[CARNE], fuente="ElPozo, 28-4-2025 · Forbes")

LZ(13, [(13, 0), (13, "Es de presencia"), (13, "Por décimo")], [
    L_titulo("Su récord no es de dinero. Es *de presencia*.", 960, 200, tam=78, marca=1, dtMarca=10),
    L_texto("La marca que está en más hogares de España", 960, 330, p=2),
    [L_traza([[460 + 110 * k, 520], [460 + 110 * k, 640]], p=2, dt=6 + 5 * k, color="rojo", w=8, dur=6) for k in range(10)],
    L_traza([[430, 600], [1520, 560]], p=2, dt=60, color="rojo", w=5, dur=10),
    L_nota("10 años seguidos", 960, 760, p=2, dt=64, tam=62),
    L_foto("g_carro", 1680, 960, 300, p=1)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=960, y=560, z=1.0, dur=24)],
   fuente="ElPozo (datos de Worldpanel)")

LZ(14, [(14, 0), (14, "Casi tres")], [
    [nevera(330 + 420 * j, 300, 300, 460, dt=6 * j, luz=j < 3) for j in range(4)],
    [chorizo(330 + 420 * j, 470, 180, 52, color="rojo", dt=30 + 6 * j) for j in range(3)],
    L_cifra("73,2 %", 960, 900, p=0, dt=20, tam=170, color="rojo"),
    L_texto("de los hogares compra ElPozo", 960, 1010, dt=30),
    L_nota("casi 3 de cada 4", 1590, 230, p=1, tam=56)],
   cam=[dict(x=960, y=600, z=0.98)], fuente=KANTAR)

LZ(15, [(15, 0), (15, "Y Campofrío")], [
    L_texto("Actos de compra en un año · último ranking", 300, 280, a="i"),
    L_barra(560, 420, round(112.5 * 8), color="rojo", etiqueta="ElPozo", valor="112,5 M", h=80, dt=6),
    L_barra(560, 580, round(85.4 * 8), p=1, color="azul", etiqueta="Campofrío", valor="85,4 M", h=80),
    L_archivo(960, 860, w=460, c=0, dt=10)],
   cam=[dict(x=960, y=560, z=1.0)], clips=[CAJA], fuente=KANTAR)

# ============================================================ 16-26 · parte 2: Campofrio, fuego y agua
capitulo(16, 2, "Fuego *y agua*", "Campofrío", GRUAS)

LZ(17, [(17, 0), (17, "compró el cuarenta"), (17, "Al año siguiente"), (17, "Hoy Campofrío")], [
    L_traza([[200, 700], [1800, 700]], color="tinta", w=3, dur=24),
    L_punto(500, 700, dt=10, pulso=False), L_rotulo("Nov. 2013", 500, 770, dt=10, tam=44),
    L_pildora("Sigma (México, grupo Alfa)", 500, 260, color="rojo", tam=38, dt=14),
    L_mancha([[350, 600], [350 + 300 * 0.45, 600], [350 + 300 * 0.45, 640], [350, 640]], p=1, dt=6, color="rojo"),
    L_traza([[350, 600], [650, 600], [650, 640], [350, 640], [350, 600]], p=1, color="tinta", w=2, dur=12),
    L_rotulo("45 %", 500, 540, p=1, dt=12, tam=56, color="rojo"),
    L_texto("y oferta por el resto", 500, 380, p=1, dt=24),
    L_punto(1100, 700, p=2, pulso=False), L_rotulo("2014", 1100, 770, p=2, tam=44),
    L_mancha([[950, 600], [950 + 300 * 0.98, 600], [950 + 300 * 0.98, 640], [950, 640]], p=2, dt=8, color="azul"),
    L_traza([[950, 600], [1250, 600], [1250, 640], [950, 640], [950, 600]], p=2, color="tinta", w=2, dur=12),
    L_rotulo("+98 %", 1100, 540, p=2, dt=14, tam=56, color="azul"),
    L_texto("Sigma + un gran grupo chino del cerdo", 1100, 460, p=2, dt=20),
    L_punto(1700, 700, p=3), L_rotulo("Hoy", 1700, 770, p=3, tam=44, color="rojo"),
    L_pildora("De Sigma", 1700, 580, p=3, dt=6, color="rojo", tam=44),
    L_archivo(1100, 960, w=440, c=0, p=1, dt=10)],
   cam=[dict(x=800, y=560, z=1.05), dict(p=2, x=960, y=600, z=1.0, dur=26)],
   clips=[REUNION], fuente="Alimarket · CNMV · MarketScreener")

LZ(18, [(18, 0), (18, "La fábrica"), (18, "Solo se salvó")], [
    L_recorte("Un incendio destruye *casi entera* la fábrica de Campofrío en Burgos", 820, 470, w=1080, tam=62, marca=1, dtMarca=30, rot=-1.2,
              cabecera=HEM, fecha="16 nov. 2014", fuente="Reason Why", lineas=3),
    L_pildora("La Bureba, Burgos", 820, 120, color="azul", tam=40, dt=10, sale=2),
    L_foto("g_fabrica", 1650, 820, 500, p=1, dt=6, gris=0.8),
    L_pildora("Solo se salvó la sección de jamones", 1100, 920, p=2, color="rojo", tam=42)],
   cam=[dict(x=900, y=500, z=1.0), dict(p=2, x=1050, y=600, z=1.0, dur=24)],
   fuente="Reason Why, 16-11-2014")

LZ(19, [(19, 0), (19, "¿Reconstruir"), (19, "Reconstruyeron")], [
    L_texto("Los nuevos dueños tenían que decidir", 960, 200),
    L_pildora("¿Reconstruir?", 560, 420, p=1, color="azul", tam=56),
    L_pildora("¿Irse?", 1360, 420, p=1, dt=14, color="#8A867F", tam=56),
    tick(560, 560, p=2), tacha(1360, 560, p=2, dt=6),
    L_archivo(960, 830, w=520, c=0, dt=4)],
   cam=[dict(x=960, y=500, z=1.04), dict(p=2, x=960, y=580, z=1.0, dur=24)],
   clips=[GRUAS])

LZ(20, [(20, 0), (20, "La visitó")], [
    L_archivo(560, 460, w=780, c=0),
    L_texto("La nueva planta de La Bureba", 1440, 280, dt=6),
    L_cifra("225 M€", 1440, 430, tam=170, color="rojo"),
    L_texto("según Forbes México", 1440, 540, dt=20),
    L_pildora("La visitó el rey Felipe VI", 1440, 700, p=1, color="azul", tam=42)],
   cam=[dict(x=960, y=500, z=1.0)], clips=[OBRA], fuente="Forbes México · Reason Why")

abre(21, [(21, 0)], LLUVIA, "Diez años después", "Esta vez, agua")

TORRENT, UTIEL = g2(-0.47, 39.43), g2(-1.20, 39.57)
LZ(22, [(22, 0), (22, "Era el nueve"), (22, "Entre trescientos")], [
    mapa2(),
    L_punto(*TORRENT, dt=10), L_rotulo("Torrent", TORRENT[0] - 30, TORRENT[1] + 40, a="d", dt=10, tam=44),
    L_pildora("Dana · 29 oct. 2024", PX, 170, a="i", dt=6, color="azul", tam=44),
    L_traza([[PX, 300], [PX + 600, 300], [PX + 600, 360], [PX, 360], [PX, 300]], p=1, color="tinta", w=2, dur=12),
    L_mancha([[PX, 300], [PX + 54, 300], [PX + 54, 360], [PX, 360]], p=1, dt=10, color="rojo"),
    L_texto("9 % de la capacidad", PX, 400, a="i", p=1, dt=14),
    L_texto("de su división europea", PX, 436, a="i", p=1, dt=16),
    L_cifra("300–360", PX, 560, a="i", p=2, tam=110, color="rojo", fija=True),
    L_texto("trabajadores", PX, 650, a="i", p=2, dt=10),
    L_texto("a un ERTE de fuerza mayor", PX, 686, a="i", p=2, dt=12),
    L_archivo(1560, 900, w=440, c=0, dt=20)],
   cam=[dict(x=960, y=540, z=1.0)],
   clips=[LLUVIA], fuente="Valencia Plaza · Ayuntamiento de Torrent, mayo de 2025")

LZ(23, [(23, 0), (23, "Ciento treinta"), (23, "Debería arrancar")], [
    mapa2(),
    L_punto(*TORRENT, dt=QUIETO, pulso=False, color="gris"),
    L_rotulo("Torrent", TORRENT[0] - 30, TORRENT[1] + 40, a="d", dt=QUIETO, tam=44, color="gris"),
    L_punto(*UTIEL, dt=10), L_rotulo("Utiel", UTIEL[0], UTIEL[1] - 50, dt=10, tam=44),
    L_flecha([[TORRENT[0] - 12, TORRENT[1] - 4], [UTIEL[0] + 18, UTIEL[1] + 4]], dt=16, w=5),
    L_rotulo("La sustituta", PX, 170, a="i", tam=70, dt=6),
    L_cifra("134 M€", PX, 330, a="i", p=1, tam=130, color="rojo", fija=True),
    L_texto("con 11 M€ de ayuda", PX, 430, a="i", p=1, dt=12),
    L_texto("de la Generalitat", PX, 466, a="i", p=1, dt=14),
    L_pildora("Hacia mediados de 2027", PX, 580, a="i", p=2, color="azul", tam=34),
    L_archivo(1560, 880, w=440, c=0, p=1, dt=6)],
   cam=[dict(x=960, y=540, z=1.0)],
   clips=[OBRA], fuente="Demócrata, 29-7-2026 · Valencia Plaza")

EJ = 640
LZ(24, [(24, 0), (24, "Campofrío España vendió"), (24, "Y ganó"), (24, "Un año antes")], [
    L_rotulo("Las cuentas", 200, 140, a="i", tam=80, sale=2),
    L_texto("Campofrío España, según Demócrata", 204, 220, a="i", dt=8, sale=2),
    L_archivo(1500, 330, w=480, c=0, dt=10, sale=2),
    L_cifra("1.113 M€", 400, 420, p=1, tam=120, color="azul", a="i"), L_texto("de ventas en 2025", 404, 510, a="i", p=1, dt=10),
    L_traza([[1000, EJ], [1800, EJ]], p=2, color="tinta", w=4, dur=16),
    columna(1200, EJ, round(-96.9 * 3), color="#8A867F", p=3, valor="−96,9 M€", pie="2024", tam=52),
    columna(1600, EJ, round(48.1 * 3), color="azul", p=2, dt=6, valor="+48,1 M€", pie="2025", tam=52)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=1080, y=620, z=1.0, dur=26)],
   clips=[PRECIOS], fuente="Demócrata, 29-7-2026")

LZ(25, [(25, 0), (25, "Esa ganancia"), (25, "Sin él")], [
    L_nota("¿una resurrección?", 360, 200, a="i", tam=64),
    L_traza([[800, EJ], [1800, EJ]], color="tinta", w=4, dt=QUIETO),
    columna(1100, EJ, round(48.1 * 3), color="azul", valor="+48,1 M€", pie="con el seguro", tam=52, dt=QUIETO),
    L_foto("g_paraguas", 500, 760, 420, p=1),
    L_pildora("El seguro de la dana", 500, 840, p=1, dt=10, color="azul", tam=40),
    columna(1500, EJ, round(-31.1 * 3), color="rojo", p=2, valor="−31,1 M€", tam=52),
    L_texto("negocio normal, sin el seguro", 1500, 840, p=2, dt=14)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=2, x=1060, y=580, z=1.0, dur=24)],
   fuente="Demócrata, 29-7-2026")

LZ(26, [(26, 0), (26, "en su negocio")], [
    L_titulo("La tercera marca más elegida de España…", 960, 340, tam=78),
    L_titulo("…en su negocio de cada día, *pierde dinero* en España", 960, 500, p=1, tam=78, marca=1, dtMarca=40, ancho=1500),
    L_archivo(960, 830, w=520, c=0, dt=10)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=1, x=960, y=560, z=1.0, dur=24)],
   clips=[CUENTAS], fuente="Demócrata, 29-7-2026")

# ============================================================ 27-32 · parte 3: quien hace la marca blanca
capitulo(27, 3, "La marca *sin nombre*", "Quién hace la marca blanca", PASILLO)

LZ(28, [(28, 0), (28, "Según Cántar"), (28, "Si El Pozo")], [
    L_rotulo("El mito", 200, 150, a="i", tam=80, color="rojo", sale=2),
    L_titulo("«La marca blanca la hacen las grandes marcas, con otra etiqueta»", 200, 300, a="i", tam=54, ancho=1100, sale=2),
    [L_traza(q, dt=50 + 6 * k, w=9, color="rojo", dur=8, sale=2) for k, q in enumerate((
        [[1250, 250], [1350, 350]], [[1350, 250], [1250, 350]]))],
    [L_punto(260 + 40 * (j % 20), 520 + 40 * (j // 20), p=1, dt=2 + j // 10, r=14, color="rojo" if j < 3 else "#B9AE9C", pulso=False) for j in range(100)],
    L_cifra("3 %", 1450, 600, p=1, dt=30, tam=170, color="rojo"),
    L_texto("de los fabricantes de marca blanca", 1450, 735, p=1, dt=36),
    L_texto("hace también marcas líderes", 1450, 775, p=1, dt=40),
    L_pildora("¿ElPozo o Campofrío? No aparecen en las fuentes consultadas", 960, 900, p=2, color="azul", tam=34),
    L_foto("g_periodico", 1740, 1110, 200, p=2, dt=10)],
   cam=[dict(x=900, y=360, z=1.0), dict(p=1, x=960, y=560, z=1.0, dur=24), dict(p=2, x=960, y=660, z=1.0, dur=24)],
   fuente="Kantar y Promarca vía Merca2, 19-7-2026")

TARANCON, GURB = g2(-3.01, 40.01), g2(2.23, 41.95)
LZ(29, [(29, 0), (30, 0), (30, "Es uno de")], [
    mapa2(),
    L_titulo("Empresas que casi nadie conoce *por su nombre*", PX, 170, a="i", tam=56, ancho=620, marca=0, dtMarca=40),
    L_punto(*TARANCON, dt=20), L_punto(*GURB, dt=26),
    L_rotulo("?", TARANCON[0] + 30, TARANCON[1] - 10, a="i", dt=20, tam=70, color="gris", sale=1),
    L_rotulo("?", GURB[0] - 30, GURB[1] - 10, a="d", dt=26, tam=70, color="gris", sale=1),
    L_rotulo("Incarlopsa", TARANCON[0] - 30, TARANCON[1] - 20, a="d", p=1, tam=50, color="rojo"),
    L_texto("Tarancón, Cuenca", TARANCON[0] - 30, TARANCON[1] + 30, a="d", p=1, dt=8),
    L_pildora("Gran proveedor de Mercadona", PX, 440, a="i", p=2, color="azul", tam=28),
    L_texto("de cerdo fresco,", PX, 500, a="i", p=2, dt=10), L_texto("curado e ibérico", PX, 536, a="i", p=2, dt=12),
    L_archivo(1560, 800, w=440, c=0, p=2, dt=6)],
   cam=[dict(x=960, y=540, z=1.0)],
   clips=[MUELLE], fuente="Demócrata, 15-7-2026 · Forbes · Directo al Paladar")

LZ((30, "En dos mil veinticinco"), [(30, "En dos mil veinticinco"), (30, "Y su beneficio")], [
    L_rotulo("Incarlopsa · 2025", 960, 150, tam=74),
    L_cifra("1.263 M€", 600, 400, tam=150, color="azul"),
    L_pildora("Récord", 600, 530, dt=20, color="azul", tam=44),
    L_cifra("+76 %", 1340, 400, p=1, tam=150, color="rojo"),
    L_texto("de beneficio, hasta unos 36 M€", 1340, 520, p=1, dt=10),
    L_archivo(960, 820, w=500, c=0, dt=10)],
   cam=[dict(x=960, y=480, z=1.0)], clips=[CARNE], fuente="Demócrata, 15-7-2026 · Forbes")

LZ(31, [(31, 0), (31, "Hace buena parte"), (31, "Y en dos mil veinticinco"), (31, "Según la prensa")], [
    mapa2(),
    L_punto(*GURB), L_rotulo("Casa Tarradellas", GURB[0] - 30, GURB[1] - 30, a="d", tam=48, color="rojo"),
    L_texto("Gurb, Barcelona", GURB[0] - 30, GURB[1] + 24, a="d", dt=8),
    L_pildora("Pizzas Hacendado", PX, 170, a="i", p=1, color="azul", tam=40),
    L_texto("hace buena parte de ellas", PX, 235, a="i", p=1, dt=10),
    L_foto("g_pizza", 1060, 1020, 240, p=1, dt=6),
    L_cifra("117 M€", PX, 420, a="i", p=2, tam=120, color="rojo", fija=True),
    L_texto("el proveedor de Mercadona", PX, 510, a="i", p=2, dt=10),
    L_texto("que más invirtió en 2025", PX, 546, a="i", p=2, dt=12),
    L_pildora("Parte, para fuet Hacendado", PX, 680, a="i", p=3, color="azul", tam=28),
    L_texto("según la prensa", PX, 745, a="i", p=3, dt=10)],
   cam=[dict(x=960, y=540, z=1.0)],
   fuente="ARA · Merca2, 14-3-2026 · El Español, 20-3-2026")

LZ(32, [(32, 0), (32, "Incarlopsa, sin marca"), (32, "Eso sí")], [
    L_rotulo("El contraste", 960, 130, tam=74, sale=2),
    L_traza([[960, 220], [960, 640]], color="tinta", w=3, dur=16),
    L_pildora("Con marca · Campofrío", 520, 260, color="rojo", tam=40),
    L_cifra("−31,1 M€", 520, 420, tam=110, color="rojo", fija=True, dt=10), L_texto("su negocio normal en España", 520, 510, dt=16),
    L_pildora("Sin marca a la vista · Incarlopsa", 1420, 260, p=1, color="azul", tam=32),
    L_cifra("+76 %", 1400, 420, p=1, dt=8, tam=110, color="azul", fija=True), L_texto("de beneficio", 1400, 510, p=1, dt=14),
    L_texto("De cada 100 € que factura", 300, 760, a="i", p=2),
    L_traza([[300, 820], [1620, 820], [1620, 900], [300, 900], [300, 820]], p=2, dt=6, color="tinta", w=3, dur=16),
    L_mancha([[300, 820], [338, 820], [338, 900], [300, 900]], p=2, dt=24, color="rojo"),
    L_nota("menos de 3 € de beneficio", 420, 980, a="i", p=2, dt=30, tam=54),
    L_texto("estimación nuestra (≈ 2,9 %)", 1620, 960, a="d", p=2, dt=36)],
   cam=[dict(x=960, y=420, z=1.0), dict(p=2, x=960, y=620, z=1.0, dur=24)],
   fuente="Demócrata · estimación nuestra sobre Demócrata, 15-7-2026")

# ============================================================ 33-49 · parte 4: el cerdo
capitulo(33, 4, "Mira *al cerdo*", "Precio, China y la peste", CAMPO)


def ycer(v):
    return round(940 - 300 * v)   # €/kg de cerdo vivo -> y del lienzo


def ejes_cerdo(dt=0):
    return [L_traza([[260, 160], [260, 940], [1900, 940]], dt=dt, color="tinta", w=3, dur=24),
            [L_traza([[250, ycer(v)], [1900, ycer(v)]], dt=dt + 10, color="#CDBEA6", w=2, dur=20) for v in (1, 2)],
            [L_texto("%d €/kg" % v, 240, ycer(v), a="d", dt=dt + 14, tam=22) for v in (1, 2)],
            L_texto("Cerdo vivo · Mercolleida", 290, 180, a="i", dt=dt + 6)]


XA, XD, XS = 420, 1350, 1700   # abril 2023 · diciembre 2025 · 1.er semestre 2026
LZ(34, [(34, 0), (34, "En abril"), (34, "dos euros")], [
    L_titulo("Primero, el cerdo *se puso carísimo*", 1100, 160, a="i", tam=56, ancho=760, marca=0, dtMarca=30, sale=1),
    ejes_cerdo(),
    L_punto(XA, ycer(2.025), p=1, dt=10), L_texto("abril de 2023", XA, 980, p=1, dt=10),
    L_traza([[XA, 940], [XA, ycer(2.025)]], p=1, dt=4, color="rojo", w=2, dur=10),
    L_cifra("2,025 €/kg", XA + 60, ycer(2.025) - 70, a="i", p=2, tam=100, color="rojo", fija=True),
    L_pildora("Récord histórico", XA + 64, ycer(2.025) + 60, a="i", p=2, dt=10, color="rojo", tam=38),
    L_foto("g_monedas", 1700, 900, 130, dt=10)],
   cam=[dict(x=1000, y=600, z=1.0), dict(p=1, x=900, y=600, z=1.06, dur=26)],
   fuente="Mercolleida, vía 3tres3 e Interempresas")

CHINA = [2300, 700]
LZ(35, [(35, 0), (35, "China es"), (35, "En dos mil veinticuatro")], [
    L_mapa_espana(tierra="#D7C6AC"),
    L_rotulo("Luego llegó China", 1840, 140, a="d", tam=74, fijo=True),
    L_flecha([[1200, 620], [1700, 560], [2160, 650]], p=1, w=6, dur=26),
    L_pildora("China", CHINA[0], CHINA[1] - 50, p=1, dt=20, color="rojo", tam=48),
    L_texto("primer comprador fuera de la UE", CHINA[0], CHINA[1] + 30, p=1, dt=26),
    L_foto("g_barco", 1500, 1000, 480, p=2, dt=6),
    L_cifra("540.000 t", 2060, 1000, p=2, dt=14, tam=100, color="azul"),
    L_texto("en 2024 · por más de 1.097 M€", 2060, 1080, p=2, dt=22)],
   cam=[dict(x=900, y=600, z=0.8), dict(p=1, x=1500, y=640, z=0.8, dur=30), dict(p=2, x=1600, y=720, z=0.9, dur=26)],
   fuente="Ministerio de Agricultura (MAPA)")

LZ(36, [(36, 0), (36, "Fue su respuesta"), (36, "El cerdo español")], [
    L_pildora("Junio de 2024", 960, 140, color="tinta", tam=40),
    L_pildora("Bruselas", 420, 360, p=1, color="azul", tam=50),
    L_pildora("China", 1500, 360, p=1, dt=8, color="rojo", tam=50),
    L_flecha([[600, 330], [1360, 330]], p=1, dt=14, w=5, color="azul"),
    L_texto("aranceles a los coches eléctricos chinos", 960, 290, p=1, dt=20),
    L_flecha([[1360, 420], [600, 420]], dt=10, w=5, color="rojo"),
    L_texto("investigación contra el cerdo europeo", 960, 470, dt=16),
    L_foto("g_camion", 960, 860, 560, p=2),
    L_nota("moneda de cambio de una guerra que no era suya", 960, 960, p=2, dt=14, tam=56)],
   cam=[dict(x=960, y=420, z=1.0), dict(p=2, x=960, y=600, z=1.0, dur=26)],
   fuente="Euronews")

LZ(37, [(37, 0), (37, "De hasta"), (37, "En diciembre"), (37, "España quedó")], [
    L_texto("Aranceles de China al cerdo europeo", 300, 200, a="i"),
    L_barra(560, 380, round(62.4 * 12), p=1, color="rojo", etiqueta="Sept. 2025", valor="hasta 62,4 %", h=84),
    L_texto("provisionales", 560, 450, a="i", p=1, dt=14),
    L_mancha([[560 + round(4.9 * 12), 560], [560 + round(19.8 * 12), 560], [560 + round(19.8 * 12), 644], [560 + round(4.9 * 12), 644]], p=2, color="azul", op=0.9),
    L_traza([[560, 602], [560 + round(4.9 * 12), 602]], p=2, color="azul", w=3, dur=8),
    L_rotulo("Dic. 2025", 536, 602, a="d", p=2, tam=40),
    L_rotulo("4,9 – 19,8 %", 560 + round(19.8 * 12) + 24, 602, a="i", p=2, dt=10, tam=62, color="azul"),
    L_texto("definitivos · durante cinco años", 560, 680, a="i", p=2, dt=14),
    L_pildora("España, entre los que menos pagan", 960, 840, p=3, color="azul", tam=42),
    L_foto("g_barco", 1600, 1000, 380, p=3, dt=10)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=3, x=1000, y=600, z=1.0, dur=24)],
   fuente="MAPA · Gobierno de Aragón · Euronews · El Debate · ARA")

BCN = [g2(*q) for q in ((1.45, 41.6), (1.85, 42.3), (2.5, 42.33), (2.8, 41.7), (2.25, 41.3), (1.65, 41.2))]
BCNG = [geo(*q) for q in ((1.45, 41.6), (1.85, 42.3), (2.5, 42.33), (2.8, 41.7), (2.25, 41.3), (1.65, 41.2))]
CERDA = geo(2.14, 41.49)
LZ(38, [(38, 0), (38, "Si aparecía"), (38, "No todo el país")], [
    mapa2(),
    L_pildora("12 nov. 2025 · visita de Estado de los Reyes a China", 960, 90, color="tinta", tam=34),
    L_rotulo("Un acuerdo clave", PX, 250, a="i", tam=50, dt=10),
    L_mancha(BCN + [BCN[0]], p=1, color="rojo", op=0.55),
    L_texto("si aparece una enfermedad aquí…", PX, 400, a="i", p=1, dt=6),
    L_flecha([[PX - 20, 410], [BCN[3][0] + 14, BCN[3][1] + 6]], p=1, dt=10, w=4),
    L_pildora("…China cierra solo esa zona", PX, 500, a="i", p=1, dt=40, color="rojo", tam=30),
    L_nota("no todo el país", PX, 620, a="i", p=2, dt=14, tam=54),
    L_foto("g_escritura", 1560, 980, 380, dt=10)],
   cam=[dict(x=960, y=540, z=1.0)],
   fuente="La Moncloa, 12-11-2025")

abre(39, [(39, 0)], OLIVOS, "Dos semanas después", "El acuerdo, a prueba")

CAMX, CAMY = CERDA[0] + 90, CERDA[1] + 60   # Cerdanyola a la izquierda de la pantalla; a la derecha, mar y panel
LZ(40, [(40, 0), (40, "Peste porcina"), (40, "El primer caso")], [
    L_mapa_espana(tierra="#D7C6AC"),
    L_mancha(BCNG + [BCNG[0]], dt=QUIETO, color="rojo", op=0.25),
    L_punto(*CERDA, dt=10), L_rotulo("Cerdanyola del Vallès", CERDA[0] - 16, CERDA[1] - 4, a="d", dt=10, tam=26),
    L_pildora("25 y 26 nov. 2025", 1150, 200, a="i", color="tinta", tam=36, fijo=True, dt=50),
    L_texto("dos jabalíes muertos", 1150, 262, a="i", fijo=True, dt=56),
    L_texto("junto al campus de la", 1150, 320, a="i", fijo=True, dt=60),
    L_texto("Universidad Autónoma de Barcelona", 1150, 356, a="i", fijo=True, dt=62),
    L_titulo("Peste porcina *africana*", 1150, 480, a="i", p=1, tam=72, ancho=720, marca=1, dtMarca=10, fijo=True),
    L_pildora("Primer caso en España", 1150, 640, a="i", p=2, color="rojo", tam=34, fijo=True),
    L_texto("en unos 30 años", 1150, 702, a="i", p=2, dt=8, fijo=True),
    L_archivo(1500, 880, w=420, c=0, dt=60, fijo=True)],
   cam=[dict(x=900, y=600, z=0.8), dict(p=0, dt=6, x=CAMX, y=CAMY, z=1.8, dur=40)],
   clips=[OLIVOS], fuente="La Moncloa, 2-12-2025 · Maldita")

LZ(41, [(41, 0), (41, "Según The Objective")], [
    L_titulo("España pierde el estatus de *país libre*", 960, 180, tam=76, marca=0, dtMarca=20),
    L_archivo(560, 600, w=640, c=0, dt=6),
    L_cifra("≈ 120", 1380, 520, p=1, tam=170, color="rojo"),
    L_texto("certificados de exportación bloqueados", 1380, 640, p=1, dt=10),
    L_pildora("a unos 40 países", 1380, 750, p=1, dt=20, color="azul", tam=42)],
   cam=[dict(x=960, y=520, z=1.0)], clips=[SELLO], fuente="The Objective")

LZ(42, [(42, 0), (42, "y el resto"), (42, "Japón y México")], [
    mapa2(),
    L_mancha(BCN + [BCN[0]], color="rojo", op=0.7, dt=10),
    L_rotulo("China cumplió", PX, 170, a="i", tam=56),
    L_pildora("Solo la provincia de Barcelona", PX, 280, a="i", dt=14, color="rojo", tam=26),
    L_texto("se queda sin vender a China", PX, 340, a="i", dt=20),
    L_mancha([g2(*q) for q in ESPANA], p=1, color="azul", op=0.3),
    L_pildora("El resto vuelve a vender", PX, 450, a="i", p=1, dt=8, color="azul", tam=32),
    L_texto("a China el 1 de diciembre", PX, 510, a="i", p=1, dt=14),
    L_pildora("Japón y México", PX, 620, a="i", p=2, color="tinta", tam=36),
    L_texto("veto a todo el país", PX, 685, a="i", p=2, dt=10), L_texto("según la prensa", PX, 721, a="i", p=2, dt=12),
    L_foto("g_barco", 1560, 1000, 400, p=2, dt=6)],
   cam=[dict(x=960, y=540, z=1.0)],
   fuente="Interempresas · OKDiario")

LZ(43, [(43, 0), (43, "Y un dato"), (43, "El origen")], [
    L_pildora("Octubre de 2026 · Ministerio de Agricultura", 960, 150, color="tinta", tam=36),
    L_tabla(360, 260, 2, 1, 600, 320, color="tinta", w=3, dt=6),
    L_cifra("423", 660, 400, tam=170, color="rojo"), L_texto("jabalíes positivos", 660, 520, dt=10),
    L_cifra("78", 1260, 400, dt=14, tam=170, color="rojo"), L_texto("focos", 1260, 520, dt=24),
    L_pildora("Ningún cerdo de granja infectado", 960, 700, p=1, color="azul", tam=46),
    L_texto("El origen del virus sigue bajo investigación judicial", 840, 820, p=2),
    L_archivo(1600, 880, w=380, c=0, p=1, dt=10)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=960, y=560, z=1.0, dur=24)],
   clips=[OLIVOS], fuente="MAPA, 22-10-2026 · Agronews CyL · Interempresas · Maldita")

LZ(44, [(44, 0), (44, "diez céntimos"), (44, "En el primer semestre")], [
    L_titulo("Pero el precio *sí se contagió*", 1100, 160, a="i", tam=56, ancho=760, marca=0, dtMarca=20),
    ejes_cerdo(dt=QUIETO),
    L_punto(XA, ycer(2.025), dt=QUIETO, pulso=False), L_texto("abril de 2023", XA, 980, dt=QUIETO),
    L_rotulo("2,025", XA, ycer(2.025) - 50, dt=QUIETO, tam=48, color="rojo"),
    L_traza([[XD, 920], [XD, 280]], dt=10, color="gris", w=2, dur=14),
    L_texto("dic. 2025", XD, 980, dt=14),
    L_pildora("La mayor bajada desde el euro", XD - 40, 250, a="d", p=1, color="rojo", tam=34),
    L_texto("−10 céntimos en una sesión", XD - 40, 305, a="d", p=1, dt=10),
    L_traza([[XA, ycer(2.025)], [XS, ycer(1.18)]], p=2, color="rojo", w=6, dur=34),
    L_punto(XS, ycer(1.18), p=2, dt=30), L_texto("1.er sem. 2026", XS, 980, p=2, dt=30),
    L_cifra("1,18 €/kg", XS, ycer(1.18) - 90, p=2, dt=34, tam=86, color="rojo", fija=True),
    L_texto("tramo dibujado sin datos intermedios", 900, 880, p=2, dt=40, tam=20)],
   cam=[dict(x=1000, y=560, z=1.0)],
   fuente="Diari de Tarragona · ARA (Unió de Pagesos), 8-7-2026")

LZ(45, [(45, 0), (45, "Por debajo")], [
    ejes_cerdo(dt=QUIETO),
    L_punto(XA, ycer(2.025), dt=QUIETO, pulso=False), L_rotulo("2,025", XA, ycer(2.025) - 50, dt=QUIETO, tam=48, color="rojo"),
    L_traza([[XA, ycer(2.025)], [XS, ycer(1.18)]], dt=QUIETO, color="rojo", w=6),
    L_punto(XS, ycer(1.18), dt=QUIETO), L_rotulo("1,18", XS + 40, ycer(1.18) + 50, a="i", dt=QUIETO, tam=48, color="rojo"),
    L_cifra("−30 %", 1350, 250, dt=6, tam=200, color="rojo", fija=True),
    L_titulo("Por debajo de lo que *cuesta criarlo*", 850, 790, p=1, tam=64, marca=0, dtMarca=20),
    L_foto("g_monedas", 1780, 900, 120, dt=12)],
   cam=[dict(x=1000, y=560, z=1.0), dict(p=1, x=1000, y=580, z=1.03, dur=26)],
   fuente="ARA (Unió de Pagesos), 8-7-2026")

LZ(46, [(46, 0), (46, "Y calcula"), (46, "Es su estimación")], [
    L_pildora("Unió de Pagesos", 960, 150, color="tinta", tam=42),
    L_cifra("−19,62 €", 560, 420, tam=150, color="rojo", fija=True), L_texto("perdió el ganadero catalán por cada cerdo", 560, 540, dt=10),
    L_cifra("≈ 1.000 M€", 1380, 420, p=1, tam=150, color="rojo"), L_texto("lo que ha costado la peste en España", 1380, 540, p=1, dt=10),
    L_nota("es su estimación", 1380, 660, p=1, dt=60, tam=58),
    L_archivo(960, 860, w=440, c=0, dt=12)],
   cam=[dict(x=960, y=520, z=1.0)], clips=[CAMPO], fuente="ARA (Unió de Pagesos), 8-7-2026")

YC = 560   # la cadena del kilo
ESTACIONES = [(360, "Granja"), (760, "Matadero y fábrica"), (1160, "Distribución"), (1560, "Súper")]


def cadena(dt=0, p=0):
    it = [L_traza([[360, YC], [1560, YC]], p=p, dt=dt, color="tinta", w=4, dur=26)]
    for j, (x, t) in enumerate(ESTACIONES):
        it += [L_punto(x, YC, p=p, dt=dt + 6 + 6 * j, r=18, color="rojo" if j in (0, 3) else "gris", pulso=False),
               L_rotulo(t, x, YC + 70, p=p, dt=dt + 8 + 6 * j, tam=32, color="tinta" if j in (0, 3) else "gris")]
    return it


LZ(47, [(47, 0), (47, "el ganadero cobraba"), (47, "En el súper")], [
    L_rotulo("La paradoja del precio", 960, 170, tam=76),
    cadena(dt=6),
    L_cifra("1,30 €/kg", 360, 400, p=1, tam=90, color="rojo", fija=True), L_texto("cobraba el ganadero", 360, 470, p=1, dt=10),
    L_cifra("6,90 €/kg", 1560, 400, p=2, tam=90, color="rojo", fija=True), L_texto("la carne de cerdo en el súper", 1560, 470, p=2, dt=10),
    L_archivo(960, 900, w=440, c=0, p=2, dt=14)],
   cam=[dict(x=960, y=540, z=1.0)], clips=[PRECIOS], fuente="COAG vía Directo al Paladar, 7-5-2026")

LZ(48, [(48, 0), (48, "Y el cliente")], [
    cadena(dt=QUIETO),
    L_rotulo("1,30 €/kg", 360, 400, dt=QUIETO, tam=56, color="rojo"), L_rotulo("6,90 €/kg", 1560, 400, dt=QUIETO, tam=56, color="rojo"),
    L_texto("En dos años", 960, 170, dt=4),
    L_flecha([[360, 700], [360, 900]], dt=8, w=8, color="rojo"),
    L_cifra("−28,9 %", 400, 820, a="i", dt=16, tam=100, color="rojo", fija=True), L_texto("el ganadero", 404, 900, a="i", dt=22),
    L_flecha([[1560, 900], [1560, 700]], p=1, w=8, color="azul"),
    L_cifra("+6,9 %", 1520, 820, a="d", p=1, dt=8, tam=100, color="azul", fija=True), L_texto("el cliente", 1516, 900, a="d", p=1, dt=14)],
   cam=[dict(x=960, y=600, z=1.0)], fuente="COAG vía Directo al Paladar (abril de 2024 a abril de 2026)")

LZ(49, [(49, 0), (49, "No hay un estudio"), (49, "Lo único")], [
    cadena(dt=QUIETO),
    L_rotulo("1,30 €/kg", 360, 400, dt=QUIETO, tam=56, color="rojo"), L_rotulo("6,90 €/kg", 1560, 400, dt=QUIETO, tam=56, color="rojo"),
    L_traza([[460, 470], [460, 440], [1460, 440], [1460, 470]], dt=6, color="tinta", w=3, dur=20),
    L_rotulo("¿Dónde se queda la diferencia?", 960, 300, dt=20, tam=56),
    L_pildora("Sin estudio oficial de la cadena desde 2013", 960, 760, p=1, color="azul", tam=38),
    chorizo(960, 960, 320, 84, color="rojo", p=2),
    L_nota("el cerdo barato no ha llegado a tu chorizo", 960, 1090, p=2, dt=12, tam=54)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=2, x=960, y=760, z=1.0, dur=26)],
   fuente="COAG vía Directo al Paladar, 7-5-2026")

# ============================================================ 50-53 · parte 5: las marcas vuelven
capitulo(50, 5, "Las marcas *vuelven*", "El giro final", CLIENTA)

LZ(51, [(51, 0), (51, "Y en su informe")], [
    L_pildora("Alimarket · informe de 2025", 520, 200, color="tinta", tam=36, sale=1),
    L_titulo("Marca blanca de embutido: primeros signos de *frenazo* en cinco años", 520, 400, tam=56, ancho=820, marca=0, dtMarca=60, sale=1),
    L_pildora("Alimarket · informe de 2026", 1440, 200, p=1, color="tinta", tam=36),
    L_texto("Cuánto crece cada una", 1100, 470, a="i", p=1, dt=6),
    L_barra(1340, 580, 200, p=1, dt=10, color="#8A867F", etiqueta="Marca blanca", valor="× 1", h=70),
    L_barra(1340, 720, 400, p=1, dt=20, color="rojo", etiqueta="Fabricante", valor="× 2", h=70),
    L_nota("la marca de fabricante recupera terreno", 1340, 880, p=1, dt=34, tam=50),
    L_archivo(560, 830, w=480, c=0, dt=20)],
   cam=[dict(x=900, y=520, z=1.0), dict(p=1, x=1150, y=540, z=1.0, dur=26)],
   clips=[CLIENTA], fuente="Alimarket, 14-4-2025 y 22-4-2026")

LZ(52, [(52, 0), (52, "con más de"), (52, "¿Y quién")], [
    L_rotulo("En el loncheado", 960, 150, tam=74),
    L_texto("La marca de fabricante tira del lineal por segundo año", 960, 240, dt=8),
    L_cifra("+9 %", 700, 470, p=1, tam=200, color="rojo"), L_texto("más de volumen", 700, 600, p=1, dt=10),
    L_pildora("Campofrío", 1350, 470, p=2, color="rojo", tam=64),
    L_texto("líder de ese crecimiento", 1350, 560, p=2, dt=10),
    L_archivo(1000, 840, w=460, c=0, dt=10)],
   cam=[dict(x=960, y=520, z=1.0)], clips=[NEVERA], fuente="Alimarket, 22-9-2026")

LZ(53, [(53, 0), (53, "pero solo"), (53, "Esa diferencia")], [
    L_texto("Todo el súper · 2025 · lo que se lleva la marca blanca", 300, 200, a="i"),
    L_rotulo("Kilos", 280, 340, a="d", tam=48),
    L_traza([[300, 300], [1500, 300], [1500, 380], [300, 380], [300, 300]], color="tinta", w=3, dur=14),
    L_mancha([[300, 300], [300 + 852, 300], [300 + 852, 380], [300, 380]], dt=10, color="#8A867F"), L_rotulo("71 %", 726, 340, dt=20, tam=56, color="papel"),
    L_rotulo("Euros", 280, 500, a="d", p=1, tam=48),
    L_traza([[300, 460], [1500, 460], [1500, 540], [300, 540], [300, 460]], p=1, color="tinta", w=3, dur=14),
    L_mancha([[300, 460], [300 + 720, 460], [300 + 720, 540], [300, 540]], p=1, dt=10, color="#8A867F"), L_rotulo("60 %", 660, 500, p=1, dt=20, tam=56, color="papel"),
    L_mancha([[1020, 460], [1152, 460], [1152, 540], [1020, 540]], p=2, color="rojo", op=0.85),
    L_traza([[1152, 300], [1152, 560]], p=2, dt=4, color="rojo", w=3, dur=10),
    L_nota("aquí viven las marcas", 1180, 640, a="i", p=2, dt=10, tam=56),
    L_texto("lo que la gente está dispuesta", 1184, 720, a="i", p=2, dt=20),
    L_texto("a pagar de más", 1184, 756, a="i", p=2, dt=22),
    L_archivo(560, 840, w=440, c=0, p=2, dt=14)],
   cam=[dict(x=960, y=440, z=1.0), dict(p=2, x=1000, y=560, z=1.0, dur=24)],
   clips=[CAJA], fuente="Circana vía Alimarket, 18-2-2026")

# ============================================================ 54-57 · cierre
abre(54, [(54, 0)], CHORI, extra=[
    L_titulo("2 de cada 3 chorizos sin marca… y ElPozo *en más casas que nadie*", 116, 860, a="i", tam=80, ancho=1600, color="blanco", sombra=True,
             fijo=True, marca=0, dtMarca=60, dt=6)])

LZ(55, [(55, 0), (55, "La del kilo"), (55, "Y la ganaron")], [
    L_rotulo("Dos guerras distintas", 960, 150, tam=80),
    L_pildora("La guerra del kilo barato", 520, 330, p=1, color="tinta", tam=44),
    [chorizo(300 + 220 * j, 470 + 110 * (j % 2), 180, 52, color=BLANCA, p=1, dt=6 + 6 * j) for j in range(3)],
    L_rotulo("La ganó la marca blanca", 520, 700, p=1, dt=24, tam=50, color="rojo"),
    L_pildora("Incarlopsa", 330, 830, p=2, color="azul", tam=40), L_pildora("Tarradellas", 720, 830, p=2, dt=10, color="azul", tam=40),
    L_texto("fábricas que casi nadie conoce", 520, 910, p=2, dt=18),
    L_foto("g_camion", 1450, 700, 620, p=2, dt=6)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=960, y=560, z=1.0, dur=24)])

LZ(56, [(56, 0), (56, "Ya no pelean"), (56, "Pelean por el loncheado"), (56, "Aunque")], [
    L_rotulo("Las marcas han cambiado de batalla", 960, 150, tam=74),
    L_pildora("El kilo", 960, 300, p=1, color="#8A867F", tam=46), tacha(960, 300, p=1, dt=10, s=40),
    L_pildora("El loncheado", 400, 480, p=2, color="rojo", tam=40),
    L_pildora("La novedad", 900, 480, p=2, dt=14, color="rojo", tam=40),
    L_pildora("3 de cada 4 neveras", 1450, 480, p=2, dt=28, color="rojo", tam=40),
    L_pildora("Un incendio", 700, 760, p=3, color="tinta", tam=40), L_pildora("Una riada", 1220, 760, p=3, dt=10, color="tinta", tam=40),
    L_nota("y siguen ahí", 960, 880, p=3, dt=24, tam=60),
    L_archivo(1640, 860, w=420, c=0, p=3, dt=6)],
   cam=[dict(x=960, y=440, z=1.0), dict(p=3, x=960, y=520, z=1.0, dur=24)],
   clips=[GRUAS])

LZ(57, [(57, 0), (57, "Las marcas se están")], [
    [chorizo(420 + 260 * j, 300, 200, 60, color=BLANCA, dt=4 + 6 * j) for j in range(3)],
    L_titulo("La marca blanca ganó *la guerra del precio*", 600, 470, tam=64, marca=0, dtMarca=30, ancho=900),
    nevera(1500, 220, 380, 600, p=1, luz=True),
    chorizo(1500, 420, 240, 66, color="rojo", p=1, dt=20),
    L_titulo("Las marcas se están quedando *con la nevera*", 960, 960, p=1, dt=30, tam=80, marca=1, dtMarca=50, ancho=1800)],
   cam=[dict(x=900, y=480, z=1.0), dict(p=1, x=1000, y=620, z=0.95, dur=30)])

if __name__ == "__main__":
    G.escribe("EMBUTIDOS")
