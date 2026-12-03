"""IKEA · «Por qué IKEA te hace montar los muebles (y aun así puede salirte más caro)» — edición «lienzo» (Vox × Johnny Harris).

Papel claro con textura y una cámara que viaja por un lienzo grande (remotion/src/vox/video/lienzo.tsx). Recursos propios
de este vídeo: pasos numerados de manual de montaje (número en un círculo a mano), la mesa LÖVET dibujada a trazo que
se desmonta, la estantería que es «sobre todo hueco», la cadena fábrica → camión → tienda → tú, el plano de planta de
una tienda con el camino de flechas (vuelve tres veces), el organigrama Inter Ikea / 12 franquiciados / fundación y
un tique que se va alargando en la parte de «la cuenta de verdad».
La versión anterior («libre», rechazada) está en vox/flujo/viejos/ikea_libre.py.

    python ikea.py      -> vox/ikea.spec.json
"""
import math
from planos import *

MARCA = {"nombre": "IKEA", "color": "#0058A3", "claro": "#FFF8D6", "oscuro": "#002B52", "acento": "#FFDA1A"}
G = Guion("ikea", MARCA, medios=["parallax2/proyecto/stock_mercadona", "parallax2/proyecto/stock_farmacia", "parallax2/proyecto/stock_aeropuerto",
                                 "parallax2/proyecto/stock_hotel", "parallax2/proyecto/stock_estanco", "parallax2/proyecto/stock_bar",
                                 "parallax2/proyecto/stock_burger", "parallax2/proyecto/stock_loteria"],
          estilo=dict(nombre="vox_jh_ikea", cortes=["corte"], grano=0.06, vineta=0.2))
G.relevo = False
G.paleta = dict(papel="#E4E6E8", rojo="#C8452F", azul="#1F4E8C", ama="#F7D117", tinta="#1B1B1B", cond="M Archivo")
P = por_parrafos(G, "IKEA")
LZ = G.lienzo

# metraje (nombre completo: un solo fichero por alias)
CAJAS_CASA = "stock_inventory_counting_boxes_19"
SALON = "interior_renovation_work_room_42"
CARTON = "packaging_conveyor_rollers_cardboard_113"
DISENO = "hands_drawing_paper_desk_d5"
IMPRENTA = "paper_roll_printing_press_d34"
ARCHIVO = "folder_archive_documents_shelves_51"
NAVE_CAJAS = "cardboard_boxes_stacked_48"
CAMIONES = "trucks_highway_47"
PUENTE = "truck_highway_bridge_delivery_119"
DESCARGA = "delivery_van_unloading_boxes_street_21"
FURGON = "delivery_truck_unloading_boxes_32"
NOTAS = "hands_table_notes_topdown_84"
LIBRETA = "hand_writing_notebook_pen_t3_41"
RODILLOS = "machine_rollers_boxes_factory_40"
MESA_REU = "people_discussing_plans_table_office_205"
CARROS = "shopping_carts_supermarket_floor_shoppers_85"
CENTRO = "shopping_mall_interior_people_65"
BOLSAS = "people_walking_shopping_bags_d20"
DORMITORIO = "hotel_room_bed_window_daylight_16"
COMEDOR = "shopping_mall_food_court_8"
COMEN = "family_eating_restaurant_34"
RESTAURANTE = "empty_restaurant_interior_40"
CONSEJO = "executives_meeting_boardroom_table_150"
BILLETES = "euro_50_banknotes_fan_348"
FIRMA = "hands_signing_documents_pen_80"
CALCU = "hands_using_calculator_invoices_144"
CUENTAS = "hands_laptop_papers_calculator_charts_144"
MOVIL = "online_shopping_phone_hands_parcel_62"
TECLADO = "hands_typing_keyboard_white_107"
MONEDA = "euro_coin_spinning_white_140"
ALMACEN = "warehouse_racks_aisle_logistics_117"


def abre(de, pasos, clip, rotulo=None, sub=None, extra=(), fuente=None, clips=()):
    """Metraje a sangre sin oscurecer + rótulo de lugar/idea abajo a la izquierda (Johnny Harris)."""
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


def paso_n(n, x, y, p=0, dt=0, color="azul", tam=110):
    """Paso numerado de un manual de montaje: número grande con un círculo a mano alrededor."""
    return [L_rotulo(str(n), x, y, p=p, dt=dt, tam=tam, color=color),
            L_circulo(x, y + 2, tam * 0.62, tam * 0.62, p=p, dt=dt + 6, color="tinta", w=4, dur=14)]


def manual(n, titulo, p=0, dt=0):
    """Cabecera de cada prueba / de cada coste: número de paso + título a la izquierda."""
    return paso_n(n, 200, 190, p=p, dt=dt) + [L_titulo(titulo, 310, 190, a="i", tam=76, p=p, dt=dt + 6)]


def hoja(cx, cy, a=250, b=62, p=0, dt=0, color="tinta", w=5, dur=26):
    """Tablero en forma de hoja (la mesa LÖVET) visto un poco desde arriba."""
    pts = []
    for j in range(0, 41):
        t = j / 40 * 2 * math.pi
        s = math.sin(t)
        pts.append([round(cx + a * math.cos(t)), round(cy + b * s * (0.75 + 0.25 * math.cos(t)))])
    return L_traza(pts, p=p, dt=dt, color=color, w=w, dur=dur)


def tornillo(x, y, p=0, dt=0, color="tinta"):
    rosca = [[x + (10 if j % 2 else -10), y + 12 + 12 * j] for j in range(8)]
    return [L_traza([[x - 22, y], [x + 22, y]], p=p, dt=dt, w=8, color=color, dur=6),
            L_traza([[x, y]] + rosca, p=p, dt=dt + 4, w=4, color=color, dur=12)]


def estanteria(x, y, w=360, h=560, p=0, dt=0, baldas=3, color="tinta"):
    """Estantería a trazo: marco + baldas. (x, y) = esquina superior izquierda."""
    it = [L_traza([[x, y], [x + w, y], [x + w, y + h], [x, y + h], [x, y]], p=p, dt=dt, w=6, color=color, dur=22)]
    for j in range(1, baldas + 1):
        yy = y + h * j / (baldas + 1)
        it.append(L_traza([[x, yy], [x + w, yy]], p=p, dt=dt + 10 + 3 * j, w=5, color=color, dur=10))
    return it


def cuenta(x, y, filas, w=760, fh=96, titulo="La cuenta", total=None, p=0, dt=0, tamV=52, tamT=60):
    """Tique de caja que se alarga: filas = [(concepto, importe, paso, dt, color)]; total = (texto, importe, paso, dt)."""
    n = len(filas)
    alto = 130 + n * fh + (150 if total else 30)
    dientes = [[x + w - k * w / 16, y + alto + (14 if k % 2 else 0)] for k in range(17)]
    it = [L_mancha([[x, y], [x + w, y], [x + w, y + alto]] + dientes[1:] + [[x, y + alto]], p=p, dt=dt, color="#FBFBF8"),
          L_rotulo(titulo, x + w / 2, y + 62, p=p, dt=dt + 4, tam=46, color="tinta"),
          L_traza([[x + 30, y + 112], [x + w - 30, y + 112]], p=p, dt=dt + 8, w=2, color="tinta", dur=12)]
    for j, f in enumerate(filas):
        lab, val, pp, dd, col = (list(f) + [0, 0, "tinta"])[:5]
        yy = y + 112 + fh * j + fh / 2
        it += [L_texto(lab, x + 36, yy, a="i", tam=28, p=pp, dt=dd, color="tinta"),
               L_rotulo(val, x + w - 36, yy, a="d", tam=tamV, p=pp, dt=dd + 4, color=col),
               L_traza([[x + 30, yy + fh / 2], [x + w - 30, yy + fh / 2]], p=pp, dt=dd + 6, w=2, color="#B9BCC0", dur=10)]
    if total:
        lab, val, pp, dd = total
        yy = y + 112 + fh * n + 70
        it += [L_traza([[x + 30, yy - 50], [x + w - 30, yy - 50]], p=pp, dt=dd, w=5, color="tinta", dur=10),
               L_texto(lab, x + 36, yy, a="i", tam=30, p=pp, dt=dd + 4, color="tinta"),
               L_rotulo(val, x + w - 36, yy, a="d", tam=tamT, p=pp, dt=dd + 8, color="rojo")]
    return it


# ---- plano de planta de una tienda grande (vuelve en tres planos): paredes, zonas y el camino de flechas
MUROS = [[[200, 380], [200, 200], [2900, 200], [2900, 1500], [2820, 1500]], [[2530, 1500], [200, 1500], [200, 520]],
         [[200, 700], [2500, 700]], [[600, 1100], [2900, 1100]], [[1100, 200], [1100, 560]], [[2000, 200], [2000, 560]]]
ZONAS = [("Salones", 650, 270), ("Cocinas", 1550, 270), ("Dormitorios", 2450, 270), ("Restaurante", 2250, 1010),
         ("Almacén", 1450, 1440), ("Cajas", 2675, 1590)]
CAMINO = [[[40, 450], [420, 450], [560, 620], [800, 360], [980, 600], [1100, 640]],
          [[1100, 640], [1300, 380], [1550, 600], [1800, 380], [2000, 640]],
          [[2000, 640], [2250, 380], [2500, 600], [2700, 400], [2700, 880]],
          [[2700, 880], [2300, 900], [1500, 820], [900, 960], [400, 900], [400, 1270]],
          [[400, 1270], [1000, 1290], [1600, 1360], [2200, 1280], [2675, 1330], [2675, 1560]]]


def planta(pasos_camino, pasos_zona, dt=0, op=1.0):
    """pasos_camino[k] / pasos_zona[k] = (paso, dt) en que entra el tramo k del camino / el rótulo de la zona k."""
    it = [L_mancha([[200, 200], [2900, 200], [2900, 1500], [200, 1500]], dt=dt, color="#CDD3DA")]
    it += [L_traza(m, dt=dt + 2 * j, w=7, color="tinta", dur=20) for j, m in enumerate(MUROS)]
    for (t, x, y), (pp, dd) in zip(ZONAS, pasos_zona):
        it.append(L_rotulo(t, x, y, p=pp, dt=dd, tam=58, color="azul"))
    for tramo, (pp, dd) in zip(CAMINO, pasos_camino):
        it.append(L_flecha(tramo, p=pp, dt=dd, w=9, color="ama", dur=22, punta=34))
    return it


# ============================================================ 0-4 · el gancho
abre(0, [(0, 0), (0, "Y te lo dan"), (0, "Con una bolsita")], CAJAS_CASA, extra=[
    L_cifra("400 €", 110, 640, a="i", tam=200, color="blanco", fijo=True, sombra=True, dt=6),
    L_texto("Un armario", 124, 760, a="i", color="blanco", fijo=True, sombra=True, dt=14),
    L_pildora("En cajas · sin montar", 124, 870, a="i", p=1, color="ama", tinta="tinta", tam=44, fijo=True),
    L_pildora("Instrucciones sin una sola palabra", 124, 970, a="i", p=2, color="azul", tam=44, fijo=True)])

LZ(1, [(1, 0), (1, "Te sobran"), (1, "Y cuando por fin")], [
    L_archivo(620, 420, w=900, c=0),
    L_texto("Domingo · el suelo del salón", 620, 720, dt=8),
    L_rotulo("2", 1420, 300, p=1, tam=170, color="rojo"),
    L_texto("tornillos que sobran", 1420, 420, p=1, dt=6),
    tornillo(1340, 520, p=1, dt=10), tornillo(1500, 520, p=1, dt=16),
    L_titulo("…y te gusta *más*", 1240, 880, p=2, tam=110, marca=2, dtMarca=30)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=1040, y=620, z=1.0, dur=30)],
   clips=[SALON])

LZ(2, [(2, 0), (2, "En un experimento"), (2, "sesenta y tres")], [
    L_titulo("No es una impresión: *está medido*", 960, 190, tam=84, marca=0, dtMarca=36),
    L_archivo(560, 600, w=780, c=0, p=1),
    L_texto("3 investigadores en Estados Unidos", 560, 880, p=1, dt=8),
    L_pildora("La montaron", 1220, 420, p=1, dt=10, color="azul", tam=40), L_pildora("Ya montada", 1670, 420, p=1, dt=16, color="tinta", tam=40),
    L_traza([[1440, 380], [1440, 470]], p=1, dt=14, w=3, color="tinta"),
    L_cifra("+63 %", 1440, 640, p=2, tam=210, color="rojo"),
    L_texto("más ofrecían quienes la montaban", 1440, 780, p=2, dt=10)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=2, x=1060, y=560, z=1.04, dur=30)],
   clips=[NOTAS], fuente="Norton, Mochon y Ariely, Journal of Consumer Psychology, 2012")

LZ(3, [(3, 0), (3, "Y encima"), (4, 0)], [
    L_titulo("Trabajas *gratis* para Ikea", 960, 300, tam=104, marca=0, dtMarca=12, sale=2),
    L_rotulo("…y encima lo valoras más", 960, 450, p=1, tam=64, color="azul", sale=2),
    L_titulo("¿Por qué la cuenta sale *más alta* de lo que pensabas?", 760, 850, p=2, tam=78, ancho=1100, marca=2, dtMarca=50),
    L_foto("g_tique", 1560, 1090, 330, p=2, dt=6)],
   cam=[dict(x=960, y=420, z=1.05), dict(p=2, x=1000, y=820, z=1.0, dur=30)])

# ============================================================ 4-9 · parte 1: la mesa que no cabia
capitulo((4, "Para entenderlo"), 1, "La mesa *que no cabía*", "Abrir la caja plana", CARTON)

abre(5, [(5, 0), (5, "un diseñador"), (5, "sesión de fotos")], DISENO, "Suecia · años cincuenta", extra=[
    L_texto("Gillis Lundgren, diseñador de la casa", 124, 994, a="i", color="blanco", fijo=True, sombra=True, p=1),
    L_pildora("Una sesión de fotos para el catálogo", 124, 790, a="i", p=2, color="ama", tinta="tinta", tam=42, fijo=True)],
    clips=[(IMPRENTA, 2)], fuente="Irish Times · Dezeen, 22-07-2013")

LZ((5, "Una mesita"), [(5, "Una mesita"), (5, "La Lóvet"), (6, 0), (6, "Así que"), (6, "Y alguien")], [
    L_texto("Mesita auxiliar · forma de hoja · tres patas", 650, 200, dt=4),
    hoja(650, 450, dt=6),
    L_traza([[470, 470], [455, 760]], dt=26, w=7, color="tinta", sale=3), L_traza([[830, 470], [845, 760]], dt=30, w=7, color="tinta", sale=3),
    L_traza([[650, 505], [650, 800]], dt=34, w=7, color="tinta", sale=3),
    L_rotulo("LÖVET", 650, 900, p=1, tam=96, color="azul"),
    L_archivo(1450, 330, w=640, c=0, p=0, dt=10),
    L_pildora("No cabía en el coche", 1450, 590, p=2, color="rojo", tam=44),
    L_traza([[1120, 800], [1560, 800]], p=3, dt=2, w=7, color="tinta", dur=10),
    L_traza([[1120, 830], [1560, 830]], p=3, dt=6, w=7, color="tinta", dur=10),
    L_traza([[1120, 860], [1560, 860]], p=3, dt=10, w=7, color="tinta", dur=10),
    hoja(1340, 760, a=230, b=30, p=3, dt=12, w=5, dur=18),
    L_texto("le quitaron las patas", 1340, 940, p=3, dt=16),
    L_traza([[1080, 700], [1600, 700], [1600, 900], [1080, 900], [1080, 700]], p=4, w=6, color="azul", dur=22),
    L_nota("¿y si la vendemos así?", 1340, 1020, p=4, dt=14, tam=62)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=3, x=1120, y=640, z=1.02, dur=30)],
   clips=[DISENO], fuente="La historia que cuenta Ikea (Irish Times · Dezeen)")

LZ(7, [(7, 0), (7, "Tan buena"), (7, "y hoy su ficha")], [
    L_archivo(560, 440, w=820, c=0),
    L_titulo("Una *buena historia*", 1400, 220, tam=80, marca=0, dtMarca=20),
    L_rotulo("2013", 1400, 410, p=1, tam=120, color="azul"),
    L_texto("Ikea reedita la mesa: LÖVBACKEN", 1400, 510, p=1, dt=8),
    L_tabla(960, 620, 1, 1, 880, 250, p=2, color="tinta", w=3, sobra=0),
    L_texto("Ficha de producto · hoy", 1400, 665, p=2, dt=6),
    L_titulo("«El primer mueble en *paquete plano*»", 1400, 770, p=2, dt=8, tam=50, marca=2, dtMarca=30)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=1060, y=560, z=1.04, dur=26)],
   clips=[MOVIL], fuente="Dezeen, 22-07-2013 · ficha de producto de Ikea")

LZ(8, [(8, 0), (8, "El propio museo")], [
    L_titulo("Pero hay *un giro*", 960, 220, tam=104, marca=0, dtMarca=14),
    L_archivo(600, 620, w=760, c=0, p=1),
    L_pildora("Museo de Ikea", 1400, 470, p=1, dt=4, color="azul", tam=44),
    L_rotulo("LÖVET", 1400, 630, p=1, dt=10, tam=120),
    L_traza([[1230, 640], [1570, 610]], p=1, dt=26, w=10, color="rojo", dur=10),
    L_texto("ni siquiera la menciona", 1400, 760, p=1, dt=30)],
   cam=[dict(x=960, y=500, z=1.04), dict(p=1, x=960, y=560, z=1.0, dur=26)],
   clips=[ARCHIVO], fuente="IKEA Museum (web)")

Y = 700
LZ((8, "Cuenta que el catálogo"), [(8, "Cuenta que el catálogo"), (8, "tres mesas"), (8, "Y que el mueble"), (8, "sillas del siglo"), (8, "en Suecia")], [
    L_traza([[3300, Y], [250, Y]], dur=60, w=4, color="tinta"),
    L_traza([[2100, Y - 22], [2100, Y + 22]], dt=4, w=4, color="tinta"), L_rotulo("1953", 2100, Y + 80, tam=72, dt=4),
    L_texto("Catálogo de Ikea", 2100, Y + 140, dt=10),
    L_archivo(2100, 330, w=600, c=0, sale=2),
    L_pildora("3 mesas para montar en casa", 2100, 580, p=1, color="azul", tam=40, sale=2),
    L_traza([[2900, Y - 22], [2900, Y + 22]], dt=8, w=4, color="gris", sale=2), L_rotulo("Años 50 · LÖVET", 2900, Y + 80, tam=52, dt=8, color="gris", sale=2),
    L_nota("la leyenda", 2900, Y - 90, dt=20, tam=56, sale=2),
    L_nota("el mueble plano ya existía", 1000, 430, p=2, dt=10, tam=58),
    L_traza([[720, Y - 22], [720, Y + 22]], p=3, w=4, color="tinta"), L_rotulo("Siglo XIX", 720, Y + 80, p=3, tam=64),
    L_texto("sillas que viajaban desmontadas", 720, Y + 140, p=3, dt=6),
    L_traza([[640, 610], [640, 470], [660, 330], [720, 300]], p=3, dt=6, w=5, color="azul", dur=16),
    L_traza([[640, 520], [810, 520], [820, 640]], p=3, dt=14, w=5, color="azul", dur=14), L_traza([[650, 520], [640, 640]], p=3, dt=18, w=5, color="azul", dur=8),
    L_traza([[1350, Y - 22], [1350, Y + 22]], p=4, w=4, color="tinta"), L_rotulo("1944", 1350, Y + 80, p=4, tam=72),
    L_texto("Suecia: muebles para montar", 1350, Y + 140, p=4, dt=6)],
   cam=[dict(x=2450, y=540, z=1.0), dict(p=2, x=1350, y=560, z=0.95, dur=36)],
   clips=[IMPRENTA], fuente="IKEA Museum (web)")

LZ(9, [(9, 0), (9, "Lo convirtió"), (9, "Y al principio"), (9, "En los años sesenta"), (9, "instrucciones que")], [
    L_titulo("Ikea no inventó el paquete plano: lo hizo *sistema*", 960, 170, tam=72, marca=1, dtMarca=10),
    L_archivo(520, 560, w=760, c=0),
    L_pildora("Y al principio no le salió gratis", 520, 870, p=2, color="rojo", tam=40),
    L_texto("Años 60 y 70 · según su propio museo", 1450, 290, p=3),
    L_tabla(1130, 350, 2, 2, 320, 270, p=3, dt=4, color="tinta", w=3, sobra=0),
    paso_n(1, 1190, 400, p=3, dt=10, tam=50), paso_n(2, 1510, 400, p=3, dt=14, tam=50),
    paso_n(3, 1190, 670, p=3, dt=18, tam=50), paso_n(4, 1510, 670, p=3, dt=22, tam=50),
    L_traza([[1220, 520], [1360, 520], [1360, 580], [1220, 580], [1220, 520]], p=3, dt=16, w=4, color="tinta", dur=12),
    L_traza([[1400, 500], [1400, 600]], p=3, dt=20, w=4, color="rojo", dur=8),
    L_nota("falta una pieza", 1290, 470, p=3, dt=26, tam=36),
    L_rotulo("?", 1610, 520, p=4, tam=120, color="rojo"), L_rotulo("?", 1290, 790, p=4, dt=6, tam=120, color="rojo"),
    L_rotulo("?", 1610, 790, p=4, dt=12, tam=120, color="rojo"),
    L_texto("instrucciones que nadie entendía", 1450, 940, p=4, dt=16)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=3, x=1000, y=560, z=1.0, dur=28)],
   clips=[NAVE_CAJAS], fuente="IKEA Museum (web)")

# ============================================================ 10-14 · parte 2: el enemigo es el aire
capitulo(10, 2, "El enemigo *es el aire*", "Por qué la caja es plana", CAMIONES)

LZ(11, [(11, 0), (11, "Diseña cada"), (11, "Hasta usa")], [
    L_recorte("Ikea no le ve sentido a *transportar aire*", 820, 380, w=1080, tam=66, marca=0, dtMarca=40, rot=-1,
              cabecera="Problemas Millonarios · Hemeroteca", fecha="Web de Ikea", fuente="Ikea, «Our packaging journey»", lineas=2, sale=2),
    L_pildora("Eficiente", 1640, 250, a="c", p=1, color="azul", tam=44, sale=2),
    L_pildora("Ajustada", 1640, 370, a="c", p=1, dt=8, color="azul", tam=44, sale=2),
    L_pildora("Plana", 1640, 490, a="c", p=1, dt=16, color="rojo", tam=44, sale=2),
    L_archivo(640, 1000, w=700, c=0, p=2),
    L_traza([[1180, 960], [1720, 960]], p=2, dt=6, w=8, color="tinta", dur=12),
    [L_traza([[1200 + 170 * j, 970], [1200 + 170 * j, 1030]], p=2, dt=12 + 3 * j, w=14, color="tinta", dur=6) for j in range(4)],
    L_traza([[1180, 1040], [1720, 1040]], p=2, dt=24, w=8, color="tinta", dur=12),
    L_pildora("Palés de papel", 1450, 860, p=2, dt=10, color="rojo", tam=44),
    L_nota("para ganar unos centímetros", 1450, 1130, p=2, dt=24, tam=50)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=1000, y=820, z=1.0, dur=30)],
   clips=[CARTON], fuente="Ikea, «Our packaging journey»")

LZ(12, [(12, 0), (12, "Según una revista"), (12, "reduce casi")], [
    estanteria(330, 220, 380, 600, dt=4),
    L_mancha([[336, 226], [704, 226], [704, 814], [336, 814]], dt=30, color="azul", op=0.16),
    L_nota("hueco", 520, 445, dt=36, tam=70),
    L_titulo("Sobre todo, *hueco*", 520, 150, tam=64, marca=0, dtMarca=40),
    L_foto("g_camion", 540, 1000, 460, p=1, dt=6),
    L_texto("Volumen que hay que transportar y almacenar", 950, 300, a="i", p=1),
    L_texto("Mesas y estanterías montadas", 950, 380, a="i", p=1, dt=4),
    L_barra(950, 440, 820, p=1, dt=6, color="tinta", h=60),
    L_texto("En paquete plano", 950, 540, a="i", p=1, dt=20),
    L_barra(950, 600, 250, p=1, dt=22, color="azul", h=60),
    L_cifra("−70 %", 1360, 790, p=2, tam=180, color="rojo"),
    L_texto("casi · según una revista del sector del mueble", 1360, 905, p=2, dt=8)],
   cam=[dict(x=900, y=520, z=1.04), dict(p=1, x=960, y=560, z=1.0, dur=26)],
   fuente="Furniture World (revista del sector)")

LZ(13, [(13, 0), (13, "lo redujo"), (13, "se ahorró"), (13, "y pudo bajar"), (13, "Es un caso")], [
    L_recorte("Ikea rediseña la caja del sofá EKTORP y la deja *en la mitad*", 900, 400, w=1120, tam=60, marca=1, dtMarca=4, rot=1,
              cabecera="Problemas Millonarios · Hemeroteca", fecha="24 jun. 2024", fuente="The Hustle, 24-06-2024", lineas=2),
    L_tabla(200, 790, 3, 1, 380, 230, p=1, dt=6, color="tinta", w=3),
    L_texto("Embalaje", 390, 830, p=1, dt=10), L_cifra("−50 %", 390, 930, p=1, dt=14, tam=100, color="azul"),
    L_texto("Camiones", 770, 830, p=2), L_cifra("−7.477", 770, 930, p=2, dt=4, tam=100, color="azul"),
    L_texto("Precio", 1150, 830, p=3), L_cifra("−14 %", 1150, 930, p=3, dt=4, tam=100, color="rojo"),
    L_archivo(1650, 900, w=460, c=0, p=2, dt=6),
    L_nota("lo cuenta la prensa, no es un dato de Ikea", 760, 1110, p=4, tam=50)],
   cam=[dict(x=960, y=470, z=1.0), dict(p=1, x=960, y=700, z=1.0, dur=28)],
   clips=[PUENTE], fuente="The Hustle, 24-06-2024")

LZ(14, [(14, 0), (14, "El que lleva"), (14, "Ese eslabón"), (14, "Y no cobras")], [
    L_traza([[200, 600], [2900, 600]], w=4, dur=50, color="tinta"),
    L_punto(300, 600, dt=4, pulso=False), L_rotulo("Fábrica", 300, 680, tam=56, dt=4),
    L_flecha([[380, 560], [880, 560]], dt=10, w=4, color="tinta"),
    L_foto("g_camion", 1050, 560, 420, dt=12), L_punto(1050, 600, dt=12, pulso=False), L_rotulo("Camión", 1050, 680, tam=56, dt=14),
    L_flecha([[1270, 560], [1560, 560]], dt=20, w=4, color="tinta"),
    L_foto("g_grande", 1750, 560, 380, dt=22), L_punto(1750, 600, dt=22, pulso=False), L_rotulo("Tienda", 1750, 680, tam=56, dt=24),
    L_flecha([[1950, 560], [2250, 560]], p=1, w=4, color="rojo"),
    L_archivo(2550, 330, w=560, c=0, p=1),
    L_punto(2550, 600, p=1, dt=6), L_rotulo("Tu casa", 2550, 680, p=1, dt=6, tam=56, color="rojo"),
    L_texto("la llevas · la subes · la montas", 2550, 740, p=1, dt=14),
    L_titulo("Ese eslabón *eres tú*", 2550, 860, p=2, tam=78, marca=2, dtMarca=14),
    L_cifra("0 €", 2550, 1010, p=3, tam=130, color="rojo", fija=True), L_texto("y no cobras", 2650, 1010, p=3, dt=6, a="i")],
   cam=[dict(x=1030, y=520, z=1.0), dict(p=1, x=2250, y=600, z=1.0, dur=34), dict(p=2, x=2400, y=680, z=1.0, dur=24)],
   clips=[DESCARGA])

# ============================================================ 15-21 · parte 3: el efecto Ikea
capitulo(15, 3, "El *efecto Ikea*", "Cuatro pruebas de laboratorio", LIBRETA)

LZ((15, "Lo firmaron"), [(15, "Lo firmaron"), (15, "Y lo llamaron")], [
    L_recorte("«El *efecto Ikea*: cuando el trabajo lleva al amor»", 820, 430, w=1120, tam=66, marca=1, dtMarca=6, rot=-1,
              cabecera="Problemas Millonarios · Hemeroteca", fecha="2012", fuente="Journal of Consumer Psychology 22(3), 2012", lineas=3),
    L_texto("Michael Norton · Daniel Mochon · Dan Ariely", 820, 800, dt=10),
    L_texto("Revista de psicología del consumo · 2012", 820, 850, dt=16),
    L_archivo(1560, 820, w=460, c=0, dt=8)],
   cam=[dict(x=960, y=540, z=1.02), dict(p=1, x=920, y=530, z=1.05, dur=40)],
   clips=[LIBRETA], fuente="Norton, Mochon y Ariely, Journal of Consumer Psychology 22(3), 2012")

LZ(16, [(16, 0), (16, "Quienes las montaban"), (16, "Quienes recibían"), (16, "Ahí está")], [
    manual(1, "Cajas de almacenaje *negras*"),
    L_archivo(520, 620, w=640, c=0, dt=8),
    L_texto("Lo que ofrecían por la caja", 1000, 380, a="i", dt=10),
    L_texto("Quienes la montaban", 1000, 460, a="i", p=1),
    L_barra(1000, 520, 600, p=1, dt=4, color="azul", valor="0,72 €", h=62),
    L_texto("Quienes la recibían hecha", 1000, 620, a="i", p=2),
    L_barra(1000, 680, 367, p=2, dt=4, color="tinta", valor="0,44 €", h=62),
    L_cifra("+63 %", 1400, 880, p=3, tam=170, color="rojo"),
    L_circulo(1400, 880, 260, 100, p=3, dt=14)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=3, x=1000, y=600, z=1.0, dur=26)],
   clips=[CAJAS_CASA], fuente="Norton, Mochon y Ariely, 2012 · cifras pasadas a euros")

GRULLA = [[380, 470], [520, 400], [660, 470], [520, 520], [380, 470]]
LZ(17, [(17, 0), (17, "Ranas y grullas"), (17, "Quienes las habían"), (17, "Casi lo mismo")], [
    manual(2, "Papiroflexia"),
    L_traza(GRULLA, p=1, w=5, color="azul", dur=18),
    L_traza([[520, 400], [470, 260], [600, 440]], p=1, dt=10, w=5, color="azul", dur=14),
    L_traza([[380, 470], [300, 350], [270, 365]], p=1, dt=16, w=5, color="azul", dur=10),
    L_traza([[660, 470], [740, 350]], p=1, dt=20, w=5, color="azul", dur=8),
    L_texto("ranas y grullas de papel", 520, 590, p=1, dt=14),
    L_archivo(520, 830, w=500, c=0, p=1, dt=6),
    L_texto("Lo que valía la figura para…", 1000, 330, a="i", p=2),
    L_texto("quien la dobló", 1000, 410, a="i", p=2, dt=4),
    L_barra(1000, 470, 620, p=2, dt=6, color="azul", valor="≈ ×5", h=62),
    L_texto("los demás", 1000, 570, a="i", p=2, dt=16),
    L_barra(1000, 630, 124, p=2, dt=18, color="tinta", h=62),
    L_texto("figura hecha por un experto", 1000, 730, a="i", p=3),
    L_barra(1000, 790, 600, p=3, dt=4, color="gris", h=62),
    L_nota("casi lo mismo", 1380, 900, p=3, dt=16, tam=60)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=2, x=1000, y=560, z=1.0, dur=24)],
   clips=[NOTAS], fuente="Norton, Mochon y Ariely, 2012 (esquema)")


def ladrillos(x, y, p=0, dt=0, sale=None, plano=False):
    """Piezas de construcción: apiladas o, si plano=True, sueltas en el suelo."""
    cols = ["azul", "rojo", "ama", "azul"]
    it = []
    for j, c in enumerate(cols):
        if plano:
            x0, y0 = x - 330 + 175 * j, y
        else:
            x0, y0 = x - 80 + (40 if j % 2 else 0), y - 80 * j
        it.append(L_mancha([[x0, y0 - 70], [x0 + 150, y0 - 70], [x0 + 150, y0], [x0, y0]], p=p, dt=dt + 5 * j, color=c, sale=sale))
    return it


LZ(18, [(18, 0), (18, "Quienes construían"), (18, "Pero si lo")], [
    manual(3, "Piezas de Lego"),
    ladrillos(500, 720, dt=8, sale=2),
    ladrillos(500, 720, p=2, dt=4, plano=True),
    L_archivo(1640, 270, w=420, c=0, dt=10),
    L_texto("Lo que ofrecían por el modelo…", 1000, 450, a="i", p=1),
    L_texto("propio", 1000, 520, a="i", p=1, dt=4),
    L_barra(1000, 580, 560, p=1, dt=6, color="azul", valor="×2", h=62),
    L_texto("del compañero", 1000, 680, a="i", p=1, dt=14),
    L_barra(1000, 740, 280, p=1, dt=16, color="tinta", h=62),
    L_pildora("Lo montan y lo desmontan: efecto cero", 1300, 900, p=2, dt=10, color="rojo", tam=40)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=2, x=960, y=580, z=1.0, dur=22)],
   clips=[MESA_REU], fuente="Norton, Mochon y Ariely, 2012")

LZ(19, [(19, 0), (19, "Si no terminabas"), (19, "Quienes la acababan"), (20, 0), (20, "Es el esfuerzo")], [
    [dict(x, sale=3) for x in manual(4, "La más *importante*")],
    L_archivo(1500, 320, w=560, c=0, dt=8, sale=3),
    L_traza([[300, 520], [620, 520], [620, 760], [300, 760], [300, 520]], p=1, w=6, color="tinta", dur=18, sale=3),
    L_traza([[300, 520], [380, 420], [700, 420], [620, 520]], p=1, dt=10, w=6, color="tinta", dur=14, sale=3),
    L_traza([[620, 760], [700, 660], [700, 560]], p=1, dt=18, w=6, color="tinta", dur=8, sale=3),
    L_nota("a medias: no hay amor", 470, 860, p=1, dt=20, tam=54, sale=3),
    L_texto("Quienes la terminaban", 960, 540, a="i", p=2),
    L_barra(960, 600, 640, p=2, dt=4, color="azul", h=62),
    L_texto("Quienes se quedaban a medias", 960, 700, a="i", p=2, dt=12),
    L_barra(960, 760, 280, p=2, dt=14, color="tinta", h=62),
    L_pildora("Más del doble", 1290, 860, p=2, dt=26, color="rojo", tam=44),
    L_titulo("El truco no es el esfuerzo. Es el esfuerzo *terminado*", 960, 1180, p=3, tam=84, ancho=1500, marca=4, dtMarca=4)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=3, x=960, y=940, z=1.0, dur=30)],
   clips=[RODILLOS], fuente="Norton, Mochon y Ariely, 2012")

LZ(21, [(21, 0), (21, "No prueban"), (21, "Pero sí explican")], [
    L_rotulo("Una advertencia", 960, 180, tam=80, color="rojo"),
    L_pildora("Experimentos de laboratorio", 200, 360, a="i", dt=8, color="azul", tam=42),
    L_pildora("Objetos baratos", 200, 480, a="i", dt=16, color="azul", tam=42),
    L_pildora("Unos céntimos en juego", 200, 600, a="i", dt=24, color="azul", tam=42),
    L_foto("g_monedas", 1750, 780, 150, dt=20),
    L_nota("no prueba que pagues más en la tienda", 1130, 430, p=1, tam=52),
    L_titulo("Pero explica por qué casi nadie termina un armario pensando que le han *tomado el pelo*", 960, 900, p=2, tam=66, ancho=1500,
             marca=2, dtMarca=60)],
   cam=[dict(x=960, y=500, z=1.02), dict(p=2, x=960, y=590, z=1.0, dur=28)],
   fuente="Norton, Mochon y Ariely, 2012")

# ============================================================ 22-28 · parte 4: el laberinto
capitulo(22, 4, "El *laberinto*", "Flechas y albóndigas", CARROS)

LZ((22, "conoces las flechas"), [(22, "conoces las flechas"), (22, "Un único camino"), (22, "por salones"), (22, "cocinas y"), (22, "dormitorios"),
                                 (22, "antes de llegar")], [
    planta(pasos_camino=[(1, 0), (3, 0), (4, 0), (5, 0), (5, 14)],
           pasos_zona=[(2, 0), (3, 0), (4, 0), (99, 0), (5, 10), (99, 0)]),
    L_pildora("Un único camino", 120, 1030, a="i", p=1, color="rojo", tam=42, fijo=True),
    L_archivo(1640, 860, w=440, c=0, p=5, dt=10, fijo=True)],
   cam=[dict(x=1450, y=850, z=0.62), dict(p=1, x=1450, y=830, z=0.64, dur=100)],
   clips=[ALMACEN])

abre(23, [(23, 0), (23, "y la describió")], CENTRO, "Londres · 2011", "Alan Penn, profesor de arquitectura, estudia una tienda de Ikea", extra=[
    L_titulo("«Un laberinto *deliberado*»", 116, 760, a="i", p=1, tam=96, color="blanco", sombra=True, fijo=True, marca=1, dtMarca=24)],
    fuente="Prensa, enero de 2011 (RetailWire, Time)")

LZ((23, "Dijo que ir"), [(23, "Dijo que ir"), (23, "Y se le atribuye"), (23, "sesenta por ciento")], [
    L_titulo("«Ir a Ikea es una *experiencia sumisa*»", 960, 200, tam=76, marca=0, dtMarca=36),
    L_texto("Alan Penn · prensa, enero de 2011", 960, 300, dt=12),
    L_mancha([[460, 400], [860, 400], [860, 1000], [460, 1000]], p=1, color="#FBFBF8"),
    L_rotulo("Tu compra", 660, 450, p=1, dt=4, tam=40),
    [L_traza([[500, 520 + 46 * j], [820, 520 + 46 * j]], p=1, dt=6 + 2 * j, w=10, color="#B9BCC0", dur=8) for j in range(10)],
    [L_traza([[500, 520 + 46 * j], [820, 520 + 46 * j]], p=2, dt=8 + 4 * j, w=10, color="rojo", dur=8) for j in (1, 2, 4, 5, 7, 9)],
    L_cifra("≈ 60 %", 1350, 500, p=2, tam=170, color="rojo"),
    L_texto("de lo que se compra, sin planear", 1350, 615, p=2, dt=8),
    L_pildora("Estimación suya", 1350, 700, p=2, dt=16, color="tinta", tam=38),
    L_archivo(1350, 900, w=420, c=0, p=1, dt=8)],
   cam=[dict(x=960, y=540, z=1.0)],
   clips=[BOLSAS], fuente="Prensa, enero de 2011 (RetailWire, Time)")

LZ(24, [(24, 0), (24, "E Ikea respondió")], [
    L_traza([[960, 160], [960, 980]], w=3, color="tinta", dur=20),
    L_pildora("Alan Penn", 500, 220, color="rojo", tam=46),
    L_titulo("«Laberinto *deliberado*»", 500, 380, tam=72, marca=0, dtMarca=10),
    L_texto("estimación recogida por la prensa", 500, 490, dt=14),
    L_texto("no un estudio publicado", 500, 540, dt=18),
    L_pildora("Ikea", 1420, 220, p=1, color="azul", tam=46),
    L_titulo("«No buscan confundir, sino *dar ideas*»", 1420, 400, p=1, dt=4, tam=58, ancho=760, marca=1, dtMarca=40),
    L_archivo(1420, 750, w=600, c=0, p=1, dt=10)],
   cam=[dict(x=760, y=520, z=1.08), dict(p=1, x=960, y=540, z=1.0, dur=26)],
   clips=[DORMITORIO], fuente="Prensa, enero de 2011 · respuesta de Ikea")

LZ(25, [(25, 0), (25, "aparece el restaurante"), (25, "Las albóndigas")], [
    planta(pasos_camino=[(0, 0), (0, 4), (0, 8), (0, 12), (99, 0)],
           pasos_zona=[(0, 0), (0, 0), (0, 0), (1, 0), (99, 0), (99, 0)]),
    L_circulo(2250, 960, 260, 120, p=1, dt=10, color="rojo", w=7),
    L_pildora("Cuando ya estás cansado", 2250, 780, p=0, dt=20, color="tinta", tam=36),
    L_nota("las albóndigas", 2300, 1170, p=2, tam=64),
    L_archivo(1640, 860, w=440, c=0, p=1, dt=6, fijo=True)],
   cam=[dict(x=1450, y=850, z=0.62), dict(p=0, dt=10, x=2150, y=930, z=1.1, dur=40)],
   clips=[COMEDOR])

LZ(26, [(26, 0), (26, "Y en dos mil diecinueve")], [
    L_archivo(500, 420, w=660, c=0),
    L_cifra("+1.000 millones", 1400, 360, tam=104, color="rojo"),
    L_texto("de albóndigas al año", 1400, 460, dt=10),
    L_texto("según la prensa gastronómica", 1400, 510, dt=14),
    L_texto("Ventas de Ikea · 2019", 300, 820, a="i", p=1),
    L_barra(300, 900, 1300, p=1, dt=4, color="tinta", h=64),
    L_barra(300, 900, 65, p=1, dt=24, color="rojo", h=64),
    L_nota("≈ 5 %: la comida", 380, 1000, a="i", p=1, dt=30, tam=58)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=1, x=960, y=640, z=1.0, dur=24)],
   clips=[COMEN], fuente="Prensa gastronómica (Mashed, Chowhound) · Wikipedia")

LZ(27, [(27, 0), (27, "Ikea no publica"), (27, "Un antiguo"), (27, "a coste"), (27, "Es su testimonio")], [
    L_titulo("¿Las vende *a pérdida*?", 960, 180, tam=90, marca=0, dtMarca=14),
    L_pildora("Ikea no publica cuánto gana o pierde con la comida", 960, 320, p=1, color="tinta", tam=40),
    L_archivo(520, 660, w=720, c=0, p=2),
    L_titulo("«El margen nunca fue *el objetivo*»", 1380, 560, p=2, dt=4, tam=62, ancho=860, marca=2, dtMarca=50),
    L_texto("un antiguo gerente de uno de sus restaurantes", 1380, 690, p=2, dt=12),
    L_pildora("¿A coste?", 1380, 790, p=3, color="azul", tam=40), L_pildora("¿Perdiendo dinero?", 1380, 870, p=3, dt=12, color="rojo", tam=40),
    L_nota("es su testimonio · Ikea no lo comentó", 1380, 990, p=4, tam=52)],
   cam=[dict(x=960, y=520, z=1.02), dict(p=2, x=960, y=580, z=1.0, dur=26)],
   clips=[RESTAURANTE], fuente="The Hustle, 2024 (testimonio de un exgerente)")

LZ(28, [(28, 0), (28, "gastaban en muebles"), (28, "Cuidado"), (28, "Quizá come")], [
    L_rotulo("Un estudio italiano · 2012", 760, 180, tam=70, sale=2),
    L_texto("700 clientes", 760, 260, dt=8, sale=2),
    L_archivo(1560, 420, w=500, c=0, sale=2),
    L_texto("Gasto en muebles de quienes…", 300, 470, a="i", dt=10),
    L_texto("comían en el restaurante", 300, 550, a="i", p=1),
    L_barra(300, 610, 760, p=1, dt=4, color="azul", h=62),
    L_texto("no comían", 300, 710, a="i", p=1, dt=12),
    L_barra(300, 770, 330, p=1, dt=14, color="tinta", h=62),
    L_pildora("Más del doble", 1200, 610, a="i", p=1, dt=26, color="rojo", tam=42),
    L_pildora("Albóndiga", 460, 1040, p=2, color="azul", tam=44),
    L_flecha([[640, 1040], [1060, 1040]], p=2, dt=8, w=5, color="tinta"),
    L_pildora("Compra grande", 1300, 1040, p=2, dt=4, color="tinta", tam=44),
    L_traza([[800, 990], [900, 1090]], p=2, dt=24, w=9, color="rojo", dur=8), L_traza([[900, 990], [800, 1090]], p=2, dt=30, w=9, color="rojo", dur=8),
    L_nota("no está probado", 850, 940, p=2, dt=34, tam=50),
    L_flecha([[1300, 1110], [1300, 1190], [460, 1190], [460, 1110]], p=3, w=5, color="azul"),
    L_nota("¿o viene a comer quien ya venía a comprar mucho?", 880, 1255, p=3, dt=16, tam=46)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=2, x=960, y=830, z=1.0, dur=28)],
   clips=[FURGON], fuente="Estudio italiano de 2012, vía The Hustle")

# ============================================================ 29-37 · parte 5: de quien es Ikea
capitulo(29, 5, "¿De quién *es Ikea*?", "La respuesta es rara", CONSEJO)

FR = [240 + 120 * j for j in range(12)]


def organigrama(p=0, dt=0, ingka=None, sale=None):
    it = [L_pildora("Inter Ikea · dueña de la marca y del concepto", 960, 330, p=p, dt=dt, color="azul", tam=42, sale=sale),
          L_tabla(240, 560, 12, 1, 120, 120, p=p, dt=dt + 6, color="tinta", w=3, sobra=0, sale=sale)]
    if ingka is not None:
        it.append(L_mancha([[243, 563], [357, 563], [357, 677], [243, 677]], p=ingka, dt=dt, color="azul", op=0.85, sale=sale))
    return it


LZ(30, [(30, 0), (30, "Inter Ikea es"), (30, "Y doce"), (30, "El más grande")], [
    L_titulo("Ikea no es *una sola empresa*", 960, 170, tam=84, marca=0, dtMarca=24),
    organigrama(p=1)[0],
    L_traza([[960, 375], [960, 540]], p=2, w=3, color="tinta"),
    organigrama(p=2)[1],
    L_rotulo("12 franquiciados", 960, 760, p=2, dt=12, tam=60),
    L_texto("llevan las tiendas", 960, 830, p=2, dt=18),
    L_mancha([[243, 563], [357, 563], [357, 677], [243, 677]], p=3, color="azul", op=0.85),
    L_flecha([[420, 900], [310, 700]], p=3, dt=4, w=4, color="rojo"),
    L_pildora("Ingka · el más grande", 430, 950, p=3, dt=10, color="rojo", tam=42),
    L_foto("g_grande", 1480, 1010, 480, p=2, dt=10)],
   cam=[dict(x=960, y=500, z=1.02), dict(p=2, x=960, y=580, z=1.0, dur=26)],
   fuente="Ingka, «How we are organised»")

LZ(31, [(31, 0), (31, "Pase lo que"), (31, "Según los resultados")], [
    organigrama(ingka=0, sale=2),
    [L_flecha([[x + 60, 550], [960 + (x + 60 - 960) * 0.35, 385]], dt=10 + 2 * j, w=3, color="rojo", dur=14, punta=16, sale=2) for j, x in enumerate(FR)],
    L_rotulo("3 %", 1850, 400, dt=30, tam=100, color="rojo"),
    L_texto("de sus ventas", 1850, 490, dt=36),
    L_nota("pase lo que pase", 1850, 590, p=1, tam=58),
    L_texto("Cánones cobrados por Inter Ikea", 2650, 300, p=2, dt=6),
    L_texto("ejercicio 2025", 2650, 350, p=2, dt=10),
    L_cifra("1.320 M€", 2650, 480, p=2, dt=12, tam=170, color="rojo"),
    L_archivo(2650, 810, w=640, c=0, p=2, dt=4)],
   cam=[dict(x=1150, y=520, z=0.96), dict(p=2, x=2400, y=580, z=1.0, dur=34)],
   clips=[BILLETES], fuente="Ingka · Inter Ikea, resultados del ejercicio 2025")

LZ(32, [(32, 0), (32, "De una fundación"), (32, "El beneficio solo"), (32, "y el quince")], [
    L_titulo("¿Y de quién es *Ingka*?", 860, 170, tam=84, marca=0, dtMarca=16, sale=2),
    L_archivo(1620, 360, w=480, c=0, dt=10),
    L_flecha([[860, 250], [860, 360]], p=1, w=4, color="tinta"),
    L_pildora("Una fundación neerlandesa", 860, 420, p=1, dt=6, color="tinta", tam=46),
    L_texto("sin propietarios ni beneficiarios · según la empresa", 860, 500, p=1, dt=14),
    L_texto("El beneficio solo puede ir a dos sitios", 960, 660, p=2),
    L_barra(260, 780, 1190, p=2, dt=6, color="azul", h=90),
    L_rotulo("85 %", 855, 900, p=2, dt=20, tam=80, color="azul"), L_texto("se reinvierte", 855, 970, p=2, dt=24),
    L_barra(1452, 780, 210, p=3, color="ama", h=90),
    L_rotulo("15 %", 1557, 900, p=3, dt=10, tam=80), L_texto("dividendo · fines benéficos", 1557, 970, p=3, dt=14)],
   cam=[dict(x=960, y=470, z=1.0), dict(p=2, x=960, y=640, z=1.0, dur=26)],
   clips=[FIRMA], fuente="Ingka, Annual Summary FY25")

LZ(33, [(33, 0), (33, "el tres por ciento"), (33, "aunque la tienda")], [
    estanteria(260, 230, 300, 470, dt=4),
    L_texto("Compras una estantería", 410, 770, dt=10),
    L_foto("g_bolsa", 680, 700, 150, dt=16),
    L_texto("Lo que pagas", 800, 380, a="i", dt=8),
    L_barra(800, 450, 900, dt=10, color="tinta", h=80),
    L_barra(1673, 450, 27, p=1, color="rojo", h=80),
    L_circulo(1686, 450, 60, 70, p=1, dt=10, color="rojo"),
    L_flecha([[1686, 520], [1600, 640]], p=1, dt=18, w=4, color="rojo"),
    L_pildora("3 % · a la dueña de la marca", 1400, 700, p=1, dt=24, color="rojo", tam=42),
    L_nota("aunque la tienda sea de otra", 1300, 850, p=2, tam=62)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=1, x=1060, y=560, z=1.04, dur=24)],
   fuente="ejemplo nuestro con el canon del 3 %")

LZ(34, [(34, 0), (34, "En su ejercicio"), (34, "En el de dos mil"), (34, "Un dos por ciento"), (34, "Tercer año")], [
    L_foto("g_globo", 360, 980, 380, dt=4),
    L_rotulo("Todas las tiendas Ikea del mundo", 1180, 220, tam=60, dt=6),
    L_texto("Ventas · ejercicio que acaba en agosto", 1180, 290, dt=12),
    L_texto("2025", 700, 400, a="i", p=1),
    L_barra(700, 460, 820, p=1, dt=4, color="azul", h=56, valor="44.600 M€"),
    L_texto("2026", 700, 560, a="i", p=2),
    L_barra(700, 620, 805, p=2, dt=4, color="tinta", h=56, valor="43.800 M€"),
    L_cifra("−2 %", 1180, 810, p=3, tam=150, color="rojo"),
    L_pildora("Tercer año seguido de caída", 1180, 950, p=4, color="rojo", tam=44)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=3, x=1000, y=580, z=1.0, dur=24)],
   fuente="Ikea, newsroom FY25 · Irish Times, 06-11-2026")

LZ(35, [(35, 0), (35, "Ingka, el mayor"), (35, "un treinta"), (35, "Y según la prensa"), (35, "Las ventas bajan")], [
    L_titulo("La *paradoja*", 960, 170, tam=104, marca=0, dtMarca=14, sale=4),
    L_texto("Beneficio de Ingka · ejercicio 2026", 560, 340, p=1, sale=4),
    L_cifra("1.942 M€", 560, 470, p=1, dt=4, tam=150, color="azul"),
    L_pildora("+37,6 %", 560, 610, p=2, color="azul", tam=50),
    L_foto("g_tienda", 1420, 760, 400, p=3),
    L_pildora("Venta de inmuebles", 1420, 830, p=3, dt=6, color="tinta", tam=42),
    L_texto("según la prensa económica sueca", 1420, 900, p=3, dt=12),
    L_flecha([[560, 1060], [1160, 1260]], p=4, w=8, color="rojo", dur=20), L_rotulo("Ventas", 1200, 1270, a="i", p=4, dt=16, tam=56, color="rojo"),
    L_flecha([[560, 1260], [1160, 1060]], p=4, dt=8, w=8, color="azul", dur=20), L_rotulo("Beneficio", 1200, 1050, a="i", p=4, dt=24, tam=56, color="azul")],
   cam=[dict(x=960, y=520, z=1.0), dict(p=4, x=960, y=820, z=1.0, dur=28)],
   fuente="Placera/Finwire, 17-11-2026")

BADA = geo(2.25, 41.45)
LZ(36, [(36, 0), (36, "Hoy tiene"), (36, "y quiere abrir")], [
    L_mapa_espana(),
    L_punto(*BADA, dt=20), L_rotulo("Badalona · 1996", BADA[0] - 40, BADA[1] - 60, a="d", dt=26, tam=50),
    L_rotulo("Ikea en España", 1800, 470, a="d", p=1, tam=70, fijo=True),
    L_pildora("Una treintena de tiendas", 1800, 650, a="d", p=1, dt=8, color="azul", tam=40, fijo=True),
    L_pildora("Unos 80 puntos de contacto", 1800, 740, a="d", p=1, dt=18, color="azul", tam=40, fijo=True),
    L_pildora("+15 tiendas compactas hasta 2030", 1800, 830, a="d", p=2, color="rojo", tam=40, fijo=True),
    L_foto("g_grande", 1700, 1050, 340, p=1, dt=24, fijo=True)],
   cam=[dict(x=1150, y=420, z=1.6), dict(p=1, x=1300, y=600, z=0.7, dur=34)],
   fuente="The Objective, 29-04-2026 · L'Express Franchise, 09-07-2026")

LZ(37, [(37, 0), (37, "Ciento sesenta"), (37, "Unos cincuenta"), (37, "Y, según un portal")], [
    L_rotulo("España · ejercicio 2025", 780, 170, tam=62),
    L_tabla(260, 240, 2, 4, 520, 160, color="tinta", w=3, dt=4),
    L_texto("Ventas", 300, 320, a="i", dt=10), L_cifra("1.986 M€", 1040, 320, dt=12, tam=90, color="azul"),
    L_texto("Productos vendidos", 300, 480, a="i", p=1), L_cifra("164 millones", 1040, 480, p=1, dt=2, tam=76, color="azul"),
    L_texto("Visitas a sus tiendas", 300, 640, a="i", p=2), L_cifra("≈ 50 millones", 1040, 640, p=2, dt=2, tam=76, color="azul"),
    L_texto("Beneficio", 300, 800, a="i", p=3), L_cifra("164 M€", 960, 800, p=3, dt=2, tam=76, color="rojo"),
    L_pildora("+22,4 %", 1210, 800, p=3, dt=14, color="rojo", tam=34),
    L_texto("según un portal especializado en franquicias", 780, 960, p=3, dt=20),
    L_archivo(1620, 560, w=520, c=0, dt=8)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=3, x=960, y=580, z=1.0, dur=24)],
   clips=[CARROS], fuente="Forbes España, 16-10-2025 · L'Express Franchise, 16-02-2026")

# ============================================================ 38-46 · parte 6: la cuenta de verdad
capitulo(38, 6, "La cuenta *de verdad*", "¿Cómo puede salir más caro?", CALCU)

LZ(39, [(39, 0), (39, "Si no tienes"), (39, "Un armario")], [
    manual(1, "El transporte"),
    L_texto("La etiqueta no incluye ni transporte ni montaje", 310, 280, a="i", dt=14),
    L_foto("g_furgo", 600, 640, 620, p=1),
    L_traza([[260, 760], [1000, 760]], p=1, dt=6, w=6, color="rojo", dur=18),
    L_punto(260, 760, p=1, dt=6, pulso=False), L_punto(1000, 760, p=1, dt=24),
    L_cifra("29,90 €", 260, 850, p=1, dt=6, tam=72, color="rojo", fija=True), L_cifra("109 €", 1000, 850, p=1, dt=24, tam=72, color="rojo", fija=True),
    L_texto("envío de un pedido voluminoso en España", 630, 940, p=1, dt=30),
    cuenta(1160, 330, [("Armario o cama", "400–600 €", 2, 4), ("Envío estándar", "59,90 €", 2, 16, "rojo")], w=720, p=2, tamV=44),
    L_foto("g_cama", 1500, 960, 520, p=2, dt=10)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=2, x=1000, y=560, z=1.0, dur=24)],
   fuente="Ikea España, entregas (consultado el 01-12-2026)")

LZ(40, [(40, 0), (40, "Si no quieres"), (40, "Pero en su web")], [
    manual(2, "El montaje"),
    L_foto("g_taladro", 500, 820, 380, p=1),
    L_pildora("TaskRabbit · una plataforma de su grupo", 1260, 380, p=1, dt=8, color="azul", tam=40),
    L_tabla(940, 540, 1, 2, 640, 110, p=2, color="tinta", w=3, sobra=0),
    L_texto("Web española · tu carrito", 1260, 595, p=2, dt=6),
    L_texto("Montaje", 980, 705, a="i", p=2, dt=10), L_rotulo("¿? €", 1540, 705, a="d", p=2, dt=14, tam=56, color="rojo"),
    L_nota("la tarifa solo sale al añadirlo al carrito", 1260, 860, p=2, dt=22, tam=50)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=1000, y=560, z=1.0, dur=24)],
   fuente="Ikea España, servicio de montaje")

LZ((40, "Como referencia"), [(40, "Como referencia"), (40, "Y en la web")], [
    L_texto("Lo que cuesta que te lo monten", 760, 250),
    L_archivo(1560, 330, w=480, c=0, p=1),
    L_texto("Portugal · tarifa de Ikea, desde", 300, 400, a="i", dt=6),
    L_barra(300, 470, 200, dt=10, color="azul", valor="19 €"),
    L_texto("Un cliente se queja en la web de la OCU", 300, 610, a="i", p=1),
    L_barra(300, 680, 1000, p=1, dt=6, color="rojo", valor="95 €"),
    L_nota("un caso, no una tarifa", 1000, 820, p=1, dt=30, tam=56)],
   cam=[dict(x=960, y=500, z=1.04), dict(p=1, x=960, y=540, z=1.0, dur=24)],
   clips=[TECLADO], fuente="Ikea Portugal · OCU Reclamar, 2021")

LZ(41, [(41, 0), (41, "Es una estimación")], [
    cuenta(260, 150, [("Mueble barato", "100 %", 0, 8), ("+ Envío", "+", 0, 16), ("+ Montaje", "+", 0, 24)], w=760,
           total=("Puede subir", "+20–30 %", 0, 34)),
    L_pildora("Estimación nuestra", 1450, 330, p=1, color="tinta", tam=42),
    L_nota("depende mucho del producto", 1450, 450, p=1, dt=12, tam=56),
    L_archivo(1450, 750, w=560, c=0, dt=20)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=1, x=1000, y=520, z=1.04, dur=24)],
   clips=[CUENTAS], fuente="estimación nuestra con las tarifas de envío de Ikea")

LZ(42, [(42, 0), (42, "En dos mil veintiuno"), (42, "Con ese precio"), (42, "Y nadie")], [
    manual(3, "Tu tiempo"),
    L_foto("g_reloj", 480, 880, 330, dt=8),
    L_cifra("19,70 €", 1250, 420, p=1, tam=170, color="azul"),
    L_texto("la hora · montadores de TaskRabbit en España, 2021", 1250, 540, p=1, dt=10),
    L_titulo("Cada hora con la llave Allen vale *casi 20 €*", 1250, 720, p=2, tam=62, ancho=1000, marca=2, dtMarca=40),
    L_nota("y nadie te la paga", 1250, 900, p=3, tam=64)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=1000, y=600, z=1.0, dur=24)],
   fuente="Genbeta, 27-07-2021")

LZ(43, [(43, 0), (43, "Las flechas"), (43, "el restaurante"), (43, "ese sesenta")], [
    planta(pasos_camino=[(1, 0), (1, 6), (1, 12), (1, 18), (1, 24)],
           pasos_zona=[(0, 0), (0, 0), (0, 0), (2, 0), (0, 0), (0, 0)]),
    L_circulo(2250, 960, 260, 120, p=2, dt=6, color="rojo", w=7),
    L_rotulo("4 · El paseo", 120, 105, a="i", tam=70, fijo=True),
    L_pildora("≈ 60 % no venías a comprarlo", 660, 105, a="i", p=3, color="rojo", tam=40, fijo=True),
    L_archivo(1640, 860, w=440, c=0, p=3, dt=6, fijo=True)],
   cam=[dict(x=1450, y=760, z=0.58), dict(p=2, x=1500, y=780, z=0.6, dur=40)],
   clips=[BOLSAS], fuente="Alan Penn (estimación, prensa de 2011)")

LZ(44, [(44, 0), (44, "Si recoges"), (44, "El paquete plano"), (44, "Y no hay")], [
    L_titulo("Para ser justos: *la otra cara*", 960, 170, tam=80, marca=0, dtMarca=36),
    L_foto("g_balanza", 960, 760, 520, dt=6),
    L_cifra("0 €", 380, 450, p=1, tam=150, color="azul", fija=True),
    L_texto("de extra si recoges y montas tú", 380, 560, p=1, dt=8),
    L_titulo("La caja plana sí *abarata* el mueble", 1540, 470, p=2, tam=54, ancho=600, marca=2, dtMarca=24),
    L_titulo("Ningún estudio público compara Ikea con un mueble ya montado *de otra tienda*", 960, 920, p=3, tam=52, ancho=1500,
             marca=3, dtMarca=50)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=3, x=960, y=580, z=1.0, dur=24)])

LZ(45, [(45, 0), (45, "En septiembre"), (45, "En toda Europa")], [
    L_rotulo("Desde 2024, bajando precios", 960, 180, tam=72, color="azul"),
    L_recorte("Ikea pone *53,4 millones* para rebajar 397 productos en España", 820, 480, w=1060, tam=58, marca=1, dtMarca=40, rot=-1, p=1,
              cabecera="Problemas Millonarios · Hemeroteca", fecha="sept. 2026", fuente="L'Express Franchise, 01-09-2026", lineas=2),
    L_pildora("−21 % de media", 1620, 330, p=1, dt=60, color="rojo", tam=44),
    L_archivo(1620, 600, w=460, c=0, p=1, dt=10),
    L_texto("Dinero para bajar precios", 300, 860, a="i", p=2),
    L_barra(300, 930, 40, p=2, dt=4, color="rojo", h=60, valor="53,4 M€ · España"),
    L_barra(300, 1050, 900, p=2, dt=12, color="azul", h=60, valor="1.200 M€ · Europa")],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=960, y=760, z=1.0, dur=26)],
   clips=[MONEDA], fuente="L'Express Franchise, 01-09-2026 · Irish Times")

LZ(46, [(46, 0), (46, "En dos mil veinticinco"), (46, "Vende más")], [
    L_archivo(560, 400, w=760, c=0),
    L_titulo("«Ser más asequible no es *cosa de un año*»", 1440, 330, tam=62, ancho=820, marca=0, dtMarca=60),
    L_texto("Jakub Jankowski", 1440, 480, dt=14), L_texto("consejero delegado de Inter Ikea", 1440, 525, dt=18),
    L_texto("Ingka · ejercicio 2025", 960, 720, p=1),
    L_pildora("Unidades vendidas: +1,6 %", 620, 830, p=1, dt=6, color="azul", tam=42),
    L_pildora("Ingresos: −0,9 %", 1330, 830, p=1, dt=16, color="rojo", tam=42),
    L_titulo("Vende *más por menos*", 960, 1000, p=2, tam=90, marca=2, dtMarca=10)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=1, x=960, y=640, z=1.0, dur=26)],
   clips=[MESA_REU], fuente="Irish Times, 06-11-2026 · Ingka, Annual Summary FY25")

# ============================================================ 47-50 · cierre
LZ(47, [(47, 0), (48, 0), (48, "Porque el último"), (48, "Y porque")], [
    L_titulo("¿Por qué te hace *montar*?", 960, 190, tam=92, marca=0, dtMarca=20),
    paso_n(1, 380, 360, p=1, tam=80),
    L_foto("g_camion", 380, 590, 400, p=1, dt=6),
    L_cifra("−70 %", 380, 700, p=1, dt=10, tam=90, color="azul", fija=True),
    L_texto("no transporta aire", 380, 790, p=1, dt=14),
    paso_n(2, 960, 360, p=2, tam=80),
    L_cifra("0 €", 960, 560, p=2, dt=6, tam=130, color="rojo", fija=True),
    L_texto("el último tramo eres tú", 960, 680, p=2, dt=12),
    paso_n(3, 1540, 360, p=3, tam=80),
    L_cifra("+63 %", 1540, 560, p=3, dt=6, tam=130, color="azul", fija=True),
    L_texto("terminado, te gusta más", 1540, 680, p=3, dt=12)],
   cam=[dict(x=960, y=500, z=1.06), dict(p=1, x=960, y=540, z=1.0, dur=30)],
   fuente="Furniture World · Norton, Mochon y Ariely, 2012")

LZ(49, [(49, 0), (49, "Sino porque"), (49, "el envío"), (49, "el montaje"), (49, "tu domingo"), (49, "y todo lo que")], [
    L_titulo("¿Y por qué puede salir *más caro*?", 520, 260, tam=72, ancho=760, marca=0, dtMarca=40),
    L_texto("No porque el mueble sea caro", 520, 420, dt=20),
    L_foto("g_tique", 480, 1010, 400, p=1),
    cuenta(1060, 90, [("La etiqueta", "400 €", 1, 4), ("El envío", "59,90 €", 2, 0, "rojo"), ("El montaje", "¿?", 3, 0, "rojo"),
                      ("Tu domingo", "≈ 20 €/h", 4, 0, "rojo"), ("Lo que metiste en el carro", "¿?", 5, 0, "rojo")], w=760, fh=100,
           total=("Total", "más de lo previsto", 5, 24), p=1, tamT=40)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=4, x=980, y=550, z=1.0, dur=30)],
   fuente="Ikea España, entregas · Genbeta, 2021")

abre(50, [(50, 0), (50, "El mueble?"), (50, "O el paseo?")], ALMACEN, extra=[
    L_titulo("¿Qué te ha costado *de verdad*?", 116, 700, a="i", tam=90, color="blanco", sombra=True, fijo=True, marca=0, dtMarca=50, dt=6),
    L_rotulo("¿El mueble?", 120, 840, a="i", p=1, tam=90, color="blanco", fijo=True, sombra=True),
    L_rotulo("¿O el paseo?", 120, 960, a="i", p=2, tam=90, color="ama", fijo=True, sombra=True)])

if __name__ == "__main__":
    G.escribe("IKEA")
