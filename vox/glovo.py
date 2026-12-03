"""Glovo · «Por que pierde dinero con muchos pedidos (y sigue repartiendo)» — edicion «lienzo» (Vox x Johnny Harris).

Papel calido y una camara que viaja; metraje a sangre para situar; cada dato como prueba. Recursos propios del tema:
plano de ciudad a vista de pajaro con la ruta del repartidor, la «hora» como una tira de 60 minutos (pedidos y
espera), el tique del pedido de 20 euros, la causa penal contada solo con hechos procesales (investigado, la
Fiscalia pide juicio, el juez no ha decidido, no hay condena) y un organigrama para la venta.
La version anterior («libre denso», rechazada) esta en vox/flujo/viejos/glovo_libre.py.

    python glovo.py      -> vox/glovo.spec.json
"""
from planos import *

MARCA = {"nombre": "GLOVO", "color": "#00A082", "claro": "#FFF4D6", "oscuro": "#06291F", "acento": "#FFC244"}
G = Guion("glovo", MARCA, medios=["parallax2/proyecto/stock_mercadona", "parallax2/proyecto/stock_bar", "parallax2/proyecto/stock_banco",
                                  "parallax2/proyecto/stock_taxi", "parallax2/proyecto/stock_burger", "parallax2/proyecto/stock_aerolinea",
                                  "parallax2/proyecto/stock_aeropuerto"],
          estilo=dict(nombre="vox_jh_glovo", cortes=["corte"], grano=0.06, vineta=0.2))
G.relevo = False
G.paleta = dict(papel="#F1E9D8", rojo="#D2453A", azul="#2E6B57", ama="#FFC244", texto="#5E5648")
P = por_parrafos(G, "GLOVO")
LZ = G.lienzo

# clips revisados a ojo (fotograma a 1 s y al 60 %); los nombres del banco a veces mienten
RIDER_B = "delivery_rider_bike_26"               # repartidor en bici con caja amarilla (sin marca)
RIDER_R = "delivery_rider_scooter_city_195"      # repartidor con bolsa roja, de espaldas
CIUDAD_N = "delivery_rider_scooter_city_127"     # (mal etiquetado) cruce de ciudad de noche desde arriba
NEON = "night_city_aerial_neon_101"
PUEBLO = "aerial_town_street_rooftops_224"
PUEBLO_N = "night_street_city_52"                # (mal etiquetado) pueblo de noche desde el aire
CALLE_N = "empty_city_street_dawn_14"            # calle vacia de noche
ROT = "aerial_roundabout_city_traffic_152"
LLUVIA = "driving_night_rain_4"
BURGER = "burger_close_up_9"
MONTA = "burger_assembly_15"
PLANCHA = "cook_flipping_burgers_20"
COCINA = "kitchen_staff_working_21"
MOSTRADOR = "customer_ordering_counter_27"
TARJETA = "paying_card_terminal_22"
MOVIL = "phone_app_map_20"                       # dedo sobre un movil
GPS = "navigation_gps_map_21"
CALC = "calculator_papers_desk_142"
FACTURAS = "invoices_paperwork_desk_290"
CARPETAS = "stamping_documents_36"               # (mal etiquetado) archivadores
JUICIO = "legal_desk_gavel_scales_61"
MAZO = "court_gavel_judge_35"
TRIBUNAL = "courthouse_columns_facade_steps_53"
FACHADA = "government_building_facade_arches_145"
BRUSELAS = "brussels_european_commission_building_35"
REUNION = "corporate_meeting_boardroom_152"
CUENTA = "counting_euro_banknotes_hands_close_140"
BOLSA = "stock_exchange_trading_floor_screens_31"
RASCA = "corporate_office_building_gl_123"
GAUDI = "148_casa_mil_pg_de_gr_9078"             # Casa Mila, Barcelona
PALETS = "warehouse_pallets_38"
SUPER = "hands_checkout_scanner_groceries_bag_101"
TAPIADO = "closed_bar_shutter_7"                 # (mal etiquetado) ventanas tapiadas

ESPERA = "#EBC6BA"      # minutos de espera (rosa palido)
MANZ = "#E1D3B8"        # manzanas del plano de ciudad
GRIS = "#B9B0A2"


def abre(de, pasos, clip, rotulo=None, sub=None, extra=(), fuente=None, clips=()):
    """Metraje a sangre sin oscurecer + rotulo de lugar/idea abajo a la izquierda (Johnny Harris)."""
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


def hora(x, y, w, tramos, p=0, dt=0, h=90, sale=None, rotulos=True):
    """Una hora de repartidor como tira de 60 minutos. tramos = [(min0, min1, color[, paso, dt])]; lo que no
    se pinta es espera. Los cortes entre tramos se ven como rayas finas."""
    k = w / 60
    it = [L_traza([[x, y], [x + w, y], [x + w, y + h], [x, y + h], [x, y]], p=p, dt=dt, w=3, color="tinta", dur=22, sale=sale)]
    for j, tr in enumerate(tramos):
        a, b, c = tr[:3]
        pp = tr[3] if len(tr) > 3 else p
        dd = tr[4] if len(tr) > 4 else dt + 14 + 8 * j
        it.append(L_mancha([[x + a * k + 4, y + 4], [x + b * k - 4, y + 4], [x + b * k - 4, y + h - 4], [x + a * k + 4, y + h - 4]],
                           p=pp, dt=dd, color=c, sale=sale))
    if rotulos:
        it += [L_texto("0 min", x, y + h + 32, a="i", p=p, dt=dt + 8, sale=sale),
               L_texto("60 min", x + w, y + h + 32, a="d", p=p, dt=dt + 8, sale=sale)]
    return it


BW, BH, CA = 200, 150, 44      # manzana y calle del plano de ciudad


def manzanas(x0, y0, cols, rows, p=0, dt=0, falta=(), sale=None):
    out = []
    for r in range(rows):
        for c in range(cols):
            if (c, r) in falta:
                continue
            x, y = x0 + c * (BW + CA), y0 + r * (BH + CA)
            out.append(L_mancha([[x, y], [x + BW, y], [x + BW, y + BH], [x, y + BH]], p=p, dt=dt + 2 * ((c * 3 + r) % 7), color=MANZ, sale=sale))
    return out


def cx(x0, c):
    """x de la calle vertical numero c (entre la columna c-1 y la c)."""
    return x0 + c * (BW + CA) - CA // 2


def cy(y0, r):
    return y0 + r * (BH + CA) - CA // 2


def tacha(x, y, p, dt=0, r=26):
    return [L_traza([[x - r, y - r], [x + r, y + r]], p=p, dt=dt, w=8, color="rojo", dur=8),
            L_traza([[x + r, y - r], [x - r, y + r]], p=p, dt=dt + 6, w=8, color="rojo", dur=8)]


def bien(x, y, p, dt=0, color="azul"):
    return L_traza([[x - 22, y], [x - 6, y + 18], [x + 26, y - 20]], p=p, dt=dt, w=8, color=color, dur=10)


# ============================================================ 0-3 · gancho
abre(0, [(0, 0), (0, "En media hora")], BURGER, "Una hamburguesa de 20 €", "En media hora, una mochila amarilla llama a tu puerta",
     clips=[(RIDER_B, 1)])

BCN = geo(2.17, 41.39)
LZ(1, [(1, 0), (1, "desde que nació"), (1, "Y sin embargo"), (1, "una incertidumbre")], [
    L_cifra("+1.000 M", 2500, 400, tam=220, color="azul", dt=4, sale=1),
    L_texto("de pedidos repartidos desde 2015", 2500, 540, dt=14, sale=1),
    L_foto("g_mochila", 2500, 960, 330, dt=10, sale=1),
    L_mapa_espana(p=1),
    L_punto(*BCN, p=1, dt=20), L_rotulo("Barcelona", BCN[0] - 30, BCN[1] + 60, a="d", p=1, dt=24, tam=50),
    L_archivo(1700, 250, w=480, c=0, p=1, dt=16),
    L_recorte("Su dueña ve una «*incertidumbre significativa*» sobre si Glovo España podrá seguir funcionando", 2300, 1400, w=1150, tam=60,
              marca=3, dtMarca=4, rot=-1.2, p=2, cabecera="Problemas Millonarios · Hemeroteca", fecha="ago. 2025",
              fuente="Delivery Hero, informe semestral 2025", lineas=2)],
   cam=[dict(x=2450, y=560, z=1.0), dict(p=1, x=1300, y=400, z=1.2, dur=34), dict(p=2, x=2300, y=1360, z=1.0, dur=36)],
   clips=[GAUDI], fuente="Glovo, mayo de 2025 · Delivery Hero, informe semestral 2025")

LZ(2, [(2, 0), (2, "Y dudas"), (3, 0), (3, "¿Y por qué")], [
    L_foto("g_balanza", 960, 900, 760, dt=4),
    L_pildora("1.000 M de pedidos", 717, 690, color="azul", tam=38, dt=12),
    L_pildora("¿Seguirá existiendo?", 1211, 690, p=1, color="rojo", tam=38),
    L_archivo(960, -560, w=760, c=0, p=2),
    L_titulo("¿Cómo se pierde dinero con algo que *todo el mundo usa*?", 960, -250, p=2, dt=8, tam=72, ancho=1500, marca=2, dtMarca=50),
    L_titulo("¿Y por qué, aun así, *sigue repartiendo*?", 960, -80, p=3, tam=64, marca=3, dtMarca=30, color="azul")],
   cam=[dict(x=960, y=600, z=1.0), dict(p=2, x=960, y=-400, z=0.95, dur=34)],
   clips=[MOSTRADOR])

LZ((3, "Para entenderlo"), [(3, "Para entenderlo"), (3, "y repartir")], [
    L_foto("g_mochila", 640, 920, 640, dt=2),
    L_cifra("20 €", 1380, 470, tam=260, color="rojo", fija=True, dt=10),
    L_nota("vamos a repartirlos", 1380, 690, p=1, tam=64)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=1, x=1020, y=580, z=1.06, dur=40)])

# ============================================================ 4-13 · parte 1: abre la bolsa
capitulo(4, 1, "Abre *la bolsa*", "La cuenta de un pedido de 20 €", COCINA)

LZ((4, "Tu hamburguesa"), [(4, "Tu hamburguesa"), (4, "el restaurante le paga"), (4, "Según los propios"), (4, "En algunos acuerdos")], [
    L_archivo(1500, 290, w=560, c=0),
    L_cifra("20 €", 300, 430, a="i", tam=150, color="tinta", fija=True),
    L_texto("tu pedido", 306, 520, a="i", dt=6),
    L_barra(300, 640, 1200, color="tinta", h=90, dt=6),
    L_mancha([[1140, 599], [1500, 599], [1500, 681], [1140, 681]], p=1, color="rojo"),
    L_texto("Para el restaurante", 720, 730, p=1, dt=6),
    L_texto("Comisión para Glovo", 1320, 730, p=1, dt=10, color="rojo"),
    L_rotulo("≈ 30 %", 1320, 830, p=2, tam=84, color="rojo"),
    L_texto("con reparto de Glovo, según los hosteleros", 1320, 900, p=2, dt=8),
    L_traza([[1080, 570], [1080, 710]], p=3, w=5, color="rojo", dur=10),
    L_nota("hasta 35 %", 1000, 535, p=3, dt=8, tam=52)],
   cam=[dict(x=920, y=540, z=1.0), dict(p=2, x=980, y=600, z=1.0, dur=26)],
   clips=[PLANCHA], fuente="Hosteleros, vía Qamarero (estimación)")

TQ = "#FFFDF6"
LZ(5, [(5, 0), (5, "Seis euros"), (5, "Súmale"), (5, "que cambian"), (5, "Digamos")], [
    L_archivo(300, 420, w=440, c=0),
    L_mancha([[620, 140], [1340, 150], [1336, 820], [616, 812]], color=TQ, dt=2),
    L_rotulo("Tu pedido", 978, 220, tam=56, dt=6),
    L_traza([[660, 270], [1300, 270]], w=2, color="tinta", dt=10),
    L_texto("Comisión (30 % de 20 €)", 660, 360, a="i", tam=28, color="tinta", dt=12),
    L_nota("pongamos 30 %", 1400, 250, a="i", tam=54, dt=4),
    L_rotulo("6 €", 1300, 360, a="d", p=1, tam=70, color="rojo"),
    L_texto("Tarifa de servicio (tú)", 660, 470, a="i", tam=28, color="tinta", p=2),
    L_texto("Gastos de envío (tú)", 660, 560, a="i", tam=28, color="tinta", p=2, dt=8),
    L_rotulo("?", 1300, 470, a="d", p=2, tam=70, color="gris", sale=4), L_rotulo("?", 1300, 560, a="d", p=2, dt=8, tam=70, color="gris", sale=4),
    L_archivo(300, 760, w=440, c=1, p=3),
    L_pildora("Distancia", 1420, 450, a="i", p=3, color="azul", tam=38), L_pildora("Hora", 1420, 550, a="i", p=3, dt=8, color="azul", tam=38),
    L_pildora("Lluvia", 1420, 650, a="i", p=3, dt=16, color="azul", tam=38),
    L_traza([[1230, 440], [1250, 440], [1250, 590], [1230, 590]], p=4, w=4, color="azul", dur=12),
    L_rotulo("≈ 2-3 €", 1300, 690, a="d", p=4, dt=6, tam=70, color="azul")],
   cam=[dict(x=980, y=470, z=1.0), dict(p=3, x=1000, y=500, z=0.97, dur=26)],
   clips=[MOSTRADOR, (LLUVIA, 3)], fuente="ejemplo nuestro · Glovo, condiciones de uso")

LZ(6, [(6, 0), (6, "Es un ejemplo")], [
    L_cifra("6 €", 420, 440, tam=150, color="rojo", fija=True, dt=4), L_texto("comisión", 420, 540, dt=8),
    L_rotulo("+", 680, 440, tam=110, dt=10),
    L_cifra("2-3 €", 960, 440, tam=150, color="azul", fija=True, dt=14), L_texto("lo que pagas tú", 960, 540, dt=18),
    L_rotulo("=", 1250, 440, tam=110, dt=22),
    L_cifra("8-9 €", 1560, 440, tam=170, color="tinta", fija=True, dt=26), L_texto("ingresa Glovo por el pedido", 1560, 570, dt=30),
    L_circulo(1560, 440, 230, 115, dt=40),
    L_foto("g_monedas", 1760, 1010, 130, dt=20),
    L_nota("ejemplo nuestro, no un dato de la empresa", 860, 780, p=1, tam=56)],
   cam=[dict(x=960, y=520, z=1.04), dict(p=1, x=960, y=580, z=1.0, dur=24)], fuente="ejemplo nuestro")

LZ(7, [(7, 0), (7, "Y aquí está")], [
    L_foto("g_repartidor", 600, 960, 760, dt=2),
    L_titulo("Con eso hay que pagar a *la persona de la moto*", 1080, 380, a="i", tam=72, ancho=760, marca=0, dtMarca=40, dt=8),
    L_nota("el centro de toda la historia", 1090, 700, a="i", p=1, tam=60)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=1, x=1010, y=560, z=1.05, dur=30)])

LZ(8, [(8, 0), (8, "El convenio"), (8, "Con la Seguridad")], [
    L_archivo(560, 400, w=820, c=0),
    L_pildora("Julio de 2025: asalariados", 560, 760, color="azul", tam=44, dt=10),
    L_texto("Convenio de mensajería · mínimo", 1450, 290, p=1),
    L_cifra("9,26 €", 1450, 420, p=1, dt=4, tam=170, color="tinta"), L_texto("la hora", 1450, 530, p=1, dt=10),
    L_rotulo("+ Seguridad Social de la empresa", 1450, 650, p=2, tam=46, color="azul"),
    L_cifra("> 12 €", 1450, 800, p=2, dt=10, tam=190, color="rojo", fija=True),
    L_texto("le cuesta cada hora de repartidor", 1450, 930, p=2, dt=16)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=2, x=1010, y=600, z=1.0, dur=26)],
   clips=[RIDER_R], fuente="Fairwork · Merca2, 2025 · cálculo nuestro")

LZ(9, [(9, 0), (9, "cada pedido"), (9, "Sale a cuenta"), (10, 0), (10, "ese pedido"), (10, "Y ya no")], [
    L_rotulo("Una hora de repartidor", 830, 170, tam=56),
    L_foto("g_reloj", 190, 560, 170, dt=6),
    L_texto("2,5 pedidos", 380, 250, a="i", dt=8, color="azul"),
    hora(380, 280, 900, [(0, 24, "azul"), (24, 48, "azul"), (48, 60, "azul")]),
    L_cifra("≈ 5 €", 1560, 320, p=1, tam=130, color="azul", fija=True), L_texto("cuesta cada pedido", 1560, 410, p=1, dt=6),
    L_pildora("Sale a cuenta", 830, 470, p=2, color="azul", tam=40),
    L_texto("1 pedido", 380, 610, a="i", p=3, color="rojo"),
    hora(380, 640, 900, [(0, 24, "tinta"), (24, 60, ESPERA)], p=3),
    L_texto("esperando", 1010, 685, p=3, dt=40, color="rojo"),
    L_cifra("> 12 €", 1560, 680, p=4, tam=130, color="rojo", fija=True), L_texto("cuesta ese pedido", 1560, 770, p=4, dt=6),
    L_pildora("Ya no sale", 830, 830, p=5, color="rojo", tam=40)],
   cam=[dict(x=960, y=470, z=1.04), dict(p=3, x=960, y=560, z=1.0, dur=28)], fuente="ejemplo nuestro con el convenio de 2025")

LZ(11, [(11, 0), (11, "el cobro"), (11, "los descuentos"), (11, "la atención"), (11, "la tecnología"), (11, "y la publicidad")], [
    L_cifra("8-9 €", 330, 300, tam=140, color="tinta", fija=True), L_texto("lo que ingresa", 330, 400, dt=6),
    L_traza([[600, 220], [600, 860]], w=3, color="tinta", dur=20),
    L_rotulo("− Repartidor", 640, 300, a="i", tam=52, color="rojo", dt=8),
    [L_rotulo(t, 640, 400 + 90 * j, a="i", p=j + 1, tam=52, color="tinta")
     for j, t in enumerate(["− Cobro con tarjeta", "− Descuentos", "− Atención al cliente", "− Tecnología", "− Publicidad"])],
    L_archivo(1520, 330, w=600, c=0, p=1),
    L_nota("¿y qué queda?", 1500, 700, p=5, dt=16, tam=64)],
   cam=[dict(x=960, y=520, z=1.02), dict(p=3, x=980, y=560, z=1.0, dur=40)], clips=[TARJETA])

X0, Y0 = 200, 140
LZ(12, [(12, 0), (12, "Cada minuto"), (12, "alguien lo")], [
    manzanas(X0, Y0, 7, 4),
    L_traza([[cx(X0, 1), cy(Y0, 1)], [cx(X0, 3), cy(Y0, 1)], [cx(X0, 3), cy(Y0, 2)], [cx(X0, 5), cy(Y0, 2)], [cx(X0, 5), cy(Y0, 3)],
             [cx(X0, 6), cy(Y0, 3)], [cx(X0, 6), cy(Y0, 1)]], dt=10, w=10, color="azul", dur=70),
    L_punto(cx(X0, 1), cy(Y0, 1), dt=8, color="rojo", pulso=False),
    [L_punto(cx(X0, c), cy(Y0, r), dt=d, color="azul", pulso=False) for c, r, d in ((3, 2, 36), (5, 3, 58), (6, 1, 80))],
    L_pildora("Siempre ocupado: da dinero", 960, 1000, dt=40, color="azul", tam=40),
    L_foto("g_repartidor", cx(X0, 2), cy(Y0, 3) + 14, 200, p=1, gris=0.6),
    L_circulo(cx(X0, 2), cy(Y0, 3) - 90, 140, 120, p=1, dt=10),
    L_nota("alguien lo está pagando", 560, 850, a="i", p=2, tam=50)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=1, x=cx(X0, 2) + 60, y=cy(Y0, 3), z=1.55, dur=30)])

abre(13, [(13, 0)], CALLE_N, extra=[
    L_titulo("Durante años, ese alguien *no era Glovo*", 116, 900, a="i", tam=92, color="blanco", sombra=True, fijo=True, marca=0, dtMarca=26, dt=4)])

# ============================================================ 14-21 · parte 2: la hora que no pagaba nadie
capitulo(14, 2, "La hora *que no pagaba nadie*", "2015 – 2025", GAUDI)

LZ((14, "La fundaron"), [(14, "La fundaron"), (14, "Diez años"), (14, "En dos mil veintidós"), (14, "en una operación")], [
    L_traza([[200, 700], [3300, 700]], w=4, color="tinta", dur=50),
    L_punto(500, 700, pulso=False), L_rotulo("2015", 500, 780, tam=64),
    L_archivo(500, 380, w=560, c=0, dt=4),
    L_texto("Óscar Pierre · Sacha Michaud", 500, 590, dt=10),
    L_pildora("6 personas", 500, 880, dt=16, color="azul", tam=44),
    L_punto(2500, 700, p=1, pulso=False), L_rotulo("2025", 2500, 780, p=1, tam=64),
    L_cifra("150.000", 2500, 380, p=1, dt=6, tam=150, color="azul", sale=2), L_texto("comercios", 2500, 480, p=1, dt=10, sale=2),
    L_rotulo("23 países", 2500, 580, p=1, dt=16, tam=60, color="azul", sale=2),
    L_texto("según la propia empresa", 2500, 880, p=1, dt=22, sale=2),
    L_foto("g_tienda", 3060, 640, 280, p=1, dt=12, sale=2),
    L_punto(1900, 700, p=2, pulso=False), L_rotulo("2022", 1900, 780, p=2, tam=64),
    L_pildora("Delivery Hero (Alemania) toma el control", 1900, 890, p=2, dt=6, color="tinta", tam=36),
    L_archivo(1280, 1000, w=440, c=1, p=2, dt=4),
    L_cifra("≈ 2.300 M€", 1900, 1030, p=3, tam=120, color="rojo"), L_texto("valoración de Glovo", 1900, 1120, p=3, dt=8)],
   cam=[dict(x=560, y=560, z=1.0), dict(p=1, x=2600, y=580, z=1.0, dur=42), dict(p=2, x=1880, y=820, z=0.95, dur=34)],
   clips=[GAUDI, (BOLSA, 2)], fuente="Glovo, mayo de 2025 · Bloomberg, 31-12-2021")

abre(15, [(15, 0)], RIDER_B, extra=[
    L_titulo("Desde el principio: *autónomos*", 116, 900, a="i", tam=96, color="blanco", sombra=True, fijo=True, marca=0, dtMarca=24, dt=4)])

LZ(16, [(16, 0), (16, "Si esperaba"), (16, "Se la comía"), (16, "La moto")], [
    L_rotulo("El autónomo cobraba por pedido", 760, 190, tam=56),
    L_foto("g_repartidor", 1620, 580, 360, gris=0.4, dt=6),
    hora(260, 300, 1000, [(0, 15, "azul")]),
    L_pildora("Pedido: cobra", 385, 470, color="azul", tam=34, dt=24),
    L_mancha([[515, 304], [1256, 304], [1256, 386], [515, 386]], p=1, color=ESPERA),
    L_rotulo("0 €", 885, 345, p=1, dt=8, tam=70, color="rojo"),
    L_texto("una hora sin encargos: no la paga nadie", 885, 470, p=1, dt=12),
    L_nota("se la comía él ", 885, 570, p=2, tam=66),
    L_texto("Y además, a su cargo:", 260, 700, a="i", p=3),
    L_foto("g_moto", 420, 1000, 300, p=3, dt=4), L_foto("g_movil", 720, 1000, 110, p=3, dt=10),
    L_pildora("Gasolina", 1000, 920, p=3, dt=16, color="tinta", tam=40),
    L_pildora("Su Seguridad Social", 1400, 920, p=3, dt=22, color="tinta", tam=40)],
   cam=[dict(x=900, y=480, z=1.0), dict(p=3, x=900, y=620, z=1.0, dur=28)])

LZ(17, [(17, 0), (17, "las horas vacías"), (17, "simplemente")], [
    L_archivo(1450, 420, w=700, c=0),
    L_rotulo("Las cuentas de la plataforma", 160, 220, a="i", tam=56),
    L_tabla(160, 300, 2, 3, 420, 110, color="tinta", w=2, dt=4),
    L_texto("Pedidos", 190, 355, a="i", dt=12, color="tinta"), L_texto("cobra comisión", 610, 355, a="i", dt=14),
    L_texto("Repartidor", 190, 465, a="i", dt=18, color="tinta"), L_texto("pagado por pedido", 610, 465, a="i", dt=20),
    L_texto("Horas vacías", 190, 575, a="i", p=1, color="rojo"), L_texto("—", 610, 575, a="i", p=1, dt=6),
    L_traza([[170, 575], [990, 575]], p=2, w=6, color="rojo", dur=14),
    L_nota("no existían", 600, 720, p=2, dt=12, tam=64)],
   cam=[dict(x=900, y=480, z=1.04), dict(p=2, x=960, y=540, z=1.0, dur=26)], clips=[CALC])

LZ(18, [(18, 0), (18, "Es la cifra"), (18, "Pero da una idea")], [
    L_archivo(540, 420, w=760, c=0),
    L_pildora("Just Eat, su rival, en un juicio", 1420, 250, color="tinta", tam=38),
    L_cifra("+645 M€", 1420, 430, tam=170, color="rojo", dt=6),
    L_texto("se habría ahorrado Glovo así", 1420, 550, dt=12),
    L_nota("cifra de un competidor, no de un tribunal ", 960, 800, p=1, tam=58),
    L_traza([[1150, 870], [1600, 870]], p=2, w=5, color="tinta", dur=14),
    L_texto("pero da una idea del tamaño", 1375, 920, p=2, dt=6)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=1, x=960, y=600, z=1.0, dur=26)],
   clips=[JUICIO], fuente="Just Eat en el juicio mercantil, 2025")

LZ(19, [(19, 0), (19, "Analizó"), (19, "que no era"), (19, "Era un trabajador")], [
    L_archivo(1480, 320, w=640, c=0),
    L_recorte("El Supremo: el repartidor de Glovo *no era autónomo*, era trabajador", 790, 600, w=1150, tam=62, marca=2, dtMarca=4, rot=1.1, dt=10,
              cabecera="Problemas Millonarios · Hemeroteca", fecha="sept. 2020", fuente="TS, sentencia 805/2020", lineas=2),
    L_pildora("Trabajador de la empresa", 790, 960, p=3, color="azul", tam=44)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=3, x=900, y=620, z=1.0, dur=26)],
   clips=[TRIBUNAL], fuente="TS, sentencia 805/2020")

LZ(20, [(20, 0), (20, "que da por hecho"), (20, "El Constitucional")], [
    L_archivo(400, 330, w=480, c=0),
    L_traza([[160, 640], [1820, 640]], w=4, color="tinta", dur=30),
    L_punto(400, 640, pulso=False), L_rotulo("2020", 400, 720, tam=56), L_texto("Supremo: trabajador", 400, 790, dt=6),
    L_punto(960, 640, dt=10), L_rotulo("2021", 960, 720, dt=10, tam=56),
    L_titulo("Ley *rider*", 960, 450, dt=12, tam=100, marca=0, dtMarca=30),
    L_texto("repartidores de plataformas: asalariados", 960, 560, p=1),
    L_punto(1550, 640, p=2, pulso=False), L_rotulo("2023", 1550, 720, p=2, tam=56),
    L_pildora("El Constitucional la avala", 1550, 450, p=2, dt=6, color="azul", tam=40)],
   cam=[dict(x=900, y=520, z=1.04), dict(p=2, x=1000, y=540, z=1.0, dur=26)],
   clips=[FACHADA], fuente="TS 805/2020 · Ley 12/2021 · STC 147/2023")

AX = lambda a: 300 + (a - 2021) * 335
LZ(21, [(21, 0), (21, "Glovo siguió"), (21, "Hasta el treinta"), (21, "La Inspección")], [
    L_rotulo("Y aquí viene lo llamativo", 900, 200, tam=60, sale=3),
    L_archivo(1650, 260, w=420, c=0, sale=3),
    L_traza([[220, 700], [1860, 700]], w=4, color="tinta", dur=26),
    [L_rotulo(str(a), AX(a), 760, tam=46, dt=4 + 3 * j) for j, a in enumerate(range(2021, 2026))],
    [L_traza([[AX(a), 685], [AX(a), 715]], w=3, color="tinta", dt=4 + 3 * j) for j, a in enumerate(range(2021, 2026))],
    L_texto("Ley rider", AX(2021.6), 640, color="azul", sale=3),
    L_barra(AX(2021.6), 560, AX(2025.5) - AX(2021.6), p=1, color="rojo", h=64, dur=70, sale=3),
    L_texto("Glovo sigue con autónomos, con otros modelos", 1190, 480, p=1, dt=10, sale=3),
    L_nota("casi 4 años más", 1190, 390, p=1, dt=40, tam=58, sale=3),
    L_punto(AX(2025.5), 700, p=2), L_pildora("Hasta el 30 de junio de 2025", 1580, 860, p=2, dt=6, color="rojo", tam=38),
    L_cifra("≈ 60.000", 960, 1180, p=3, tam=170, color="tinta"),
    L_texto("repartidores a regularizar, según el cálculo de la Inspección", 960, 1300, p=3, dt=10)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=1, x=1050, y=560, z=1.0, dur=26), dict(p=3, x=960, y=1100, z=1.0, dur=30)],
   clips=[RIDER_B], fuente="varios medios · Vozpópuli")

# ============================================================ 22-30 · parte 3: la factura
capitulo(22, 3, "La *factura*", "Actas, multas y un juzgado", FACTURAS)

E = 3.2
LZ(23, [(23, 0), (23, "por más de diez"), (23, "En dos mil veintitrés"), (23, "En total")], [
    L_foto("g_escritura", 400, 500, 440, dt=2),
    L_texto("Actas de la Inspección de Trabajo", 900, 230, a="i", dt=6),
    L_barra(900, 340, 79 * E, color="rojo", etiqueta="2022", valor="≈ 79 M€", h=58, dt=10),
    L_pildora("+10.000 repartidores", 400, 600, p=1, color="tinta", tam=40),
    L_texto("que consideraba falsos autónomos", 400, 670, p=1, dt=8),
    L_barra(900, 480, 57 * E, p=2, color="rojo", etiqueta="2023", valor="≈ 57 M€", h=58),
    L_barra(900, 640, 205 * E, p=3, color="tinta", etiqueta="Total", valor="> 205 M€", h=58),
    L_texto("entre multas y cuotas", 1230, 730, p=3, dt=16)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=3, x=960, y=540, z=0.98, dur=26)],
   fuente="Xataka · Público · Noticias de Navarra")

LZ(24, [(24, 0), (24, "Que quede claro")], [
    L_archivo(560, 420, w=760, c=0),
    L_titulo("Glovo *las recurrió*", 560, 840, tam=84, marca=0, dtMarca=14, dt=4),
    L_tabla(1100, 300, 1, 2, 640, 150, color="tinta", w=3, p=1),
    L_rotulo("Actas recurridas", 1140, 375, a="i", p=1, dt=8, tam=54, color="azul"), bien(1660, 375, p=1, dt=16),
    L_rotulo("Sanciones firmes", 1140, 525, a="i", p=1, dt=18, tam=54, color="gris"), tacha(1660, 525, p=1, dt=26, r=22)],
   cam=[dict(x=900, y=560, z=1.0), dict(p=1, x=1000, y=520, z=1.0, dur=24)], clips=[CARPETAS])

K = 1.2
LZ(25, [(25, 0), (25, "Y la dueña"), (25, "podía ir de")], [
    L_archivo(1500, 220, w=500, c=0),
    L_texto("Lo que está en juego en España", 300, 220, a="i"),
    L_barra(700, 340, 205 * K, color="tinta", etiqueta="Actas 2022-23", valor="205 M€", h=56, tamV=44, dt=4),
    L_barra(700, 480, 450 * K, color="rojo", etiqueta="Seguridad Social", valor="≈ 450 M€", h=56, tamV=44, dt=20),
    L_texto("2025 · lo que le reclamaba", 700 + 225, 545, dt=30),
    L_barra(700, 660, 520 * K, p=1, color="rojo", etiqueta="Riesgo, según su dueña", h=56),
    L_mancha([[700 + 520 * K, 632], [700 + 860 * K, 632], [700 + 860 * K, 688], [700 + 520 * K, 688]], p=2, color="#E8A99E"),
    L_traza([[700 + 860 * K, 610], [700 + 860 * K, 710]], p=2, dt=8, w=4, color="rojo"),
    L_rotulo("de 520 a 860 M€", 1220, 760, p=2, dt=10, tam=60, color="rojo"),
    L_texto("solo en España · Delivery Hero", 1220, 830, p=2, dt=18)],
   cam=[dict(x=1000, y=480, z=1.0), dict(p=1, x=1060, y=560, z=1.0, dur=26)],
   clips=[CUENTA], fuente="Delivery Hero, agosto de 2025 (vía Ara) · Xataka · Público")

LZ(26, [(26, 0), (26, "porque cree"), (26, "Pero escribió")], [
    L_pildora("Dinero apartado para cubrirlo: 0 €", 560, 250, color="tinta", tam=40, dt=4),
    L_nota("«perder no es probable»", 560, 400, p=1, tam=62),
    L_archivo(560, 720, w=620, c=0, dt=8),
    L_recorte("«*Incertidumbre significativa*» sobre la continuidad de Glovo España", 1390, 560, w=880, tam=58, marca=2, dtMarca=24, rot=1.2, p=2,
              cabecera="Problemas Millonarios · Hemeroteca", fecha="ago. 2025", fuente="Delivery Hero, informe semestral 2025", lineas=2)],
   cam=[dict(x=760, y=520, z=1.0), dict(p=2, x=1120, y=560, z=1.0, dur=28)],
   clips=[REUNION], fuente="Delivery Hero, informe semestral 2025")

abre(27, [(27, 0), (27, "En junio")], BRUSELAS, "Bruselas · junio de 2025", "La Comisión Europea multa a Glovo y a Delivery Hero", extra=[
    L_pildora("Por un cártel", 124, 560, a="i", p=1, dt=14, color="rojo", tam=42, fijo=True),
    L_cifra("329 M€", 110, 700, a="i", p=1, tam=180, color="blanco", fijo=True, sombra=True)],
    fuente="Comisión Europea, 2-6-2025")

LZ((27, "Entre otras cosas"), [(27, "Entre otras cosas"), (27, "Fue la primera"), (27, "A Glovo le tocaron")], [
    L_pildora("Glovo", 500, 400, color="azul", tam=56, sale=1),
    L_pildora("Delivery Hero", 1360, 400, color="tinta", tam=56, dt=6, sale=1),
    L_flecha([[640, 370], [1130, 370]], dt=12, w=5, color="tinta", sale=1), L_flecha([[1130, 435], [640, 435]], dt=20, w=5, color="tinta", sale=1),
    L_texto("empleados", 885, 320, dt=14, sale=1),
    [dict(x, sale=1) for x in tacha(885, 402, p=0, dt=36, r=34)],
    L_nota("pacto: no contratarse empleados", 885, 520, dt=44, tam=52, sale=1),
    L_foto("g_empleados", 885, 1000, 480, dt=24, sale=1),
    L_traza([[1980, 420], [2700, 420]], p=1, w=5, color="rojo", dur=20),
    L_punto(1980, 420, p=1, pulso=False), L_punto(2700, 420, p=1, dt=18, pulso=False),
    L_rotulo("2018", 1980, 490, p=1, tam=48), L_rotulo("2022", 2700, 490, p=1, dt=18, tam=48),
    L_pildora("Primer cártel de este tipo sancionado por Bruselas", 2340, 290, p=1, dt=8, color="rojo", tam=34),
    L_texto("329 M€ en total", 2340, 590, p=2),
    L_barra(1980, 700, 223 * 2.4, p=2, color="tinta", h=80),
    L_barra(1980 + 223 * 2.4, 700, 106 * 2.4, p=2, dt=16, color="rojo", h=80),
    L_texto("Delivery Hero ≈ 223 M€", 1980 + 223 * 1.2, 790, p=2, dt=10),
    L_cifra("≈ 106 M€", 1980 + 223 * 2.4 + 53 * 2.4, 900, p=2, dt=22, tam=100, color="rojo", fija=True),
    L_texto("a Glovo", 1980 + 223 * 2.4 + 53 * 2.4, 990, p=2, dt=26, color="rojo")],
   cam=[dict(x=930, y=580, z=1.0), dict(p=1, x=2340, y=500, z=1.0, dur=36), dict(p=2, x=2340, y=640, z=1.0, dur=24)],
   fuente="Comisión Europea, 2-6-2025")

LZ(28, [(28, 0), (28, "Un juzgado"), (28, "En septiembre"), (28, "El juez todavía"), (28, "Él lo niega")], [
    L_rotulo("La causa penal: en qué punto está", 760, 170, tam=56),
    L_archivo(1600, 250, w=420, c=0),
    L_traza([[160, 560], [1820, 560]], w=4, color="tinta", dur=30, dt=6),
    L_punto(540, 560, p=1, pulso=False), L_rotulo("2024", 540, 640, p=1, tam=50),
    L_pildora("Investigado", 540, 470, p=1, dt=4, color="azul", tam=40),
    L_texto("un juzgado de Barcelona investiga", 540, 720, p=1, dt=10),
    L_texto("al fundador por un posible delito", 540, 765, p=1, dt=12),
    L_texto("contra los derechos de los trabajadores", 540, 810, p=1, dt=14),
    L_punto(1000, 560, p=2, pulso=False), L_rotulo("Sept. 2026", 1000, 640, p=2, tam=50),
    L_pildora("La Fiscalía pide juicio", 1000, 470, p=2, dt=4, color="tinta", tam=40),
    L_punto(1580, 560, p=3, color="azul"), L_rotulo("Hoy", 1580, 640, p=3, tam=50, color="azul"),
    L_pildora("El juez no ha decidido", 1580, 470, p=3, dt=4, color="azul", tam=40),
    L_pildora("Él lo niega", 860, 930, p=4, color="tinta", tam=46),
    L_pildora("No hay ninguna condena", 1340, 930, p=4, dt=10, color="azul", tam=46)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=1, x=960, y=560, z=1.0, dur=24), dict(p=4, x=960, y=600, z=1.0, dur=24)],
   clips=[FACHADA], fuente="Noticias de Navarra, 2-7-2024 · Qué!, 5-9-2026")

DIAS = ["L", "M", "X", "J", "V", "S", "D"]
LZ(29, [(29, 0), (29, "Glovo anunció"), (29, "Justo el día"), (29, "Él negó")], [
    L_rotulo("Diciembre de 2024", 960, 200, tam=64),
    L_tabla(260, 300, 7, 1, 200, 200, color="tinta", w=3, dt=4),
    [L_texto(DIAS[j], 360 + 200 * j, 335, dt=10 + 2 * j) for j in range(7)],
    [L_rotulo(str(2 + j), 360 + 200 * j, 430, dt=10 + 2 * j, tam=90, color="gris") for j in range(7)],
    L_circulo(360, 425, 80, 72, p=1, color="azul"), L_rotulo("2", 360, 430, p=1, tam=90, color="azul"),
    L_pildora("Anuncia que contratará a sus repartidores", 260, 600, a="i", p=1, dt=10, color="azul", tam=36),
    L_circulo(560, 425, 80, 72, p=2), L_rotulo("3", 560, 430, p=2, tam=90, color="rojo"),
    L_pildora("Su fundador declara ante la jueza", 460, 700, a="i", p=2, dt=10, color="tinta", tam=36),
    L_archivo(1580, 700, w=480, c=0, p=1, dt=6),
    L_nota("él negó que fuera una estrategia de defensa", 800, 890, p=3, tam=52)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=960, y=580, z=1.0, dur=26)],
   clips=[RIDER_R], fuente="Ara, diciembre de 2024")

LZ(30, [(30, 0), (30, "Su rival"), (30, "Un juzgado mercantil")], [
    L_titulo("No todo le ha salido mal *en los tribunales*", 960, 170, tam=70, marca=0, dtMarca=30),
    L_archivo(500, 560, w=640, c=0, dt=6),
    L_texto("Just Eat le reclamaba", 1350, 340, p=1),
    L_cifra("295 M€", 1350, 470, p=1, dt=4, tam=150, color="tinta"),
    L_texto("por competencia desleal", 1350, 580, p=1, dt=10),
    L_traza([[1100, 480], [1600, 460]], p=2, dt=14, w=8, color="rojo", dur=10),
    L_rotulo("Demanda rechazada", 1350, 720, p=2, tam=72, color="azul"),
    L_texto("Juzgado Mercantil 2 de Barcelona · julio de 2025", 1350, 800, p=2, dt=8)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=2, x=1000, y=560, z=1.0, dur=24)],
   clips=[MAZO], fuente="Juzgado Mercantil 2 de Barcelona, 10-7-2025 (CGPJ)")

# ============================================================ 31-36 · parte 4: la hora vacia llega a las cuentas
capitulo(31, 4, "La hora vacía *pasa factura*", "1 de julio de 2025", CALC)

LZ((31, "Unos catorce"), [(31, "Unos catorce"), (31, "Los primeros"), (31, "Y la hora vacía")], [
    L_foto("g_repartidor", 420, 880, 560, dt=2),
    L_cifra("≈ 14.000", 1250, 320, tam=170, color="azul", dt=6), L_texto("repartidores firman contrato", 1250, 440, dt=12),
    L_pildora("Indefinidos de 30 horas a la semana", 1250, 550, p=1, color="azul", tam=38),
    hora(800, 690, 900, [(0, 24, "tinta"), (24, 60, "rojo", 2, 24)], p=2),
    L_texto("la espera ahora la paga Glovo", 1250, 880, p=2, dt=34, color="rojo")],
   cam=[dict(x=960, y=500, z=1.0), dict(p=2, x=1000, y=580, z=1.0, dur=26)],
   fuente="Vozpópuli · Merca2")

LZ(32, [(32, 0), (32, "Justo la cifra")], [
    L_archivo(520, 400, w=720, c=0),
    L_cifra("2,5", 1350, 340, tam=230, color="azul", dt=6),
    L_texto("pedidos por hora: lo que pasó a pedir el sistema", 1350, 500, dt=14),
    L_texto("según un repartidor a la prensa", 1350, 550, dt=18),
    L_texto("nuestra cuenta de antes: ≈ 5 € por pedido", 1010, 700, p=1),
    hora(560, 740, 900, [(0, 24, "azul"), (24, 48, "azul"), (48, 60, "azul")], p=1, dt=4),
    L_nota("justo donde empieza a salir a cuenta", 1010, 950, p=1, dt=34, tam=54)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=1, x=980, y=620, z=1.0, dur=26)],
   clips=[GPS], fuente="Merca2, 2025 (testimonio) · ejemplo nuestro")

LZ(33, [(33, 0), (33, "Y reconoció"), (33, "que había frenado")], [
    L_archivo(1450, 330, w=640, c=0),
    L_cifra("−100 M€", 600, 320, tam=170, color="rojo", dt=4),
    L_texto("de beneficio operativo en 2025, por el cambio", 600, 450, dt=12),
    L_texto("cálculo de Delivery Hero", 600, 500, dt=16),
    L_titulo("Frenó *a propósito* el crecimiento en España", 960, 760, p=1, tam=72, marca=2, dtMarca=10),
    L_nota("para absorber el golpe", 960, 900, p=2, dt=30, tam=56)],
   cam=[dict(x=960, y=470, z=1.0), dict(p=1, x=960, y=600, z=1.0, dur=26)],
   clips=[REUNION], fuente="Delivery Hero, 2-12-2024 · Delivery Hero, 3T 2025")

LZ(34, [(34, 0), (34, "En marzo"), (34, "Hubo tres"), (34, "Al final")], [
    L_titulo("Cuando cada hora *tiene un coste*", 960, 170, tam=72, marca=0, dtMarca=30),
    L_traza([[200, 600], [1760, 600]], w=4, color="tinta", dur=26, dt=6),
    L_punto(400, 600, p=1, pulso=False), L_rotulo("Marzo 2026", 400, 680, p=1, tam=46),
    L_cifra("750", 400, 380, p=1, dt=4, tam=150, color="tinta"), L_texto("despidos propuestos, como máximo", 400, 490, p=1, dt=10),
    L_punto(960, 600, p=2, pulso=False), L_rotulo("Abril", 960, 680, p=2, tam=46),
    L_pildora("3 días de huelga", 960, 450, p=2, dt=4, color="rojo", tam=40),
    L_punto(1520, 600, p=3), L_rotulo("Mayo", 1520, 680, p=3, tam=46),
    L_cifra("436", 1520, 380, p=3, dt=4, tam=150, color="rojo"), L_texto("despidos acordados", 1520, 490, p=3, dt=10),
    L_archivo(960, 880, w=520, c=0, p=1, dt=10)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=1, x=960, y=560, z=1.0, dur=26)],
   clips=[RIDER_R], fuente="elDiario.es, 11-3-2026 · Deia, 13-5-2026")

abre(35, [(35, 0), (35, "Según la empresa")], PUEBLO, "Más de 60 localidades", "con menos servicio de Glovo desde 2026", extra=[
    L_pildora("Según Glovo: para no tener que cerrarlas", 124, 780, a="i", p=1, color="ama", tinta="tinta", tam=40, fijo=True)],
    fuente="Glovo, marzo de 2026")

TX, TY = 220, 280
LZ(36, [(36, 0), (36, "Justo donde"), (36, "Donde cada")], [
    L_rotulo("Pocos pedidos por hora", 560, 170, tam=56),
    manzanas(TX, TY, 3, 3, falta={(1, 0), (2, 1), (0, 2)}),
    L_traza([[cx(TX, 1), cy(TY, 1)], [cx(TX, 1), cy(TY, 3) + 20]], dt=16, w=10, color="tinta", dur=30),
    L_punto(cx(TX, 1), cy(TY, 1), dt=14, color="rojo", pulso=False),
    L_foto("g_repartidor", cx(TX, 2), cy(TY, 2) + 14, 190, p=1, gris=0.6),
    L_circulo(cx(TX, 2), cy(TY, 2) - 80, 130, 110, p=1, dt=10),
    L_texto("1 pedido en una hora", 1340, 340),
    hora(1000, 390, 680, [(0, 24, "tinta"), (24, 60, ESPERA, 1, 10)], rotulos=False),
    L_texto("esperando", 1475, 435, p=1, dt=24, color="rojo"),
    L_pildora("Cada pedido pierde", 1340, 600, p=2, color="rojo", tam=44),
    L_archivo(1340, 830, w=480, c=0, dt=10)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=1, x=920, y=540, z=1.04, dur=26)],
   clips=[PUEBLO_N])

# ============================================================ 37-40 · parte 5: las cuentas de Europa
capitulo(37, 5, "Casi diez mil millones *en rojo*", "Las cuentas de Europa", BOLSA)

LZ((37, "Glovo no publica"), [(37, "Glovo no publica"), (37, "Pero su dueña")], [
    L_nota("Glovo no publica sus cuentas por países", 760, 170, tam=58),
    L_pildora("Delivery Hero", 760, 320, p=1, color="tinta", tam=56),
    L_traza([[760, 360], [760, 480]], p=1, dt=8, w=4, color="tinta"),
    L_pildora("Europa", 760, 520, p=1, dt=14, color="azul", tam=50),
    L_traza([[760, 560], [760, 640], [500, 640], [500, 700]], p=1, dt=22, w=4, color="tinta"),
    L_traza([[760, 640], [1020, 640], [1020, 700]], p=1, dt=22, w=4, color="tinta"),
    L_pildora("Glovo", 500, 740, p=1, dt=30, color="azul", tam=44),
    L_pildora("otras marcas", 1020, 740, p=1, dt=34, color=GRIS, tam=44),
    L_archivo(1520, 520, w=600, c=0, dt=6)],
   cam=[dict(x=960, y=420, z=1.05), dict(p=1, x=980, y=520, z=1.0, dur=26)],
   clips=[FACTURAS], fuente="Delivery Hero")

LZ(38, [(38, 0), (38, "Y ese negocio")], [
    L_texto("Europa · 2025 · Glovo y otras marcas", 300, 260, a="i"),
    L_barra(300, 400, 1300, color="azul", h=120, dur=40, dt=4),
    L_cifra("≈ 9.700 M€", 950, 400, tam=90, color="blanco", dt=20),
    L_texto("en pedidos de comida y compras", 300, 510, a="i", dt=20),
    L_barra(300, 700, 11, p=1, color="rojo", h=120),
    L_cifra("−79 M€", 360, 700, a="i", p=1, dt=6, tam=130, color="rojo"),
    L_texto("antes de amortizaciones e intereses", 360, 810, a="i", p=1, dt=12),
    L_circulo(306, 700, 46, 92, p=1, dt=16),
    L_nota("a escala", 1100, 930, p=1, dt=30, tam=54),
    L_archivo(1600, 820, w=440, c=0, p=0, dt=10)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=1, x=960, y=600, z=1.0, dur=24)],
   clips=[SUPER], fuente="Delivery Hero, informe anual 2025")

LZ(39, [(39, 0), (39, "Y aun así"), (39, "El grupo entero")], [
    L_rotulo("Casi 10.000 M€ en pedidos", 560, 280, tam=60, color="azul"),
    L_rotulo("y en números rojos", 560, 380, p=1, tam=60, color="rojo"),
    L_archivo(560, 700, w=620, c=0, dt=6),
    L_cifra("> 780 M€", 1360, 560, p=2, tam=160, color="rojo"),
    L_texto("de pérdidas en 2025", 1360, 680, p=2, dt=8),
    L_texto("todo el grupo, todos sus países", 1360, 730, p=2, dt=12)],
   cam=[dict(x=900, y=520, z=1.02), dict(p=2, x=1000, y=560, z=1.0, dur=24)],
   clips=[BOLSA], fuente="Delivery Hero, informe anual 2025")

LZ(40, [(40, 0), (40, "Solo la comida")], [
    L_archivo(560, 440, w=760, c=0),
    L_nota("y el mercado no es pequeño", 1400, 250, tam=56, dt=8),
    L_cifra("> 1.500 M€", 1400, 460, p=1, tam=150, color="azul"),
    L_texto("comida rápida a domicilio en España, 2025", 1400, 580, p=1, dt=10),
    L_texto("según la consultora DBK", 1400, 630, p=1, dt=14)],
   cam=[dict(x=960, y=500, z=1.02), dict(p=1, x=1000, y=540, z=1.0, dur=24)],
   clips=[MONTA], fuente="DBK-Informa, 2026")

# ============================================================ 41-46 · parte 6: por que sigue repartiendo
capitulo(41, 6, "Por qué *sigue repartiendo*", "Cuatro razones", NEON)

CX0, CY0 = 100, 200
RUTA = [[cx(CX0, 1), cy(CY0, 1)], [cx(CX0, 3), cy(CY0, 1)], [cx(CX0, 3), cy(CY0, 2)], [cx(CX0, 5), cy(CY0, 2)], [cx(CX0, 5), cy(CY0, 3)],
        [cx(CX0, 7), cy(CY0, 3)], [cx(CX0, 7), cy(CY0, 4)]]
LZ(42, [(42, 0), (42, "Está en la densidad"), (42, "En una gran ciudad"), (42, "y cada una")], [
    L_pildora("1 · La densidad", 100, 90, a="i", color="ama", tinta="tinta", tam=44, fijo=True),
    manzanas(CX0, CY0, 8, 5),
    L_punto(cx(CX0, 1), cy(CY0, 1), dt=10, color="rojo", pulso=False),
    [L_punto(cx(CX0, c), cy(CY0, r), p=1, dt=4 * j, color="ama", pulso=False, r=16)
     for j, (c, r) in enumerate(((2, 2), (4, 1), (6, 2), (3, 3), (6, 4), (2, 4), (7, 1), (4, 3), (5, 4)))],
    L_traza(RUTA, p=2, w=10, color="azul", dur=100),
    [L_punto(x, y, p=2, dt=d, color="azul", r=18) for (x, y), d in zip((RUTA[2], RUTA[4], RUTA[6]), (30, 64, 96))],
    [L_rotulo("+ €", x + 60, y - 50, p=3, dt=6 * j, tam=64, color="azul") for j, (x, y) in enumerate((RUTA[2], RUTA[4], RUTA[6]))],
    L_pildora("Entrega tras entrega: cada una sale a cuenta", 960, 1000, p=3, dt=10, color="azul", tam=38, fijo=True),
    L_archivo(1680, 300, w=400, c=0, fijo=True, dt=10)],
   cam=[dict(x=1050, y=680, z=0.92), dict(p=2, x=700, y=480, z=1.25, dur=30), dict(p=2, dt=40, x=1250, y=640, z=1.25, dur=40),
        dict(p=2, dt=82, x=1250, y=700, z=1.0, dur=36)],
   clips=[CIUDAD_N])

LZ((42, "Por eso se retira"), [(42, "Por eso se retira"), (42, "Por eso cobra"), (42, "cuando el pedido")], [
    L_tabla(360, 330, 2, 1, 600, 330, color="tinta", w=3),
    L_pildora("Pueblos", 660, 260, color="tinta", tam=44), L_pildora("Ciudades", 1260, 260, color="azul", tam=44, dt=6),
    L_archivo(660, 495, w=480, c=0, dt=6), L_archivo(1260, 495, w=480, c=1, dt=12),
    L_rotulo("Se retira", 660, 730, dt=16, tam=56, color="rojo"), L_rotulo("Se queda", 1260, 730, dt=22, tam=56, color="azul"),
    L_rotulo("Y cobra más cuando…", 960, 880, p=1, tam=60),
    L_pildora("Llueve", 600, 1000, p=1, dt=10, color="azul", tam=44),
    L_archivo(1600, 1000, w=420, c=2, p=1, dt=4),
    L_pildora("El pedido es pequeño", 1050, 1000, p=2, color="azul", tam=44)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=1, x=960, y=740, z=1.0, dur=26)],
   clips=[PUEBLO_N, (NEON, 1), (LLUVIA, 2)])

LZ((42, "Y por eso le interesa"), [(42, "Y por eso le interesa"), (42, "que en su web"), (42, "un cliente que")], [
    L_archivo(520, 420, w=700, c=0),
    L_rotulo("Glovo Prime", 1350, 250, tam=70, color="azul", dt=6),
    L_texto("su plan mensual", 1350, 320, dt=12),
    L_cifra("4,99 €", 1350, 450, p=1, tam=160, color="tinta", fija=True), L_texto("al mes, según su web", 1350, 560, p=1, dt=8),
    hora(560, 740, 900, [(0, 24, "tinta"), (24, 48, "azul", 2, 30), (48, 60, "azul", 2, 46)], p=2),
    L_nota("quien pide más a menudo llena las horas vacías", 1010, 960, p=2, dt=20, tam=50)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=980, y=620, z=1.0, dur=26)],
   clips=[MOVIL], fuente="Glovo (web)")

LZ(43, [(43, 0), (43, "Según datos")], [
    L_pildora("2 · La mitad del mercado", 100, 90, a="i", color="ama", tinta="tinta", tam=44, fijo=True),
    L_texto("Reparto a domicilio en España · según datos citados en un juicio", 960, 370, p=1),
    L_barra(260, 500, 753, color="azul", h=120, dur=30, dt=6),
    L_rotulo("≈ 54 %", 636, 500, tam=70, color="blanco", dt=30), L_texto("Glovo", 636, 610, dt=30),
    L_barra(1013, 500, 399, p=1, color="tinta", h=120, dur=22, dt=8),
    L_rotulo("28,5 %", 1212, 500, p=1, dt=30, tam=60, color="blanco"), L_texto("Uber Eats", 1212, 610, p=1, dt=30),
    L_mancha([[1412, 440], [1660, 440], [1660, 560], [1412, 560]], p=1, dt=36, color=GRIS), L_texto("resto", 1536, 610, p=1, dt=40),
    L_archivo(960, 860, w=500, c=0, dt=10)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=1, x=960, y=600, z=1.0, dur=24)],
   clips=[ROT], fuente="datos citados en el juicio mercantil, 2025")

LZ(44, [(44, 0), (44, "Abrió almacenes"), (44, "Según la empresa")], [
    L_pildora("3 · No solo hamburguesas", 100, 90, a="i", color="ama", tinta="tinta", tam=44, fijo=True),
    L_foto("g_cesta", 1400, 560, 440, dt=4),
    L_archivo(560, 420, w=760, c=0, p=1),
    L_pildora("«Dark stores»: almacenes sin clientes", 560, 720, p=1, dt=10, color="azul", tam=38),
    L_cifra("> 1.000 M€", 1400, 700, p=2, tam=130, color="azul"),
    L_texto("al año en súper a domicilio, según la empresa", 1400, 800, p=2, dt=10)],
   cam=[dict(x=1150, y=520, z=1.05), dict(p=1, x=960, y=540, z=1.0, dur=26)],
   clips=[PALETS], fuente="Glovo, mayo de 2025")

CIERRES = {"Bilbao": (-2.93, 43.26), "Granada": (-3.6, 37.18), "Alicante": (-0.48, 38.35)}
LZ((44, "Aunque algunas"), [(44, "Aunque algunas"), (44, "en dos mil veinticuatro")], [
    L_mapa_espana(),
    [L_punto(*geo(*v), dt=20 + 6 * j, color="tinta", pulso=False) for j, v in enumerate(CIERRES.values())],
    [L_rotulo(k, geo(*v)[0] + 50, geo(*v)[1], a="i", dt=24 + 6 * j, tam=50) for j, (k, v) in enumerate(CIERRES.items())],
    [tacha(*geo(*v), p=1, dt=8 + 10 * j) for j, v in enumerate(CIERRES.values())],
    L_pildora("2024: cierra seis", 1860, 250, a="d", p=1, color="rojo", tam=44, fijo=True),
    L_texto("en capitales como estas", 1860, 330, a="d", p=1, dt=10, fijo=True),
    L_archivo(1640, 820, w=440, c=0, fijo=True, dt=10)],
   cam=[dict(x=1000, y=560, z=0.82), dict(p=1, x=1040, y=560, z=0.86, dur=30)],
   clips=[TAPIADO], fuente="Alimarket, enero de 2024")

LZ(45, [(45, 0), (45, "En julio"), (46, 0), (46, "Así que el plan"), (46, "La operación")], [
    L_pildora("4 · Alguien cree que vale mucho", 100, 90, a="i", color="ama", tinta="tinta", tam=44, fijo=True),
    L_pildora("Delivery Hero", 960, 400, color="tinta", tam=56, dt=4),
    L_traza([[960, 440], [960, 600]], dt=12, w=4, color="tinta"),
    L_pildora("Glovo", 960, 640, dt=18, color="azul", tam=50),
    L_archivo(1560, 400, w=500, c=0, dt=8),
    L_pildora("Uber", 300, 400, p=1, color="rojo", tam=56),
    L_flecha([[400, 400], [700, 400]], p=1, dt=8, w=5, color="rojo"),
    L_cifra("≈ 13.000 M€", 550, 485, p=1, dt=14, tam=70, color="rojo", fija=True),
    L_texto("oferta, julio de 2026", 550, 560, p=1, dt=18),
    L_traza([[960, 680], [960, 790]], p=2, w=4, color="tinta"),
    L_pildora("Glovo España", 960, 830, p=2, dt=8, color="azul", tam=46),
    L_nota("Uber no puede quedarse con Glovo España", 960, 950, p=2, dt=20, tam=50),
    L_traza([[700, 770], [1220, 890]], p=2, dt=60, w=6, color="rojo", dur=10),
    L_flecha([[1140, 830], [1440, 830]], p=3, w=5, color="tinta"),
    L_cifra("≈ 1.400 M€", 1300, 730, p=3, dt=10, tam=70, color="azul", fija=True),
    L_pildora("Un fondo de EE. UU.", 1640, 830, p=3, dt=16, color="tinta", tam=44),
    L_pildora("Sin cerrar todavía", 1640, 950, p=4, color="ama", tinta="tinta", tam=40)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=1, x=860, y=480, z=1.0, dur=24), dict(p=2, x=1080, y=680, z=1.0, dur=28)],
   clips=[RASCA], fuente="Merca2, 18-7-2026 · Ara, 2026")

# ============================================================ 47-50 · cierre
LZ(47, [(47, 0), (47, "La empresa que nació"), (47, "que ha repartido"), (47, "y que pierde"), (47, "está a punto")], [
    L_nota("piénsalo", 960, 160, tam=70),
    L_archivo(360, 400, w=520, c=0, p=1),
    L_rotulo("2015 · 6 personas", 360, 630, p=1, dt=8, tam=50),
    L_cifra("1.000 M", 960, 400, p=2, tam=130, color="azul", fija=True), L_texto("de pedidos repartidos", 960, 500, p=2, dt=6),
    L_rotulo("Pierde dinero", 1560, 380, p=3, tam=64, color="rojo"), L_texto("en muchos de ellos", 1560, 460, p=3, dt=6),
    L_traza([[160, 720], [1760, 720]], p=4, w=4, color="tinta", dur=20),
    L_texto("a punto de cambiar de dueño por", 960, 800, p=4, dt=8),
    L_cifra("≈ 1.400 M€", 960, 920, p=4, dt=14, tam=150, color="rojo", fija=True)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=4, x=960, y=640, z=1.0, dur=26)],
   clips=[GAUDI], fuente="Glovo · Merca2, 2026")

abre(48, [(48, 0), (48, "Gente que")], MOSTRADOR, extra=[
    L_titulo("El problema nunca fue *la demanda*", 116, 900, a="i", tam=92, color="blanco", sombra=True, fijo=True, marca=0, dtMarca=24, dt=4),
    L_texto("Gente que quiere la cena en casa hay de sobra", 124, 994, a="i", color="blanco", sombra=True, fijo=True, p=1)])

LZ(49, [(49, 0), (49, "Durante años"), (49, "Ahora la paga"), (49, "Y eso explica")], [
    L_titulo("El problema es *la hora vacía*", 960, 170, tam=80, marca=0, dtMarca=20),
    L_foto("g_reloj", 230, 420, 150, dt=6),
    hora(460, 300, 1000, [(0, 20, "tinta")], h=100),
    L_texto("la hora vacía", 1127, 350, dt=30, color="rojo", sale=2),
    L_pildora("Antes: la pagaba el repartidor", 960, 520, p=1, color="tinta", tam=40),
    L_traza([[640, 520], [1280, 520]], p=2, w=7, color="rojo", dur=12),
    L_pildora("Ahora: la paga la empresa", 960, 630, p=2, dt=10, color="rojo", tam=40),
    L_mancha([[797, 304], [1456, 304], [1456, 396], [797, 396]], p=2, dt=20, color="rojo", op=0.85),
    L_texto("ahora la paga la empresa", 1127, 350, p=2, dt=30, color="blanco"),
    L_rotulo("Menos Glovo en tu pueblo", 560, 820, p=3, tam=52, color="rojo"),
    L_rotulo("Más en tu ciudad", 1360, 820, p=3, dt=20, tam=52, color="azul")],
   cam=[dict(x=960, y=480, z=1.0), dict(p=3, x=960, y=560, z=1.0, dur=24)])

abre(50, [(50, 0), (50, "No solo"), (50, "Sino en quién")], RIDER_B, extra=[
    L_rotulo("Piensa en la persona de la mochila", 120, 740, a="i", tam=72, color="blanco", fijo=True, sombra=True, dt=6, sale=2),
    L_texto("No solo en lo que le pagan por llevarte la cena", 124, 820, a="i", color="blanco", fijo=True, sombra=True, p=1, sale=2),
    L_titulo("¿Quién paga *el rato que espera*?", 116, 900, a="i", tam=100, color="blanco", sombra=True, fijo=True, p=2, marca=2, dtMarca=30)],
    clips=[(CALLE_N, 2)])

if __name__ == "__main__":
    G.escribe("GLOVO")
