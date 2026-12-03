"""BURGER KING · «Por qué Burger King gana más con la bebida que con la hamburguesa» — edición «lienzo» (Vox × Johnny Harris).

Papel kraft (el de las bolsas de comida rápida) y una cámara que viaja por un lienzo grande
(remotion/src/vox/video/lienzo.tsx). Recursos propios de este vídeo: el vaso de cartón dibujado y partido en capas
(coste en rojo abajo, lo que deja arriba), que vuelve varias veces; la moneda de 1 € con la porción de 2,5 céntimos;
la bandeja vista desde arriba; la comanda de cocina con el desglose del menú; las dos comandas de 2024 (una se
alarga, otra se encoge); las líneas de precios 2005-2008; la tarta alquiler/marca de McDonald's.
Aviso que se repite: Burger King no publica márgenes por producto; todo va dicho como «sector» o «cuenta nuestra».
La versión anterior («libre», rechazada) está en vox/flujo/viejos/burger_libre.py.

    python burger.py      -> vox/burger.spec.json
"""
import math
from planos import *

MARCA = {"nombre": "BURGER KING", "color": "#D62300", "claro": "#F5EBDC", "oscuro": "#502314", "acento": "#FFB800"}
G = Guion("burger", MARCA, medios=["parallax2/proyecto/stock_burger", "parallax2/proyecto/stock_bar",
                                   "parallax2/proyecto/stock_aeropuerto", "parallax2/proyecto/stock_banco"],
          estilo=dict(nombre="vox_jh_burger", cortes=["corte"], grano=0.06, vineta=0.2))
G.relevo = False
G.paleta = dict(papel="#D9C9A8", rojo="#B5321F", azul="#2D3A2E", ama="#F2C14E", cond="M Black", texto="#5B4E3A")
P = por_parrafos(G, "BURGER_MENU")
LZ = G.lienzo

# metraje (nombre completo: un solo fichero por alias; todos revisados con fotograma)
HERO = "cheeseburger_10"
PAN = "burger_assembly_15"
PARRILLA = "burger_grill_patty_11"
FUEGO = "cook_flipping_burgers_20"
PATATAS = "french_fries_12"
COCINA = "kitchen_staff_working_21"
COCINA2 = "restaurant_kitchen_18"
VACAS = "cattle_farm_36"
TARJETA = "paying_card_terminal_25"
CENTIMOS = "euro_coins_56"
BILLETES = "euro_banknotes_53"
BILLETES2 = "cash_register_coins_24"
CONTRATO = "contract_signing_42"
LLAVES = "keys_handover_48"
APRETON = "business_handshake_franchise_41"
COMEN = "family_eating_restaurant_34"
CONSEJO = "executives_meeting_boardroom_table_150"
ALQUILER = "for_lease_sign_building_252"
CIUDAD = "aerial_city_real_estate_117"

BLANCO_V = "#F7F1E6"
TIQUE = "#FFFDF7"


def abre(de, pasos, clip, rotulo=None, sub=None, extra=(), fuente=None, clips=()):
    """Metraje a sangre sin oscurecer + rótulo de lugar/idea abajo a la izquierda (Johnny Harris)."""
    it = []
    if rotulo:
        it += [L_rotulo(rotulo, 120, 900, a="i", tam=70, color="blanco", fijo=True, sombra=True, dt=8),
               L_traza([[122, 952], [122 + min(1500, 38 * len(rotulo)), 952]], color="ama", w=5, dt=16, dur=14, fijo=True)]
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


def circ(cx, cy, r, n=32, a0=0.0, a1=2 * math.pi):
    return [[round(cx + r * math.cos(a0 + (a1 - a0) * j / n)), round(cy - r * math.sin(a0 + (a1 - a0) * j / n))] for j in range(n + 1)]


def rect(x0, y0, x1, y1):
    return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]


def vaso(x, y, w, h, p=0, dt=0, coste=None, pc=None, dtc=0, pm=None, dtm=0, sale=None):
    """Vaso de cartón dibujado (x = centro, y = borde de arriba). coste = parte del precio que es coste (capa roja de abajo,
    entra en el paso pc); el resto, lo que deja, se llena en amarillo en el paso pm."""
    def hw(yy):
        return w / 2 - 0.14 * w * (yy - y) / h
    cuerpo = [[x - w / 2, y], [x + w / 2, y], [x + 0.36 * w, y + h], [x - 0.36 * w, y + h]]
    it = [L_mancha(cuerpo, p=p, dt=dt, color=BLANCO_V, sale=sale)]
    if coste is not None and pm is not None:
        yb = y + h - coste * h
        it.append(L_mancha([[x - hw(y + 6), y + 6], [x + hw(y + 6), y + 6], [x + hw(yb), yb], [x - hw(yb), yb]], p=pm, dt=dtm, color="ama", sale=sale))
    if coste is not None and pc is not None:
        yb = y + h - coste * h
        it.append(L_mancha([[x - hw(yb), yb], [x + hw(yb), yb], [x + 0.36 * w, y + h], [x - 0.36 * w, y + h]], p=pc, dt=dtc, color="rojo", sale=sale))
    it += [L_traza(cuerpo + [cuerpo[0]], p=p, dt=dt, color="tinta", w=5, dur=16, sale=sale),
           L_mancha(rect(x - w / 2 - 12, y - 30, x + w / 2 + 12, y), p=p, dt=dt + 8, color="#EFE3CC", sale=sale),
           L_traza(rect(x - w / 2 - 12, y - 30, x + w / 2 + 12, y) + [[x - w / 2 - 12, y - 30]], p=p, dt=dt + 8, color="tinta", w=4, dur=10, sale=sale),
           L_traza([[x + 0.1 * w, y - 30], [x + 0.2 * w, y - 30 - 0.2 * h]], p=p, dt=dt + 12, color="rojo", w=max(8, w * 0.05), dur=8, sale=sale)]
    return it


def moneda_tarta(cx, cy, r, frac, p=0, dt=0, pw=None, dtw=0):
    """Moneda de 1 € dibujada; en el paso pw se marca en rojo la porción `frac`."""
    it = [L_mancha(circ(cx, cy, r, 48), p=p, dt=dt, color="#E2C46E"),
          L_circulo(cx, cy, r, r, p=p, dt=dt, color="tinta", w=5, dur=16),
          L_circulo(cx, cy, r - 30, r - 30, p=p, dt=dt + 6, color="tinta", w=2, dur=14),
          L_rotulo("1 €", cx, cy + 6, p=p, dt=dt + 10, tam=round(r * 0.55))]
    if pw is not None:
        a0 = math.pi / 2
        it.append(L_mancha([[cx, cy]] + circ(cx, cy, r, 6, a0, a0 - 2 * math.pi * frac), p=pw, dt=dtw, color="rojo"))
        it.append(L_traza([[cx, cy], [cx, cy - r]], p=pw, dt=dtw, color="tinta", w=3, dur=6))
    return it


def comanda(x, y, filas, w=760, fh=92, titulo="Comanda", total=None, p=0, dt=0, tamV=46, tamT=46):
    """Comanda de cocina: papel blanco con bordes dentados arriba y abajo; filas = [(concepto, valor, paso, dt, color)];
    total = (texto, valor, paso, dt). Separadores a trazos."""
    n = len(filas)
    alto = 120 + n * fh + (140 if total else 30)
    arriba = [[x + k * w / 20, y + (0 if k % 2 else 12)] for k in range(21)]
    abajo = [[x + w - k * w / 20, y + alto + (12 if k % 2 else 0)] for k in range(21)]
    it = [L_mancha(arriba + abajo, p=p, dt=dt, color=TIQUE),
          L_rotulo(titulo, x + w / 2, y + 62, p=p, dt=dt + 4, tam=40, color="rojo")]
    for j, f in enumerate(filas):
        lab, val, pp, dd, col = (list(f) + [0, 0, "tinta"])[:5]
        yy = y + 110 + fh * j + fh / 2
        it += [L_texto(lab, x + 34, yy, a="i", tam=24, p=pp, dt=dd, color="tinta"),
               L_rotulo(val, x + w - 34, yy, a="d", tam=tamV, p=pp, dt=dd + 4, color=col)]
        for k in range(12):
            x0 = x + 30 + k * (w - 60) / 12
            it.append(L_traza([[x0, yy + fh / 2], [x0 + (w - 60) / 24, yy + fh / 2]], p=pp, dt=dd + 6, w=2, color="#A89A80", dur=4))
    if total:
        lab, val, pp, dd = total
        yy = y + 110 + fh * n + 66
        it += [L_traza([[x + 30, yy - 48], [x + w - 30, yy - 48]], p=pp, dt=dd, w=5, color="tinta", dur=10),
               L_texto(lab, x + 34, yy, a="i", tam=26, p=pp, dt=dd + 4, color="tinta"),
               L_rotulo(val, x + w - 34, yy, a="d", tam=tamT, p=pp, dt=dd + 8, color="rojo")]
    return it


def bandeja(cx, cy, p=0, dt=0, w=1000, h=560):
    """Bandeja de menú vista desde arriba: hamburguesa, patatas y vaso, dibujados."""
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    it = [L_mancha(rect(x0, y0, x1, y1), p=p, dt=dt, color="#7A5A3C"),
          L_mancha(rect(x0 + 24, y0 + 24, x1 - 24, y1 - 24), p=p, dt=dt + 2, color="#8C6A48"),
          L_traza(rect(x0, y0, x1, y1) + [[x0, y0]], p=p, dt=dt, color="tinta", w=4, dur=14)]
    bx, by = cx - 0.27 * w, cy + 20
    it += [L_mancha(circ(bx, by, 150, 40), p=p, dt=dt + 8, color="#D9A55B"),
           L_circulo(bx, by, 150, 150, p=p, dt=dt + 8, color="tinta", w=4, dur=12),
           L_circulo(bx, by, 112, 112, p=p, dt=dt + 12, color="#B07A35", w=3, dur=10)]
    for k, (dx, dy) in enumerate([(-50, -40), (10, -70), (60, -10), (-20, 30), (40, 60), (-70, 40)]):
        it.append(L_traza([[bx + dx, by + dy], [bx + dx + 14, by + dy - 6]], p=p, dt=dt + 14 + k, color="#F7EBD0", w=6, dur=3))
    fx, fy = cx + 0.02 * w, cy + 60
    for k in range(7):
        xx = fx - 75 + k * 25
        it.append(L_traza([[xx, fy - 40], [xx + (6 if k % 2 else -4), fy - 150 - 18 * (k % 3)]], p=p, dt=dt + 14 + k, color="ama", w=14, dur=6))
    it += [L_mancha([[fx - 110, fy - 50], [fx + 110, fy - 50], [fx + 80, fy + 130], [fx - 80, fy + 130]], p=p, dt=dt + 12, color="rojo"),
           L_traza([[fx - 110, fy - 50], [fx + 110, fy - 50], [fx + 80, fy + 130], [fx - 80, fy + 130], [fx - 110, fy - 50]], p=p, dt=dt + 12, color="tinta", w=4, dur=10)]
    vx, vy = cx + 0.3 * w, cy - 40
    it += [L_mancha(circ(vx, vy, 105, 40), p=p, dt=dt + 16, color=BLANCO_V),
           L_circulo(vx, vy, 105, 105, p=p, dt=dt + 16, color="tinta", w=4, dur=10),
           L_circulo(vx, vy, 80, 80, p=p, dt=dt + 20, color="#A89A80", w=3, dur=8),
           L_punto(vx + 20, vy - 15, p=p, dt=dt + 22, r=12, color="rojo")]
    return it


def tique_largo(x, y, w, alto, p=0, dt=0, lineas=8):
    """Tique estrecho (para comparar pedidos): papel blanco con dientes abajo y líneas de texto simuladas."""
    dientes = [[x + w - k * w / 10, y + alto + (12 if k % 2 else 0)] for k in range(11)]
    it = [L_mancha([[x, y], [x + w, y]] + dientes, p=p, dt=dt, color=TIQUE)]
    paso = (alto - 120) / lineas
    for k in range(lineas):
        yy = y + 50 + k * paso
        it.append(L_traza([[x + 30, yy], [x + 30 + (w - 60) * (0.55 + 0.4 * ((k * 37) % 10) / 10), yy]], p=p, dt=dt + 4 + k, color="#A89A80", w=6, dur=5))
    return it


# =============================================================== GANCHO
abre(0, [(0, 0), (0, "sale en el cartel"), (0, "en los anuncios"), (0, "y en el nombre"), (0, "Es la estrella")], HERO, extra=[
    L_rotulo("En el cartel", 1800, 300, a="d", p=1, tam=56, color="blanco", fijo=True, sombra=True),
    L_rotulo("En los anuncios", 1800, 390, a="d", p=2, tam=56, color="blanco", fijo=True, sombra=True),
    L_rotulo("En el nombre del menú", 1800, 480, a="d", p=3, tam=56, color="blanco", fijo=True, sombra=True),
    L_titulo("Es *la estrella*", 1800, 900, a="d", p=4, tam=110, color="blanco", sombra=True, fijo=True, marca=4, dtMarca=10)])

LZ(1, [(1, 0), (1, "no es la hamburguesa"), (1, "Es el vaso"), (2, 0), (2, "Y se cobra")], [
    L_titulo("Lo que *más margen* deja", 960, 140, tam=72, marca=0, dtMarca=40),
    L_texto("según los números del sector", 960, 215, dt=10),
    L_archivo(520, 470, w=640, c=0, dt=6),
    L_rotulo("La hamburguesa", 520, 740, p=1, tam=50),
    L_traza([[290, 744], [750, 738]], p=1, dt=10, color="rojo", w=8, dur=8),
    vaso(1300, 370, 380, 510, p=2, coste=0.13, pc=3, pm=4),
    L_rotulo("El vaso de cartón", 1300, 950, p=2, dt=10, tam=50, color="rojo"),
    L_rotulo("≈ 0,30 €", 1560, 840, a="i", p=3, dt=8, tam=50, color="rojo"),
    L_texto("servirlo", 1560, 890, a="i", p=3, dt=12),
    L_rotulo("> 2 €", 1560, 420, a="i", p=4, dt=8, tam=70, color="tinta"),
    L_texto("lo que se cobra", 1560, 480, a="i", p=4, dt=12)],
   clips=[PAN], fuente="números del sector · Modern Restaurant Management, 07-07-2026")

LZ(3, [(3, 0), (3, "La empresa que opera"), (3, "vendió en dos mil"), (3, "¿Sabes cuánto"), (3, "Unos dos céntimos")], [
    L_titulo("Otra *paradoja*", 960, 140, tam=76, marca=0, dtMarca=16),
    L_texto("la empresa que opera los Burger King de España", 520, 290, p=1),
    L_cifra("> 1.500 M€", 520, 410, p=2, tam=110, color="azul", fija=True),
    L_texto("ventas en 2025", 520, 500, p=2, dt=8),
    L_archivo(520, 760, w=560, c=0, p=1, dt=8),
    L_texto("de cada euro vendido, ¿cuánto queda?", 1380, 250, p=3),
    moneda_tarta(1380, 580, 260, 0.025, p=3, dt=4, pw=4),
    L_rotulo("≈ 2,5 céntimos", 1380, 920, p=4, dt=8, tam=60, color="rojo")],
   clips=[TARJETA], fuente="Alimarket, 08-07-2026 · cuenta nuestra")

LZ(4, [(4, 0), (4, "Una bebida"), (4, "una hamburguesa que"), (4, "y una empresa"), (4, "Para entenderlo")], [
    L_titulo("¿Cómo encaja *todo esto*?", 960, 140, tam=76, marca=0, dtMarca=20),
    vaso(400, 300, 200, 280, p=1, coste=0.13, pc=1, dtc=10, pm=1, dtm=16),
    L_rotulo("La bebida", 400, 660, p=1, dt=6, tam=48),
    L_texto("deja casi todo lo que cobra", 400, 720, p=1, dt=12),
    L_archivo(960, 440, w=420, c=0, p=2),
    L_rotulo("La hamburguesa", 960, 660, p=2, dt=6, tam=48),
    L_texto("deja mucho menos", 960, 720, p=2, dt=12),
    L_foto("g_monedas", 1520, 580, 150, p=3),
    L_rotulo("La empresa", 1520, 660, p=3, dt=6, tam=48),
    L_texto("gana céntimos", 1520, 720, p=3, dt=12),
    L_titulo("Hay que *desmontar la bandeja*", 960, 900, p=4, tam=72, marca=4, dtMarca=20)],
   clips=[PARRILLA])

LZ((4, "Pero antes"), [(4, "Pero antes"), (4, "Búrguer King no publica"), (4, "Lo que vas a oír"), (4, "Y lo diremos")], [
    L_rotulo("Una advertencia", 760, 180, tam=66, color="rojo"),
    L_titulo("Burger King *no publica* cuánto gana con cada producto", 760, 400, p=1, tam=62, ancho=1000, marca=1, dtMarca=30),
    L_pildora("Números del sector", 760, 620, p=2, color="azul", tam=44),
    L_pildora("Cuentas nuestras", 760, 720, p=2, dt=12, color="azul", tam=44),
    L_nota("y lo diremos cada vez", 760, 850, p=3, tam=56),
    L_foto("g_tique", 1560, 1000, 420, dt=8)])

# =============================================================== PARTE 1 · EL VASO
capitulo(5, 1, "El *vaso*", "Céntimos de coste, euros de precio", TARJETA)

LZ((5, "Viene en jarabe"), [(5, "Viene en jarabe"), (5, "que la máquina mezcla"), (5, "con agua"), (5, "y gas"), (5, "Según un distribuidor"),
                            (5, "eso puede recortar")], [
    L_rotulo("El refresco de máquina", 960, 140, tam=56),
    L_texto("no viene en lata", 960, 205, dt=8),
    L_rotulo("Jarabe", 300, 380, tam=64, color="rojo"), L_texto("concentrado", 300, 440, dt=6),
    L_rotulo("+", 540, 380, p=1, tam=64), L_rotulo("Agua", 760, 380, p=2, tam=64, color="azul"),
    L_rotulo("+", 980, 380, p=3, tam=64), L_rotulo("Gas", 1170, 380, p=3, dt=6, tam=64, color="azul"),
    L_rotulo("=", 1360, 380, p=3, dt=14, tam=64), L_rotulo("Refresco", 1620, 380, p=3, dt=20, tam=64),
    L_circulo(1620, 382, 200, 70, p=3, dt=28, color="rojo", w=4),
    L_nota("en el momento", 1620, 480, p=3, dt=34, tam=52),
    L_texto("lata o botella", 520, 650, a="d", p=4), L_barra(560, 650, 800, p=4, dt=4, color="tinta", h=64),
    L_texto("de máquina", 520, 760, a="d", p=5), L_barra(560, 760, 400, p=5, dt=4, color="rojo", h=64),
    L_pildora("Hasta −50 % de coste", 1180, 760, p=5, dt=20, color="azul", tam=40),
    L_texto("coste de la bebida · según un distribuidor de hostelería", 860, 860, p=4, dt=10),
    L_archivo(1620, 950, w=380, c=0, p=4, dt=6)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=4, x=960, y=580, z=1.0, dur=24)],
   clips=[COCINA], fuente="Parts Town (distribuidor de hostelería)")

LZ(6, [(6, 0), (6, "Tim Jarms"), (6, "lo explicaba")], [
    L_rotulo("Julio de 2026", 480, 220, tam=56, color="rojo"),
    L_rotulo("Tim Harms", 480, 380, p=1, tam=72),
    L_texto("consultor en contratos de bebidas", 480, 450, p=1, dt=8),
    L_texto("para restaurantes", 480, 490, p=1, dt=12),
    L_recorte("Un consultor explica *cuánto deja un refresco*", 1320, 380, w=880, tam=56, marca=2, dtMarca=10, rot=1, p=2,
              cabecera="Problemas Millonarios · Hemeroteca", fecha="Julio de 2026", fuente="Modern Restaurant Management", lineas=2),
    L_foto("g_periodico", 1320, 960, 600, p=2, dt=10)],
   fuente="Modern Restaurant Management, 07-07-2026")

LZ((6, "Un refresco de máquina normal"), [(6, "Un refresco de máquina normal"), (6, "Servirlo cuesta"), (6, "Deja casi dos"), (6, "Un ochenta y seis")], [
    comanda(240, 120, [("Precio de venta", "≈ 2,30 €", 0, 6), ("Servirlo cuesta", "≈ 0,32 €", 1, 0, "rojo")], w=760,
            titulo="Un refresco de máquina", total=("Beneficio bruto", "≈ 2 €", 2, 0)),
    vaso(1400, 300, 360, 520, coste=0.14, pc=1, dtc=6, pm=2, dtm=6),
    L_cifra("86 %", 1720, 560, p=3, tam=110, color="rojo", fija=True),
    L_texto("de margen", 1720, 650, p=3, dt=8),
    L_archivo(620, 760, w=400, c=0, p=1, dt=8),
    L_texto("Estados Unidos · cifras pasadas a euros", 620, 940, p=1, dt=14)],
   clips=[CENTIMOS], fuente="Tim Harms, Modern Restaurant Management, 07-07-2026 · cifras pasadas a euros")

LZ(7, [(7, 0), (7, "Ojo"), (7, "Pero dan el orden"), (7, "Céntimos de coste"), (7, "Euros de precio")], [
    L_titulo("«Uno de los productos *con más margen* de toda la carta»", 960, 200, tam=64, ancho=1500, marca=0, dtMarca=40),
    L_texto("Tim Harms", 960, 330, dt=10),
    L_pildora("Cifras de un consultor de EE. UU., no de Burger King", 960, 430, p=1, color="rojo", tam=40),
    L_texto("pero dan el orden de magnitud", 960, 510, p=2),
    L_archivo(560, 720, w=560, c=0, p=3),
    L_rotulo("Céntimos de coste", 560, 920, p=3, dt=6, tam=48, color="rojo"),
    L_archivo(1360, 720, w=560, c=1, p=4),
    L_rotulo("Euros de precio", 1360, 920, p=4, dt=6, tam=48)],
   clips=[CENTIMOS, (BILLETES, 4)], fuente="Tim Harms, Modern Restaurant Management, 07-07-2026")

LZ(8, [(8, 0), (8, "como un sobreprecio"), (8, "Esa no la vamos"), (8, "nadie dice")], [
    L_foto("g_movil", 440, 980, 360),
    L_texto("en internet circula…", 1200, 250),
    L_cifra("+1.000 %", 1200, 470, p=1, tam=190, color="tinta", fija=True),
    L_traza([[820, 360], [1580, 590]], p=2, color="rojo", w=12, dur=8),
    L_traza([[1580, 360], [820, 590]], p=2, dt=6, color="rojo", w=12, dur=8),
    L_pildora("No la vamos a usar", 1200, 700, p=2, dt=10, color="rojo", tam=44),
    L_nota("nadie dice de dónde sale", 1200, 820, p=3, tam=56)],
   fuente="cifra de internet sin fuente: descartada")

LZ(9, [(9, 0), (9, "Un directivo de Uéndis"), (9, "que las bebidas"), (9, "y más fáciles")], [
    L_titulo("En la industria *no es ningún secreto*", 960, 150, tam=72, marca=0, dtMarca=24),
    L_pildora("Un directivo de Wendy's, a los analistas", 560, 320, p=1, color="tinta", tam=38),
    L_titulo("Las bebidas son *muy rentables*", 560, 460, p=2, tam=66, ancho=900, marca=2, dtMarca=20),
    L_rotulo("Añadir una bebida", 560, 640, p=3, tam=46, color="azul"),
    L_nota("es más fácil que", 560, 720, p=3, dt=8, tam=50),
    L_rotulo("un plato nuevo", 560, 800, p=3, dt=14, tam=46),
    L_archivo(1450, 560, w=640, c=0, p=1, dt=6)],
   clips=[CONSEJO], fuente="Axios, 29-04-2026")

LZ((9, "Mac Dónalds"), [(9, "Mac Dónalds"), (9, "Todas las cadenas")], [
    L_rotulo("McDonald's", 960, 230, tam=64),
    L_titulo("Refrescos *de autor*", 960, 370, tam=90, marca=0, dtMarca=16),
    L_nota("todas las cadenas quieren venderte algo de beber", 960, 530, p=1, tam=54),
    L_archivo(960, 810, w=560, c=0, dt=8)],
   clips=[TARJETA], fuente="NBC")

LZ(10, [(10, 0), (10, "Las fuentes del sector"), (10, "en lo más alto"), (10, "cuestan poco"), (10, "Ahora bien"), (10, "no lo publica nadie")], [
    L_titulo("¿Y las *patatas*?", 500, 140, tam=76, marca=0, dtMarca=14),
    L_archivo(500, 420, w=640, c=0, dt=6),
    L_texto("cuestan poco de producir · se venden caras", 500, 660, p=3),
    L_rotulo("Una ración de Burger King", 500, 770, p=4, tam=40),
    L_cifra("¿? €", 500, 870, p=5, tam=100, color="rojo", fija=True),
    L_nota("no lo publica nadie", 500, 975, p=5, dt=8, tam=46),
    L_traza([[1100, 220], [1100, 900]], p=1, color="tinta", w=4, dur=16),
    L_texto("más margen", 1100, 185, p=1, dt=6), L_texto("menos margen", 1100, 940, p=1, dt=10),
    L_punto(1100, 270, p=2), L_rotulo("Refresco", 1150, 270, a="i", p=2, dt=4, tam=52, color="rojo"),
    vaso(1640, 210, 110, 150, p=2, dt=8),
    L_punto(1100, 350, p=2, dt=14), L_rotulo("Patatas", 1150, 350, a="i", p=2, dt=18, tam=52, color="rojo"),
    L_texto("según las fuentes del sector", 1150, 430, a="i", p=2, dt=24)],
   cam=[dict(x=960, y=540, z=0.97)],
   clips=[PATATAS], fuente="Food Republic")

# =============================================================== PARTE 2 · LA HAMBURGUESA
capitulo(11, 2, "La *hamburguesa*", "La carne, lo más caro de la bandeja", FUEGO)

LZ((11, "Las guías"), [(11, "Las guías"), (11, "entre el setenta"), (11, "Muy lejos del vaso"), (11, "La tratan como")], [
    L_rotulo("Lo que se cobra sobre lo que cuesta", 960, 160, tam=50),
    L_texto("guías del sector · esquema", 960, 225, dt=8),
    L_texto("hamburguesa", 430, 380, a="d"),
    L_barra(460, 380, 400, dt=6, color="tinta", h=80), L_texto("coste", 660, 310, dt=10),
    L_barra(860, 380, 300, p=1, color="rojo", h=80), L_rotulo("+70–80 %", 1190, 380, a="i", p=1, dt=14, tam=52, color="rojo"),
    L_texto("refresco", 430, 560, a="d", p=2),
    L_barra(460, 560, 60, p=2, color="tinta", h=80),
    L_barra(520, 560, 1300, p=2, dt=6, color="ama", h=80),
    L_nota("muy lejos del vaso", 1200, 660, p=2, dt=24, tam=54),
    L_pildora("Producto de volumen, no de margen", 760, 790, p=3, color="tinta", tam=44),
    L_archivo(1560, 900, w=420, c=0, p=1, dt=6)],
   clips=[PARRILLA], fuente="guías del sector (dojobusiness)")

LZ(12, [(12, 0), (12, "entre el veinte"), (12, "Es una regla"), (12, "Y el refresco"), (12, "queda muy por debajo")], [
    L_titulo("Una *regla del sector*", 960, 140, tam=76, marca=0, dtMarca=20),
    L_texto("precio de carta = 100 %", 260, 300, a="i", dt=6),
    L_barra(260, 380, 1400, dt=8, color="tinta", h=90),
    L_mancha(rect(540, 330, 680, 430), p=1, color="ama"),
    L_rotulo("20 %", 540, 470, p=1, dt=6, tam=40), L_rotulo("30 %", 680, 470, p=1, dt=10, tam=40),
    L_texto("lo que debería costar la comida", 980, 470, p=1, dt=16),
    L_pildora("Regla del sector · no es una cifra de Burger King", 960, 590, p=2, color="tinta", tam=38),
    L_traza([[442, 320], [442, 440]], p=4, color="rojo", w=10, dur=6),
    L_texto("refresco: ≈ 0,30 € de coste sobre más de 2 €", 260, 720, a="i", p=3),
    L_nota("muy por debajo de la línea", 460, 820, p=3, dt=30, tam=54),
    L_archivo(1500, 860, w=480, c=0, p=1, dt=10)],
   clips=[COCINA], fuente="Toast (guía del sector)")

LZ(13, [(13, 0), (13, "Según la consultora"), (13, "que sigue")], [
    L_titulo("Un dato *español*", 960, 150, tam=80, marca=0, dtMarca=14),
    L_recorte("Simon-Kucher sigue los precios de *1.600 locales y 53.000 productos*", 780, 470, w=1040, tam=56, marca=2, dtMarca=10, rot=-1, p=1,
              cabecera="Problemas Millonarios · Hemeroteca", fecha="30 nov. 2025", fuente="Merca2, 30-11-2025", lineas=2),
    L_archivo(1580, 520, w=480, c=0, p=1, dt=8)],
   clips=[COMEN], fuente="Simon-Kucher, Restaurant Price Tracker, vía Merca2, 30-11-2025")

LZ((13, "en el año hasta"), [(13, "en el año hasta"), (13, "subió en España"), (13, "El refresco"), (13, "La comida rápida")], [
    L_rotulo("España · año hasta octubre de 2025", 960, 150, tam=54),
    L_texto("subida de precios en las cadenas de comida rápida", 960, 215, dt=8),
    L_texto("hamburguesa", 520, 400, a="d", p=1), L_barra(560, 400, 1131, p=1, dt=4, color="rojo", h=80),
    L_rotulo("+8,7 %", 1711, 400, a="i", p=1, dt=24, tam=52, color="rojo"),
    L_texto("refresco", 520, 560, a="d", p=2), L_barra(560, 560, 520, p=2, dt=4, color="azul", h=80),
    L_rotulo("+4,0 %", 1100, 560, a="i", p=2, dt=20, tam=52, color="azul"),
    L_texto("comida rápida", 520, 720, a="d", p=3), L_barra(560, 720, 754, p=3, dt=4, color="tinta", h=80),
    L_rotulo("+5,8 %", 1334, 720, a="i", p=3, dt=20, tam=52),
    L_archivo(1560, 900, w=400, c=0, p=1, dt=10)],
   clips=[PARRILLA], fuente="Simon-Kucher, Restaurant Price Tracker, vía Merca2, 30-11-2025")

LZ(14, [(14, 0), (14, "Nuestra lectura"), (14, "la carne se encarece"), (14, "y la hamburguesa"), (14, "El refresco apenas"), (14, "Ya deja")], [
    L_titulo("¿Por qué *esa diferencia*?", 960, 140, tam=76, marca=0, dtMarca=16),
    L_pildora("Nuestra lectura", 960, 245, p=1, color="tinta", tam=42),
    L_archivo(400, 520, w=480, c=0, p=2),
    L_rotulo("La carne sube", 400, 740, p=2, dt=6, tam=46, color="rojo"),
    L_flecha([[680, 520], [820, 520]], p=3, color="tinta", w=5),
    L_rotulo("La hamburguesa", 1030, 490, p=3, dt=6, tam=46),
    L_texto("tiene que seguirla", 1030, 550, p=3, dt=10),
    vaso(1560, 340, 180, 260, p=4, coste=0.13, pc=4, dtc=8, pm=4, dtm=12),
    L_rotulo("El refresco", 1560, 690, p=4, dt=6, tam=46),
    L_texto("apenas necesita subir", 1560, 750, p=4, dt=10),
    L_nota("ya deja muchísimo", 1560, 840, p=5, tam=54)],
   clips=[VACAS], fuente="Simon-Kucher vía Merca2 · lectura nuestra")

LZ(15, [(15, 0), (15, "Es un ejemplo"), (15, "Pongamos un menú")], [
    L_rotulo("Hagamos la cuenta de una bandeja", 960, 140, tam=54),
    L_pildora("Ejemplo nuestro · no es un dato de la empresa", 960, 215, p=1, color="rojo", tam=38),
    bandeja(860, 590, dt=6),
    L_cifra("≈ 10 €", 1660, 520, p=2, tam=110, color="tinta", fija=True),
    L_texto("un menú de ejemplo", 1660, 610, p=2, dt=8),
    L_archivo(1660, 860, w=380, c=0, dt=10)],
   clips=[HERO], fuente="ejemplo nuestro")

LZ((15, "Si el refresco"), [(15, "Si el refresco"), (15, "y cuesta unos"), (15, "deja unos dos"), (15, "Las patatas"), (15, "probablemente"),
                            (15, "Y la hamburguesa"), (15, "deja bastante")], [
    comanda(200, 110, [("Refresco · precio en el menú", "≈ 2,50 €", 0, 6), ("Refresco · coste", "≈ 0,30 €", 1, 0, "rojo"),
                       ("Refresco · deja", "≈ 2,20 €", 2, 0, "azul"), ("Patatas · coste bajo", "algo parecido", 4, 0, "azul"),
                       ("Hamburguesa · con carne", "menos, en %", 6, 0, "rojo")], w=900, fh=96, titulo="Menú de ejemplo · ≈ 10 €"),
    vaso(1500, 250, 300, 430, coste=0.12, pc=1, dtc=6, pm=2, dtm=6),
    L_archivo(1500, 880, w=440, c=0, p=3, dt=6),
    L_nota("probablemente", 1500, 1030, p=4, tam=48)],
   clips=[PATATAS], fuente="ejemplo nuestro")

LZ(16, [(16, 0), (16, "la hamburguesa te hace"), (16, "La bebida y las patatas")], [
    L_traza([[960, 180], [960, 900]], color="tinta", w=3, dur=16),
    L_titulo("La hamburguesa *te hace entrar*", 500, 250, p=1, tam=62, ancho=760, marca=1, dtMarca=16),
    L_foto("g_fachada", 500, 900, 640, p=1, dt=6),
    L_titulo("La bebida y las patatas *pagan buena parte* de la cuenta", 1420, 270, p=2, tam=58, ancho=760, marca=2, dtMarca=20),
    L_foto("g_tique", 1420, 940, 420, p=2, dt=8)])

# =============================================================== PARTE 3 · EL MENÚ
capitulo(17, 3, "El *menú*", "Nadie entra a por un vaso de refresco", COMEN)

LZ(18, [(18, 0), (18, "Lo encargó"), (18, "con tres mil"), (18, "Se publicó")], [
    L_recorte("Coca-Cola encarga un estudio sobre *el precio del refresco* en el menú", 760, 380, w=1040, tam=56, marca=0, dtMarca=40, rot=-1,
              cabecera="Problemas Millonarios · Hemeroteca", fecha="2009", fuente="QSR Web, 28-06-2009", lineas=2),
    L_pildora("Encargado por Coca-Cola FoodService", 760, 660, p=1, color="tinta", tam=40),
    L_cifra("3.000", 1580, 330, p=2, tam=110, color="azul"),
    L_texto("clientes de hamburgueserías", 1580, 420, p=2, dt=8), L_texto("de Estados Unidos", 1580, 458, p=2, dt=10),
    L_archivo(1580, 720, w=460, c=0, p=2, dt=6),
    L_rotulo("Publicado en 2009", 760, 800, p=3, tam=46)],
   clips=[COMEN], fuente="Coca-Cola FoodService, vía QSR Web, 28-06-2009")

LZ(19, [(19, 0), (19, "el precio del refresco"), (19, "El del conjunto"), (19, "Es decir")], [
    L_rotulo("Precios en hamburgueserías de EE. UU.", 900, 150, tam=50),
    L_traza([[300, 800], [1200, 800]], color="tinta", w=3, dur=14),
    L_traza([[300, 280], [300, 800]], color="tinta", w=3, dur=14),
    L_texto("2005", 300, 850, dt=8), L_texto("mediados de 2008", 1200, 850, dt=12),
    L_texto("0 %", 270, 800, a="d", dt=10),
    L_flecha([[300, 800], [1200, 400]], p=1, color="azul", w=7, dur=24, punta=26),
    L_rotulo("Refresco +20 %", 1240, 390, a="i", p=1, dt=22, tam=46, color="azul"),
    L_flecha([[300, 800], [1200, 460]], p=2, color="rojo", w=7, dur=24, punta=26),
    L_rotulo("Conjunto +17 %", 1240, 480, a="i", p=2, dt=22, tam=46, color="rojo"),
    L_texto("refresco + hamburguesa + patatas", 1240, 530, a="i", p=2, dt=26),
    L_nota("subieron la bebida más que todo lo demás", 800, 950, p=3, tam=52),
    L_archivo(1650, 930, w=360, c=0, p=1, dt=6)],
   cam=[dict(x=960, y=540, z=0.97)],
   clips=[TARJETA], fuente="Coca-Cola FoodService, vía QSR Web, 28-06-2009")

LZ(20, [(20, 0), (20, "Comprado solo"), (20, "Pero dentro del menú")], [
    L_titulo("Y vieron *algo más*", 960, 140, tam=76, marca=0, dtMarca=14),
    vaso(500, 330, 220, 320, p=1),
    L_rotulo("Comprado solo", 500, 740, p=1, dt=6, tam=48),
    L_nota("casi da igual lo que cueste", 500, 820, p=1, dt=14, tam=50),
    L_traza([[960, 260], [960, 900]], p=1, color="tinta", w=3, dur=14),
    L_foto("g_tique", 1420, 690, 340, p=2),
    L_rotulo("Dentro del menú", 1420, 760, p=2, dt=6, tam=48, color="rojo"),
    L_nota("ese precio sí mueve la cuenta total", 1420, 840, p=2, dt=14, tam=50)],
   fuente="Coca-Cola FoodService, vía QSR Web, 28-06-2009")

LZ((20, "Un directivo de Coca-Cola"), [(20, "Un directivo de Coca-Cola"), (20, "expansión de margen"), (20, "o quizá"), (21, 0), (21, "Lo dijo el que")], [
    L_pildora("Un directivo de Coca-Cola", 860, 170, color="tinta", tam=42),
    L_titulo("«*Expansión de margen*»", 860, 340, p=1, tam=80, marca=1, dtMarca=10),
    L_titulo("«o quizá *precios oportunistas*»", 860, 480, p=2, tam=80, marca=2, dtMarca=14),
    L_texto("no lo dijo un crítico", 200, 720, a="i", p=3),
    L_rotulo("Lo dijo el que vende el jarabe", 200, 810, a="i", p=4, tam=56, color="rojo"),
    L_archivo(1650, 650, w=400, c=0, dt=10)],
   clips=[CONSEJO], fuente="Coca-Cola FoodService, vía QSR Web, 28-06-2009")

abre(22, [(22, 0), (22, "Junio de dos")], TARJETA, rotulo="Estados Unidos · junio de 2024", sub="una cadena juega con el menú")

LZ((22, "Mac Dónalds prepara"), [(22, "Mac Dónalds prepara"), (22, "para recuperar"), (22, "Búrguer King corre"), (22, "al mismo precio"),
                                 (22, "antes que su rival")], [
    L_cifra("≈ 4,60 €", 960, 170, tam=100, color="rojo", fija=True),
    L_texto("un menú cerrado", 960, 250, dt=8),
    L_rotulo("McDonald's · lo prepara", 300, 380, a="i", tam=44),
    L_flecha([[300, 440], [1100, 440]], dt=8, color="tinta", w=8, dur=26),
    L_texto("para recuperar a los clientes con menos dinero", 300, 495, a="i", p=1),
    L_rotulo("Burger King · se adelanta", 300, 590, a="i", p=2, tam=44, color="rojo"),
    L_flecha([[300, 650], [1450, 650]], p=2, dt=6, color="rojo", w=8, dur=22),
    L_pildora("Al mismo precio", 1300, 760, p=3, color="azul", tam=42),
    L_nota("antes que su rival", 1650, 560, p=4, tam=52),
    L_foto("g_clientes", 480, 1010, 400, p=1, dt=8)],
   fuente="Bloomberg, 23-05-2024 · CBS")

LZ(23, [(23, 0), (23, "Pero según la firma"), (23, "alrededor de un veinticinco"), (23, "En Búrguer King, solo")], [
    L_titulo("Parece *una victoria*", 960, 140, tam=76, marca=0, dtMarca=14),
    L_texto("según M Science, recogido por una revista del sector", 960, 230, p=1),
    L_texto("clientes que pidieron el menú barato", 500, 350, a="i", p=2),
    L_texto("McDonald's", 460, 440, a="d", p=2), L_barra(500, 440, 1000, p=2, dt=4, color="tinta", h=80),
    L_rotulo("≈ 25 %", 1520, 440, a="i", p=2, dt=24, tam=52),
    L_texto("Burger King", 460, 600, a="d", p=3), L_barra(500, 600, 400, p=3, dt=4, color="rojo", h=80),
    L_rotulo("≈ 10 %", 920, 600, a="i", p=3, dt=20, tam=52, color="rojo"),
    L_foto("g_movil", 1600, 1010, 270, p=1, dt=6)],
   fuente="M Science, vía Restaurant Business")

LZ(24, [(24, 0), (24, "En Mac Dónalds, los pedidos"), (24, "la gente añadía"), (24, "En Búrguer King eran"), (24, "El menú barato se comía")], [
    L_rotulo("El pedido medio con el menú barato", 960, 140, tam=50),
    L_rotulo("McDonald's", 520, 230, p=1, tam=44),
    tique_largo(370, 280, 300, 560, p=1),
    L_rotulo("+12 %", 520, 760, p=1, dt=18, tam=64, color="azul"),
    L_nota("la gente añadía cosas", 520, 930, p=2, tam=50),
    L_rotulo("Burger King", 1020, 230, p=3, tam=44, color="rojo"),
    tique_largo(870, 280, 300, 460, p=3, lineas=6),
    L_rotulo("−8 %", 1020, 660, p=3, dt=18, tam=64, color="rojo"),
    L_nota("se comía las compras normales", 1560, 860, p=4, tam=50),
    L_archivo(1560, 520, w=440, c=0, p=1, dt=10)],
   clips=[TARJETA], fuente="M Science, vía Restaurant Business")

LZ(25, [(25, 0), (25, "abaratas la bebida"), (25, "Y la bebida era")], [
    L_archivo(440, 500, w=520, c=0),
    vaso(1060, 280, 340, 500, coste=0.13, pc=0, dtc=10, pm=0, dtm=14),
    L_flecha([[1330, 300], [1330, 640]], p=1, color="rojo", w=8, dur=14),
    L_texto("menú más barato", 1400, 400, a="i", p=1, dt=6), L_texto("bebida más barata", 1400, 450, a="i", p=1, dt=12),
    L_titulo("Y ahí estaba *el margen*", 960, 920, p=2, tam=76, marca=2, dtMarca=12)],
   clips=[CENTIMOS])

LZ(26, [(26, 0), (26, "Según esos mismos"), (26, "el veintiocho"), (26, "y el trece")], [
    L_titulo("Para ser justos, *no todo salió mal*", 960, 140, tam=72, marca=0, dtMarca=24),
    L_texto("quienes pidieron el menú barato de Burger King · M Science", 960, 240, p=1),
    L_cifra("28 %", 560, 440, p=2, tam=170, color="azul"), L_texto("no había ido en tres meses", 560, 560, p=2, dt=10),
    L_cifra("13 %", 1360, 440, p=3, tam=170, color="azul"), L_texto("era cliente nuevo", 1360, 560, p=3, dt=10),
    L_foto("g_clientes", 960, 1010, 460, p=1, dt=6)],
   fuente="M Science, vía Restaurant Business")

LZ((26, "Y otra firma"), [(26, "Y otra firma"), (26, "pasaron de caer"), (26, "a moverse entre")], [
    L_rotulo("Visitas a Burger King en EE. UU.", 900, 150, tam=50),
    L_texto("según otra firma de datos", 900, 215, dt=8),
    L_traza([[300, 560], [1500, 560]], color="tinta", w=3, dur=16), L_texto("0 %", 270, 560, a="d", dt=8),
    L_punto(400, 780, p=1, color="rojo"), L_rotulo("Enero: −5,5 %", 400, 850, p=1, dt=4, tam=44, color="rojo"),
    L_traza([[1000, 380], [1000, 880]], p=1, dt=10, color="tinta", w=2, dur=12),
    L_texto("lanza el menú barato", 1000, 350, p=1, dt=14),
    L_mancha(rect(1150, 480, 1450, 560), p=2, color="ama"),
    L_flecha([[400, 780], [1290, 525]], p=2, dt=4, color="azul", w=6, dur=20),
    L_rotulo("entre 0 y +2 %", 1300, 440, p=2, dt=16, tam=44, color="azul"),
    L_archivo(1660, 800, w=380, c=0, p=1, dt=6)],
   clips=[COMEN], fuente="Placer.ai")

# =============================================================== PARTE 4 · ESPAÑA
capitulo(27, 4, "*España*", "Madrid, 1975: el primer Burger King de Europa · el Whopper es de 1957", PAN)

LZ(28, [(28, 0), (28, "Los opera directamente"), (28, "que también lleva")], [
    L_texto("en España, la mayoría de los restaurantes…", 960, 150),
    L_rotulo("No son de pequeños franquiciados", 960, 230, dt=6, tam=48),
    L_traza([[440, 234], [1480, 226]], dt=20, color="rojo", w=7, dur=10),
    L_pildora("Restaurant Brands Europe", 960, 400, p=1, color="azul", tam=50),
    L_texto("los opera directamente", 960, 470, p=1, dt=10),
    L_traza([[960, 500], [960, 560]], p=2, color="tinta", w=4, dur=6),
    L_traza([[480, 620], [480, 560], [1440, 560], [1440, 620]], p=2, dt=4, color="tinta", w=4, dur=14),
    L_rotulo("Burger King", 480, 670, p=2, dt=8, tam=50, color="rojo"),
    L_rotulo("Popeyes", 960, 670, p=2, dt=12, tam=50),
    L_rotulo("Tim Hortons", 1440, 670, p=2, dt=16, tam=50),
    L_traza([[960, 560], [960, 620]], p=2, dt=8, color="tinta", w=4, dur=6),
    L_foto("g_fachada", 480, 1000, 380, p=1, dt=6)],
   fuente="Alimarket · Merca2, 02-12-2024")

MX = 2000
PILAS, MADRID = geo(-6.30, 37.30, X0=MX), geo(-3.70, 40.42, X0=MX)
LZ(29, [(29, 0), (29, "un dieciséis"), (29, "Contando los franquiciados"), (29, "Ese año llegó")], [
    L_rotulo("Restaurant Brands Europe · 2025", 200, 170, a="i", tam=48),
    L_texto("ventas de sus restaurantes propios", 200, 290, a="i", dt=6),
    L_barra(200, 360, 850, dt=8, color="rojo", h=80), L_rotulo("1.541 M€", 1080, 360, a="i", dt=26, tam=52, color="rojo"),
    L_pildora("+16 %", 1460, 360, p=1, color="azul", tam=40),
    L_texto("contando los franquiciados", 200, 490, a="i", p=2),
    L_barra(200, 560, 1100, p=2, dt=4, color="tinta", h=80), L_rotulo("> 2.000 M€", 1330, 560, a="i", p=2, dt=22, tam=52),
    L_archivo(640, 840, w=500, c=0, dt=10, sale=3),
    L_mapa_espana(X0=MX),
    L_punto(*MADRID, p=3, color="tinta"), L_rotulo("Madrid · 1975", MADRID[0] + 30, MADRID[1] - 50, a="i", p=3, dt=6, tam=40),
    L_punto(*PILAS, p=3, dt=30), L_rotulo("Pilas (Sevilla)", PILAS[0] + 30, PILAS[1] - 40, a="i", p=3, dt=36, tam=44, color="rojo"),
    L_pildora("Burger King n.º 1.000 en España", PILAS[0] + 420, PILAS[1] + 60, p=3, dt=44, color="rojo", tam=38),
    L_foto("g_fachada", MX + 1550, 1100, 300, p=3, dt=10)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=3, x=MX + 780, y=600, z=0.95, dur=36)],
   clips=[COCINA2], fuente="Alimarket, 08-07-2026 · L'Express Franchise")

LZ(30, [(30, 0), (30, "Treinta y nueve"), (30, "Haz la cuenta"), (30, "Es una cuenta nuestra"), (30, "Y un año antes"), (30, "perdió dos coma")], [
    L_titulo("¿Y cuánto *ganó*?", 960, 140, tam=76, marca=0, dtMarca=14),
    L_texto("ventas 2025", 200, 300, a="i", dt=6),
    L_barra(200, 360, 1300, dt=8, color="tinta", h=80), L_rotulo("1.541 M€", 1530, 360, a="i", dt=26, tam=50),
    L_texto("beneficio", 200, 460, a="i", p=1),
    L_barra(200, 520, 33, p=1, dt=4, color="rojo", h=80), L_rotulo("39,4 M€", 260, 520, a="i", p=1, dt=10, tam=50, color="rojo"),
    L_rotulo("≈ 2,5 céntimos de cada euro", 860, 680, p=2, tam=56, color="rojo"),
    L_texto("cuenta nuestra, con sus cifras", 860, 745, p=3),
    L_texto("2024", 200, 880, a="i", p=4), L_rotulo("> 1.330 M€ de ventas", 320, 880, a="i", p=4, dt=6, tam=44),
    L_pildora("perdió 2,4 M€", 1160, 880, p=5, color="rojo", tam=42),
    L_archivo(1700, 780, w=360, c=0, p=2, dt=6)],
   clips=[CENTIMOS], fuente="Alimarket, 08-07-2026 · Europa Press · cuenta nuestra")

LZ(31, [(31, 0), (31, "Cada bandeja"), (31, "Pero después"), (31, "los sueldos"), (31, "los alquileres"), (31, "la publicidad"), (31, "Y a la marca")], [
    comanda(220, 90, [("La carne", "−", 2, 0, "rojo"), ("Sueldos · unos 40.000 empleados", "−", 3, 0, "rojo"), ("Alquileres", "−", 4, 0, "rojo"),
                      ("Publicidad", "−", 5, 0, "rojo"), ("La marca", "−", 6, 0, "rojo")], w=820, fh=92, titulo="Lo que entra en caja", tamV=60),
    L_nota("cada bandeja deja un buen margen… pero", 630, 820, p=1, tam=44),
    L_archivo(1480, 400, w=560, c=0, dt=10),
    L_foto("g_fachada", 1480, 940, 420, p=4, dt=6)],
   clips=[COCINA2], fuente="Alimarket, 08-07-2026 · cuenta nuestra")

# =============================================================== PARTE 5 · LA MARCA
capitulo(32, 5, "La marca *cobra siempre*", "Una multinacional canadiense con varias cadenas", CONTRATO)

LZ((32, "En dos mil veinticuatro"), [(32, "En dos mil veinticuatro"), (32, "vendieron en el mundo")], [
    L_foto("g_globo", 520, 980, 380),
    L_texto("la dueña de la marca · 2024", 1250, 300),
    L_cifra("≈ 41.100 M€", 1250, 450, p=1, tam=140, color="azul"),
    L_texto("ventas de los restaurantes de todas sus marcas", 1250, 570, p=1, dt=10)],
   fuente="RBI, resultados de 2024")

LZ(33, [(33, 0), (33, "Con un porcentaje"), (33, "Según un informe"), (33, "unos cuarenta y seis"), (33, "un cuatro coma cinco"), (33, "y otro cuatro")], [
    L_titulo("¿Cómo cobra? *Un porcentaje de cada venta*", 960, 150, tam=70, marca=1, dtMarca=6),
    L_texto("contrato tipo en EE. UU. · informe oficial de 2010", 960, 260, p=2),
    L_tabla(300, 330, 3, 1, 440, 250, p=2, dt=6, color="tinta", w=3),
    L_texto("entrada", 520, 390, p=3), L_cifra("≈ 46.000 €", 520, 500, p=3, dt=4, tam=72, color="azul", fija=True),
    L_texto("por usar la marca", 960, 390, p=4), L_cifra("4,5 %", 960, 500, p=4, dt=4, tam=90, color="rojo", fija=True),
    L_texto("publicidad", 1400, 390, p=5), L_cifra("4 %", 1400, 500, p=5, dt=4, tam=90, color="rojo", fija=True),
    L_archivo(960, 830, w=460, c=0, p=2, dt=10)],
   clips=[APRETON], fuente="Burger King Holdings, informe 10-K de 2010 (SEC) · cifras pasadas a euros")

LZ(34, [(34, 0), (34, "abrir un Búrguer"), (34, "Con un cinco"), (34, "y entre un cuatro"), (34, "Es decir"), (34, "se va antes")], [
    L_rotulo("En España", 960, 130, tam=56),
    L_pildora("Según portales de franquicias · no es un dato oficial", 960, 205, color="tinta", tam=36),
    L_texto("abrir un Burger King cuesta", 560, 310, p=1),
    L_cifra("540.000 – 1.300.000 €", 560, 400, p=1, dt=6, tam=64, color="azul", fija=True),
    L_archivo(1450, 380, w=480, c=0, p=1, dt=6),
    L_texto("de cada 100 € que cobra el local", 200, 590, a="i", p=2),
    L_barra(200, 650, 1400, p=2, dt=4, color="tinta", h=70),
    L_barra(200, 760, 70, p=2, dt=14, color="rojo", h=56), L_texto("5 % · la marca", 300, 760, a="i", p=2, dt=20),
    L_barra(200, 840, 63, p=3, color="ama", h=56), L_texto("4–5 % · publicidad", 300, 840, a="i", p=3, dt=6),
    L_rotulo("≈ 10 %", 200, 950, a="i", p=4, tam=60, color="rojo"),
    L_texto("se va antes de pagar la carne o un solo sueldo", 440, 950, a="i", p=5)],
   clips=[LLAVES], fuente="L'Express Franchise · asest.es · cuenta nuestra")

LZ(35, [(35, 0), (35, "la marca cobra"), (35, "Si vende hamburguesas"), (35, "también")], [
    vaso(420, 200, 150, 220),
    L_texto("si vende mucha bebida", 420, 470, dt=8),
    L_flecha([[620, 320], [1000, 320]], p=1, color="tinta", w=6),
    L_rotulo("La marca cobra su %", 1350, 320, p=1, dt=8, tam=52, color="rojo"),
    L_archivo(420, 720, w=380, c=0, p=2),
    L_texto("si vende hamburguesas con poco margen", 420, 880, p=2, dt=8),
    L_flecha([[680, 720], [1000, 720]], p=2, dt=40, color="tinta", w=6),
    L_rotulo("También", 1350, 720, p=2, dt=48, tam=52, color="rojo")],
   clips=[PARRILLA], fuente="portales de franquicias")

CX, CY, CR = 1350, 540, 290
A64 = math.pi / 2 - 2 * math.pi * 0.64
LZ(36, [(36, 0), (36, "En dos mil veinticuatro"), (36, "unos nueve mil"), (36, "frente a unos cinco"), (36, "El alquiler fue")], [
    L_rotulo("Y McDonald's va más lejos", 960, 120, tam=50),
    L_texto("lo que cobró a sus franquiciados · 2024", 500, 230, p=1),
    L_rotulo("Alquileres", 500, 340, p=2, tam=50, color="rojo"), L_cifra("≈ 9.260 M€", 500, 430, p=2, dt=6, tam=80, color="rojo", fija=True),
    L_rotulo("Por usar la marca", 500, 560, p=3, tam=50, color="azul"), L_cifra("≈ 5.180 M€", 500, 650, p=3, dt=6, tam=80, color="azul", fija=True),
    L_mancha([[CX, CY]] + circ(CX, CY, CR, 40, math.pi / 2, A64), p=2, dt=10, color="rojo"),
    L_mancha([[CX, CY]] + circ(CX, CY, CR, 24, A64, -1.5 * math.pi), p=3, dt=10, color="azul"),
    L_circulo(CX, CY, CR, CR, p=2, dt=10, color="tinta", w=4, dur=20),
    L_rotulo("64 %", CX + 120, CY + 70, p=4, tam=90, color="blanco"),
    L_texto("alquiler", CX + 120, CY + 140, p=4, dt=6, color="blanco"),
    L_archivo(500, 880, w=420, c=0, p=1, dt=8)],
   clips=[ALQUILER], fuente="McDonald's, informe 10-K de 2024 (SEC) · cifras pasadas a euros")

LZ((36, "Como dice la película"), [(36, "Como dice la película"), (36, "no estás en el negocio"), (36, "Es una frase de cine"), (36, "Pero los números")], [
    L_pildora("Película «El fundador» (2016)", 960, 170, color="tinta", tam=42),
    L_titulo("«No estás en el negocio de las hamburguesas, sino *en el inmobiliario*»", 960, 360, p=1, tam=68, ancho=1500, marca=1, dtMarca=40),
    L_pildora("Frase de cine · no es una cita real", 960, 560, p=2, color="rojo", tam=42),
    L_nota("pero los números se le parecen: 64 % alquiler", 960, 670, p=3, tam=52),
    L_archivo(960, 880, w=480, c=0, p=3, dt=6)],
   clips=[CIUDAD], fuente="Wikipedia (Harry J. Sonneborn) · McDonald's, 10-K 2024")

LZ(37, [(37, 0), (37, "Según la prensa"), (37, "compró la mayoría"), (37, "por unos mil"), (37, "Cobró ciento"), (37, "de un dividendo"), (37, "que se pagó")], [
    L_titulo("¿Quién ha ganado *más*?", 960, 130, tam=76, marca=0, dtMarca=14),
    L_cifra("2021", 420, 300, p=1, tam=90, color="tinta", fija=True),
    L_rotulo("Cinven compra la mayoría", 420, 400, p=2, tam=42),
    L_cifra("≈ 1.000 M€", 420, 500, p=3, tam=90, color="azul", fija=True),
    L_texto("según la prensa económica", 420, 580, p=1, dt=10),
    L_cifra("140 M€", 1300, 300, p=4, tam=110, color="azul", fija=True),
    L_texto("para Cinven", 1300, 380, p=4, dt=8),
    L_texto("de un dividendo de 200 M€", 1300, 440, p=5),
    L_barra(900, 520, 800, p=5, dt=4, color="gris", h=80),
    L_barra(900, 520, 560, p=5, dt=10, color="rojo", h=80),
    L_pildora("Pagado con deuda", 1300, 640, p=5, dt=16, color="rojo", tam=44),
    L_archivo(1300, 870, w=440, c=0, p=4, dt=6)],
   clips=[BILLETES2], fuente="Cinco Días vía L'Express Franchise, 06-11-2026")

LZ((37, "Y en noviembre"), [(37, "Y en noviembre"), (37, "venderla entera"), (37, "a un grupo de inversores"), (37, "Gregorio"), (37, "La operación")], [
    L_rotulo("Noviembre de 2026", 1200, 150, tam=56),
    L_texto("el consejo aprueba vender la empresa entera", 1200, 215, dt=8),
    L_foto("g_escritura", 440, 400, 480, dt=6),
    L_cifra("2.330 M€", 1200, 400, p=1, tam=140, color="rojo"),
    L_texto("a un grupo de inversores liderado por su presidente", 1100, 520, p=2),
    L_rotulo("Gregorio Jiménez", 1100, 580, p=3, tam=46),
    L_traza([[300, 720], [1650, 720]], p=1, dt=10, color="tinta", w=4, dur=20),
    L_punto(300, 720, p=1, dt=12), L_rotulo("2021", 300, 780, p=1, dt=14, tam=40), L_texto("≈ 1.000 M€ · la mayoría", 300, 830, p=1, dt=16),
    L_punto(1100, 720, p=1, dt=20), L_rotulo("2026", 1100, 780, p=1, dt=22, tam=40), L_texto("2.330 M€ · entera", 1100, 830, p=1, dt=24),
    L_punto(1650, 720, p=4), L_rotulo("2027", 1650, 780, p=4, dt=4, tam=40), L_texto("cierre previsto", 1650, 830, p=4, dt=8)],
   fuente="Cinco Días vía L'Express Franchise, 06-11-2026")

# =============================================================== CIERRE
LZ(38, [(38, 0), (39, 0), (39, "Porque con las patatas"), (39, "Y porque la hamburguesa"), (39, "el ingrediente más caro"), (39, "Búrguer King no publica"),
        (39, "pero los números")], [
    L_titulo("¿Por qué gana más *con la bebida*?", 960, 130, tam=72, marca=0, dtMarca=16),
    vaso(400, 280, 220, 300, p=1, coste=0.13, pc=1, dtc=8, pm=1, dtm=12),
    L_rotulo("El refresco", 400, 660, p=1, dt=6, tam=44),
    L_texto("cuesta céntimos, se cobra en euros", 400, 720, p=1, dt=12),
    L_archivo(960, 430, w=440, c=0, p=2),
    L_rotulo("Las patatas", 960, 660, p=2, dt=6, tam=44),
    L_texto("algo parecido", 960, 720, p=2, dt=12),
    L_archivo(1520, 430, w=440, c=1, p=3),
    L_rotulo("La hamburguesa", 1520, 660, p=3, dt=6, tam=44),
    L_texto("carga con la carne", 1520, 720, p=4),
    L_pildora("Burger King no publica esas cifras", 960, 850, p=5, color="tinta", tam=42),
    L_nota("pero los números del sector apuntan en la misma dirección", 960, 960, p=6, tam=48)],
   clips=[PATATAS, (PARRILLA, 3)], fuente="números del sector · Tim Harms · guías del sector")

LZ(40, [(40, 0), (40, "El menú es la red"), (40, "Y la bebida paga"), (41, 0), (41, "el que más gana")], [
    L_rotulo("La hamburguesa es el anzuelo", 860, 230, tam=60),
    L_rotulo("El menú es la red", 860, 350, p=1, tam=60),
    L_rotulo("Y la bebida paga", 860, 490, p=2, tam=84, color="rojo"),
    L_titulo("Y el que más gana *es el que no fríe nada*", 860, 760, p=3, tam=68, ancho=1300, marca=4, dtMarca=10),
    L_foto("g_tienda", 1720, 1000, 300, p=3, dt=10)])

LZ(42, [(42, 0), (42, "mira el vaso"), (42, "Es lo que menos"), (42, "Y lo que más")], [
    L_texto("la próxima vez que te pregunten si lo quieres en menú…", 960, 120),
    L_archivo(330, 560, w=420, c=0, dt=8),
    vaso(880, 280, 380, 560, p=1, coste=0.13, pc=2, pm=3),
    L_titulo("Lo que *menos cuesta*", 1150, 780, a="i", p=2, dt=6, tam=64, marca=2, dtMarca=14),
    L_titulo("Y lo que *más deja*", 1150, 420, a="i", p=3, dt=6, tam=72, marca=3, dtMarca=12)],
   clips=[COMEN])

if __name__ == "__main__":
    G.escribe("BURGER_MENU")
