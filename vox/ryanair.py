"""Guion tecnico de «Por que Ryanair puede venderte un vuelo a 10 € y aun asi ganar dinero» — estilo «aeropuerto».

    python ryanair.py            -> vox/ryanair.spec.json

Por PARRAFOS de RYANAIR/locucion.txt. Fuentes: config/investigacion_ryanair.md.
Estilo (vox/estilos12.py): Poppins, flip, whip vertical y zoom, rejilla de pista, panel de salidas split-flap como
pieza propia, tarjeta de embarque (tique), metraje real de aeropuerto en casi todos los planos.
"""
from planos import *
from estilos12 import estilo

MARCA = {"nombre": "RYANAIR", "color": "#073590", "claro": "#E8EEFA", "oscuro": "#03163D", "acento": "#F1C933"}
G = Guion("ryanair", MARCA, medios=["parallax2/proyecto/stock_aerolinea", "parallax2/proyecto/stock_aeropuerto"], estilo=estilo("ryanair"))
P = por_parrafos(G, "RYANAIR")

DESP, ATER, PISTA, CABINA, VUELO = "airplane_taking_off_sunset", "airplane_landing_runway", "airport_runway_aerial", "airplane_cabin_passengers_seated", "airplane_wing_above_clouds"
APRON, TERM, MALETA, EMB, TORRE = "jet_engine_turbine_54", "airport_terminal_interior", "hand_luggage_cabin_bag", "boarding_gate_passengers", "air_traffic_control_tower"
CREW, FUEL_, REF, COM, CORTE = "ground_crew_working_aircraft_tarmac", "oil_refinery_fuel_storage", "oil_refinery_fuel_storage", "brussels_european_commission", "courthouse_columns"
PEQ, PRENSA, BOLSA, CALC, VACIO = "small_regional_airport_terminal", "press_conference_microphones", "stock_exchange_trading", "calculator_spreadsheet", "airport_runway_aerial"
AM, ROJO, VERDE = "#F1C933", "#FF5A4D", "#2BE38A"
SALIDAS = [dict(c=["FR 0010", "DUBLIN", "10 EUR"]), dict(c=["FR 2231", "MALAGA", "51 EUR"]), dict(c=["FR 4410", "ROMA", "89 EUR"]), dict(c=["FR 7702", "PALMA", "24 EUR"])]

# =============================================================== GANCHO (denso: planos de 3-5 s, objetos que viajan)
VUELA = lambda p=0, y=260, w=900, dur=70: im("g_avion", 2300, y, w, p=p, de="nada", mueve=dict(p=p, x=-500, y=y - 120, dur=dur), quieto=True)
P(0, [(0, 0), (0, "en Londres")], [VUELA(dur=90), hoja(2016), tit("Londres, *noviembre*", 330, 160, a="i", tam=96),
                                   chip("El jefe de Ryanair", 760, 470, p=1, color="azul", tam=60), im("g_maleta", 1550, 1060, 300, p=1, de="der")], fuente="IBTimes, 22-11-2016", clips=[PRENSA])
P((0, "En los próximos"), [(0, "En los próximos"), (0, "serán gratis")], [
    ticket(560, 200, [dict(t="Vuelo Dublín", v=["0,00 €"]), dict(t="Tasas", v=["0,00 €"], dt=8)], titulo="BOARDING PASS", w=800, tam=48, rot=-2),
    sello("GRATIS", 1500, 420, p=1, tam=120, color=VERDE), cita("«En cinco a diez años, los billetes serán gratis»", 300, 840, 1300, p=0, dt=10, tam=54)], fuente="IBTimes, 22-11-2016", clips=[CABINA])
P(1, [(1, 0), (1, "En dos mil doce"), (1, "y aseguró")], [hoja(2012), tit("No era *la primera vez*", y=300, tam=92, sale=1), detras("DE PIE", 960, 470, p=1, tam=330, color=AM), chip("Cabina de pie: 1 €", 960, 760, p=1, dt=8, color="ambar", tam=70),
                                                       chip("Sentados: 25 €", 1400, 880, p=2, color="humo", tam=50)], fuente="RTÉ 2012, vía LADbible", clips=[CABINA])
P((1, "Años antes"), [(1, "Años antes"), (1, "Su propio"), (1, "Son publicidad")], [
    detras("WC", 1380, 470, tam=340, color=AM, sale=1), chip("¿Pagar por usar el baño?", 1380, 720, dt=6, color="rojo", tam=52, sale=1),
    im("g_monedas", 1720, -150, 200, de="nada", mueve=dict(p=0, dt=10, x=1720, y=1060, dur=26), quieto=True, sale=1),
    nota("«se las inventa sobre la marcha», su portavoz", 860, 600, p=1, tam=72), sello("PUBLICIDAD GRATIS", 960, 840, p=2, tam=90, color=AM)], fuente="NBC · Irish Times", clips=[TERM])
P(2, [(2, 0), (2, "El plazo")], [hoja(2026), panel(420, 330, [dict(c=["PROMESA", "GRATIS"]), dict(c=["PLAZO", "VENCIDO"], p=1)], cab=["", "ESTADO"], anchos=[420, 420], tam=72, color="#FF6A5C")],
  fuente="", clips=[VACIO])
P((2, "Volar no"), [(2, "Volar no"), (2, "Pero todavía")], [VUELA(p=1, y=320, w=760, dur=50), sello("NO ES GRATIS", 600, 300, tam=90, color=ROJO),
                                                           panel(380, 520, [dict(c=["FR 0010", "DUBLIN", "10 EUR"], p=1)], cab=["VUELO", "DESTINO", "PRECIO"], anchos=[260, 420, 260], tam=62)], clips=[TERM])
P(3, [(3, 0), (3, "dos mil doscientos")], [im("g_fajos", 1500, 1100, 560, de="aba"), im("g_monedas", 360, 1100, 260, p=1, de="aba"),
                                          dato("2.260 M€", 900, 420, "de beneficio en su último año", p=1, tam=250, color="ambar")], fuente="Ryanair, 18-5-2026", clips=[DESP])
P((3, "Un cuarenta"), [(3, "Un cuarenta")], [col("1.610", 640, 920, 380, "año anterior (M€)", color="humo", w=320, tam=96), col("2.260", 1180, 920, 460, "último año (M€)", dt=10, color="ambar", w=320, tam=96),
                                             sello("+40 %", 1560, 400, dt=24, tam=110, color=VERDE)], fuente="Ryanair, 18-5-2026", clips=[BOLSA])
P(4, [(4, 0), (4, "diez euros")], [VUELA(y=900, w=700, dur=60), tit("¿Cómo se gana tanto *a 10 €*?", y=200, tam=100), dato("10 €", 960, 560, p=1, tam=300, color="ambar")], clips=[VUELO])
P((4, "La respuesta"), [(4, "La respuesta"), (4, "nunca fue")], [
    ticket(560, 220, [dict(t="Billete", v=["10 €"])], titulo="BOARDING PASS", w=800, tam=56, rot=-2), sello("NO ES EL PRODUCTO", 1300, 640, p=1, tam=90, color=ROJO),
    im("g_maleta", 1600, 1060, 320, p=1, de="der")], clips=[EMB], trans=True)

# =============================================================== 1
G.cap(5, 1, "La cuenta *del avión*", "Billete y todo lo demás", clips=[APRON], el="g_avion", ew=1000, ex=1360, ey=820, nx=1320)
P((5, "Entre abril"), [(5, "Entre abril"), (5, "doscientos ocho")], [rejilla(200, 25, 260, 300, s=56, color="blanco", ritmo=0.03), dato("208 M", 1560, 420, "pasajeros en un año", p=1, tam=200, color="ambar")],
  fuente="Ryanair, ejercicio 2026", clips=[TERM])
P((5, "Ninguna"), [(5, "Ninguna"), (5, "Fue la primera")], [VUELA(y=300, w=820, dur=55), sello("Nadie en la UE mueve más", 960, 560, tam=80, color=AM),
                                                           chip("La primera en pasar de 200 millones", 960, 780, p=1, color="azul", tam=56)], fuente="Ryanair, 19-5-2025", clips=[APRON])
P(6, [(6, 0), (6, "cincuenta y un")], [panel(300, 260, SALIDAS, cab=["VUELO", "DESTINO", "PRECIO"], anchos=[240, 380, 240], tam=50), dato("≈ 51 €", 1480, 420, "billete medio", p=1, tam=190, color="ambar")],
  fuente="Ryanair, informe anual 2026", clips=[TERM])
P((6, "Ese billete"), [(6, "Ese billete"), (6, "Es el anzuelo")], [ticket(500, 260, [dict(t="Dublín", v=["10 €"])], titulo="OFERTA", w=700, tam=60, rot=3), nota("la excepción, no la regla", 1400, 300, tam=70),
                                                                   detras("ANZUELO", 1300, 700, p=1, tam=200, color=AM)], clips=[EMB])
P((6, "Y el precio medio"), [(6, "Y el precio medio"), (6, "y luego volvió")], [
    serie(300, 820, 1300, 460, [dict(v=[50, 46, 51], color="ambar", t="≈ 51 €")], ejes=["año -2", "−7 %", "+10 %"], minimo=40, maximo=55, dur=40),
    chip("−7 %", 900, 300, color="rojo", tam=60), chip("+10 %", 1400, 260, p=1, color="verde", tam=60)], fuente="Ryanair, 2025 y 2026", clips=[BOLSA])
P(7, [(7, 0), (7, "La maleta"), (7, "el asiento"), (7, "la prioridad"), (7, "el seguro"), (7, "el coche")], [
    tit("Y después, *todo lo demás*", y=160, tam=96), im("g_maleta", 420, 1040, 380, p=1, de="izq"),
    chip("Asiento", 980, 420, p=2, color="azul", tam=58), chip("Prioridad", 1330, 520, p=3, color="azul", tam=58), chip("Seguro", 1050, 640, p=4, color="azul", tam=58),
    chip("Coche", 1450, 760, p=5, color="azul", tam=58)], clips=[MALETA])
P((7, "Todo eso"), [(7, "Todo eso"), (7, "sumó casi")], [chip("Ingresos auxiliares", 960, 280, color="humo", tam=60), im("g_fajos", 960, 1100, 640, p=1, de="aba"),
                                                       dato("4.990 M€", 960, 560, "en extras", p=1, tam=230, color="ambar")], fuente="Ryanair, 18-5-2026", clips=[CABINA])
P(8, [(8, 0), (8, "Casi uno")], [dato("≈ 24 €", 960, 340, "de extras por pasajero", tam=230, color="ambar"), im("g_maleta", 1650, 1060, 280, de="der"),
                                 reparto(260, 640, 1400, [dict(v=68, t="Billetes", color="azul"), dict(v=32, t="1 de cada 3 €: extras", color="ambar")], p=1)], fuente="cálculo nuestro sobre Ryanair FY26", clips=[EMB])
# ---- clips limpios (comprobados a ojo: sin colores de otras aerolineas)
COCKPIT, MOTOR, RELOJ, CINTA, BODEGA = "pilot_cockpit_controls_flying", "jet_engine_spinning_airplane_close", "clock_ticking_close_up_87", "suitcase_luggage_conveyor", "suitcases_loading_aircraft_tarmac"
PANTALLAS, JUEZ, MONEDAS, BILLETES, VALVULA = "flight_information_display_screen", "legal_desk_gavel_scales", "coins_falling_slow_motion", "counting_euro_banknotes_hands_close", "fuel_gauge_industrial_pipes"
GALICIA, PASILLO, GLOBO, CABVACIA, BANDERAS = "galicia_coast_atlantic_spain", "empty_airplane_cabin_rows_seats", "world_map_routes_travel", "airplane_cabin_empty_seats_from_rear", "european_union_flags_building"
VUELA_D = lambda p=0, y=260, w=900, dur=70, dt=0: im("g_avion", -500, y, w, p=p, dt=dt, de="nada", mueve=dict(p=p, dt=dt, x=2400, y=y - 120, dur=dur), quieto=True)
CAE = lambda src, x, y, w, p=0, dt=0, dur=22: im(src, x, -350, w, p=p, dt=dt, de="nada", mueve=dict(p=p, dt=dt, x=x, y=y, dur=dur))
ENTRA = lambda src, x, y, w, p=0, dt=0, dur=26, desde=2300: im(src, desde, y, w, p=p, dt=dt, de="nada", mueve=dict(p=p, dt=dt, x=x, y=y, dur=dur))

G.neutros = [DESP, CABINA, TERM, MOTOR, CABVACIA, PASILLO, PANTALLAS, BODEGA, CINTA, PISTA, VUELO]

# --- 9: la cuenta de un avion
P(9, [(9, 0), (9, 1), (9, 2)], [tit("La cuenta *de un avión*", y=160, tam=92), VUELA_D(y=330, w=820, dur=55),
                                dato("197", 560, 640, "asientos", p=1, tam=230, color="blanco"), dato("94 %", 1360, 640, "van ocupados", p=2, tam=230, color="ambar")],
  fuente="Ryanair, informe anual 2026", clips=[CABVACIA])
P((9, 3), [(9, 3), (9, 4)], [calendario(150, 300, [1] * 94 + [-1] * 6, cols=20, s=40, g=7, color=AM, ritmo=0.12),
                             ticket(1120, 230, [dict(t="Billete", v=["51 €"]), dict(t="Extras", v=["24 €"], dt=10)], total=dict(t="Por cabeza", v=["75 €"], p=1), w=640, tam=44, titulo="BOARDING PASS", rot=2)],
  fuente="Ryanair FY26 · cuenta nuestra", clips=[CABINA])
# --- 10: margen
P(10, [(10, 0)], [col("75 €", 700, 940, 560, "Ingreso por pasajero", color="ambar", w=340, tam=100), col("≈ 63 €", 1220, 940, 470, "Coste por pasajero", dt=10, color="humo", w=340, tam=100)],
  fuente="cuenta nuestra con sus resultados", clips=[CALC])
P((10, 1), [(10, 1), (10, 2)], [dato("≈ 12 €", 960, 380, "de margen por persona", tam=260, color="ambar"), sello("× 208 millones", 960, 760, p=1, tam=110, color=VERDE),
                                CAE("g_monedas", 300, 1080, 300, p=1, dt=6), CAE("g_fajos", 1640, 1100, 420, p=1, dt=14)], fuente="cuenta nuestra con sus resultados", clips=[MONEDAS])
# --- 11: el de al lado pago 90
P(11, [(11, 0), (11, 1)], [calendario(260, 300, [0.15, 1, 1, 0.6, 1, 1], cols=6, s=190, g=30, color=AM, etiquetas=["10 €", "90 €", "", "", "", ""]),
                           nota("el de al lado pagó 90", 760, 640, dt=24, tam=76), ENTRA("g_maleta", 1500, 1040, 380, p=1), chip("+40 €", 1500, 560, p=1, dt=18, color="ambar", tam=70)],
  clips=[PASILLO])
# --- 12: lo que viaja gratis / la maleta / la puerta
P(12, [(12, 0), (12, "que tiene que caber")], [
    im("g_bolso", 640, 900, 440, mueve=dict(p=1, x=640, y=1120, w=360, dur=30)), detras("40 × 30 × 20", 1260, 420, tam=150, color=AM), eti("centímetros", 1260, 540, tam=34),
    sello("GRATIS", 1260, 720, dt=10, tam=110, color=VERDE), chip("…debajo del asiento", 640, 300, p=1, color="humo", tam=52)], fuente="Ryanair, condiciones de equipaje", clips=[CABVACIA])
P((12, 1), [(12, 1), (12, "que según las guías")], [ENTRA("g_maleta", 560, 1060, 520), chip("Maleta de cabina · 10 kg", 560, 330, dt=10, color="azul", tam=54),
                                                    panel(1000, 380, [dict(c=["PRIORIDAD", "≈ 6 €"], p=1), dict(c=["", "+30 €"], p=1, dt=8)], cab=["", "SEGÚN RUTA Y DÍA"], anchos=[360, 400], tam=64)],
  fuente="guías de viaje 2026", clips=[TERM])
P((12, 2), [(12, 2), (12, "te cobran")], [tit("En la puerta…", y=150, tam=96), im("g_maleta", 960, 1060, 460, de="aba", grisEn=1), sello("MUCHO MÁS", 960, 560, p=1, tam=150, color=ROJO),
                                         CAE("g_monedas", 520, 1060, 240, p=1, dt=8), CAE("g_monedas", 1400, 1060, 240, p=1, dt=14)], clips=[EMB])
# --- 13
P(13, [(13, 0), (13, 1)], [detras("PRODUCTO ESTRELLA", 960, 400, tam=170, color=AM), CAE("g_maleta", 960, 1040, 460, dt=6), tit("…y en España, *una batalla*", y=880, p=1, tam=76)],
  clips=[CINTA], trans=True)

# =============================================================== 2
G.cap(14, 2, "La batalla *de la maleta*", "Consumo, tribunales y Bruselas", clips=[JUEZ], el="g_maleta", ew=420, ex=1500, ey=1000, nx=1330)
P((14, 1), [(14, 1)], [hoja(2024), dato("179 M€", 560, 380, "a cinco aerolíneas", tam=170, color="blanco"), dato("107.775.777 €", 1300, 600, "a Ryanair", dt=14, tam=130, color="rojo"),
                       CAE("g_mazo", 1580, 1060, 420, dt=4, dur=16)], fuente="Ministerio de Consumo, 22-11-2024", clips=[JUEZ])
P((14, 2), [(14, 2)], [im("g_maleta", 620, 1060, 460), sello("MOTIVO", 1300, 330, tam=80, color=AM), chip("Cobrar el equipaje de mano", 1300, 560, dt=10, color="rojo", tam=62)],
  fuente="Ministerio de Consumo, 22-11-2024", clips=[CINTA])
# --- 15
P(15, [(15, 0), (15, 1), (15, "loco comunista")], [im("g_escritura", 1460, 1060, 520), sello("RECURRIDA", 640, 320, tam=120, color=AM),
                                                     cita("«Loco comunista»", 240, 520, 1000, p=2, tam=120), eti("O'Leary, sobre el ministro Bustinduy", 244, 880, p=1, a="i", tam=32)],
  fuente="El Debate, 29-1-2025", clips=[PRENSA])
# --- 16
P(16, [(16, 0), (16, "de forma cautelar"), (16, "a cambio")], [hoja(2025), chip("TSJ de Madrid", 640, 300, color="azul", tam=64), CAE("g_mazo", 640, 1060, 520, dt=6, dur=16),
                                                              sello("MULTA SUSPENDIDA", 1320, 470, p=1, tam=68, color=AM), dato("≈ 110 M€", 1300, 720, "de aval", p=2, tam=150, color="ambar")],
  fuente="Legal Today, 26-6-2025", clips=[JUEZ])
P((16, 1), [(16, 1)], [VUELA(y=300, w=760, dur=60), nota("mientras tanto…", 640, 520, tam=96), ENTRA("g_maleta", 1300, 1040, 420, dt=10), sello("SE SIGUE COBRANDO", 1300, 560, dt=26, tam=70, color=ROJO)],
  clips=[BODEGA])
# --- 17: Bruselas
P(17, [(17, 0), (17, 1)], [hoja(2025), tit("Algo *inesperado*", y=150, tam=100), chip("Comisión Europea", 960, 440, p=1, color="azul", tam=72),
                           sello("Procedimiento contra ESPAÑA", 960, 680, p=1, dt=14, tam=80, color=AM)], fuente="Economist & Jurist, octubre de 2025", clips=[COM])
P((17, 2), [(17, 2), (17, "que garantiza")], [im("g_balanza", 560, 1060, 520), chip("Ley española", 1320, 330, color="rojo", tam=60), flecha(1320, 400, 1320, 560, dt=10),
                                              chip("va más allá del Derecho europeo", 1320, 640, dt=14, color="humo", tam=52), nota("las aerolíneas fijan sus precios", 1320, 840, p=1, tam=66)],
  fuente="Comisión Europea, vía Ara", clips=[BANDERAS])
P((17, 3), [(17, 3)], [chip("Bustinduy, ministro de Consumo", 960, 300, color="humo", tam=56), cita("«Bruselas hace suyos los argumentos de Ryanair»", 260, 480, 1400, dt=10, tam=70)],
  fuente="Ara, octubre de 2025", clips=[PRENSA])
# --- 18
P(18, [(18, 0), (18, 1)], [tit("Sentencia de fondo: *todavía no*", y=160, tam=92), panel(560, 380, [dict(c=["SENTENCIA", "PENDIENTE"]), dict(c=["MALETA", "SE COBRA"], p=1)], cab=["", "ESTADO"], anchos=[400, 400], tam=66, color="#FF6A5C")],
  clips=[PANTALLAS])
P((18, 2), [(18, 2)], [im("g_clientes", 560, 1060, 560), chip("Pasajeros que reclamaron", 1320, 360, color="humo", tam=54), sello("DEVUELTO", 1320, 600, dt=16, tam=110, color=VERDE),
                       CAE("g_monedas", 1320, 1040, 260, dt=26)], fuente="Audiencia Provincial de Madrid, vía Economist & Jurist", clips=[TERM])
# --- 19: Italia
P(19, [(19, 0), (19, 1)], [tit("Otro frente: *Italia*", y=160, tam=96), dato("256 M€", 960, 520, "multa de la autoridad de competencia", p=1, tam=230, color="blanco"),
                           sello("También recurrida", 960, 820, p=1, dt=24, tam=64, color=AM), CAE("g_mazo", 1640, 1060, 380, p=1, dt=4, dur=16)], fuente="Ryanair, 18-5-2026", clips=[JUEZ], trans=True)

# =============================================================== 3
G.cap(20, 3, "Gastar *menos que nadie*", "Tres piezas", clips=[MOTOR], el="g_avion", ew=1000, ex=1360, ey=820, nx=1320)
P(21, [(21, 0)], [tit("Coste por pasajero, *sin combustible*", y=150, tam=68), dato("≈ 34 €", 960, 560, "Ryanair", tam=300, color="ambar")], fuente="Ryanair, presentación a inversores", clips=[CABINA])
P((21, 1), [(21, 1), (21, 2), (21, 3)], [
    col("34 €", 560, 940, 108, "Ryanair", color="ambar", w=300, tam=96), col("79 €", 960, 940, 250, "easyJet", color="humo", w=300, tam=96),
    col("164 €", 1360, 940, 520, "Lufthansa", p=1, color="humo", w=300, tam=96), eti("Cifras de Ryanair · los analistas ven la misma diferencia", 960, 150, p=2, tam=26)],
  fuente="Ryanair, presentación a inversores", clips=[PANTALLAS])
P(22, [(22, 0), (22, 1)], [tit("¿De dónde sale?", y=200, tam=100), detras("1 AVIÓN", 960, 560, p=1, tam=300, color=AM)], clips=[MOTOR])
# --- 23: un solo avion
P(23, [(23, 0), (23, "el Bóing")], [dato("+640", 960, 300, "aviones", tam=220, color="ambar"),
                                    [VUELA_D(y=640 + 90 * (i % 2), w=420, dur=60, dt=i * 6) for i in range(4)], chip("Casi todos, Boeing 737", 960, 880, p=1, color="azul", tam=64)],
  fuente="Ryanair, informe anual 2026", clips=[DESP])
P((23, 1), [(23, 1), (23, 2), (23, 3)], [im("g_avion", 960, 700, 1100), chip("Mismos pilotos", 360, 320, color="azul", tam=56), chip("Mismos mecánicos", 960, 170, p=1, color="azul", tam=56),
                                         chip("Mismas piezas en Dublín y en Málaga", 1280, 300, p=2, color="ambar", tam=44)], clips=[COCKPIT])
# --- 24: la compra
P(24, [(24, 0), (24, 1)], [hoja(2023), tit("Compra *a lo grande*", y=180, tam=88), dato("150", 640, 560, "aviones en firme", p=1, tam=230, color="blanco"),
                           dato("+150", 1300, 560, "en opción", p=1, dt=16, tam=230, color="ambar")], fuente="Irish Times, 9-5-2023", clips=[MOTOR])
P((24, 2), [(24, 2), (24, 3)], [dato("+36.000 M€", 960, 400, "a precio de catálogo", tam=220, color="ambar"), CAE("g_fajos", 420, 1100, 480, dt=8), CAE("g_fajos", 1500, 1100, 480, dt=14),
                                nota("ninguna aerolínea pequeña negocia así", 960, 760, p=1, tam=70)], fuente="Irish Times, 9-5-2023", clips=[BILLETES])
P((24, 4), [(24, 4), (24, 5)], [panel(300, 240, [dict(c=["16 AVIONES", "PRIMAVERA 2027"])], cab=["LLEGADA", ""], anchos=[460, 560], tam=60),
                                VUELA(y=760, w=760, dur=60), chip("+20 % asientos", 560, 600, p=1, color="verde", tam=60), chip("−20 % combustible", 1360, 600, p=1, dt=10, color="verde", tam=54),
                                eti("según Ryanair", 960, 700, p=1, dt=20, tam=30)], fuente="Ryanair, 2026", clips=[CABINA])
P(25, [(25, 0)], [CAE("g_reloj", 960, 980, 520, dur=18), tit("Segunda pieza: *el reloj*", y=160, tam=96)], clips=[RELOJ])
# --- 26
P(26, [(26, 0), (26, 1)], [nota("en el suelo no gana dinero", 960, 300, tam=88), im("g_avion", 960, 760, 1000, gris=0.5),
                           sello("OBJETIVO: 25 MIN", 960, 560, p=1, tam=110, color=AM)], fuente="Ryanair (objetivo publicado)", clips=[CREW])
P((26, 2), [(26, 2), (26, "limpiar"), (26, "subir"), (26, "y salir")], [detras("25:00", 960, 380, tam=300, color=AM),
                                    chip("Bajan 190", 340, 760, color="azul", tam=50), chip("Limpian", 760, 820, p=1, color="azul", tam=50), chip("Suben 190", 1170, 760, p=2, color="azul", tam=50),
                                    chip("¡Despega!", 1560, 820, p=3, color="ambar", tam=50), VUELA_D(p=3, y=300, w=640, dur=40)], clips=[BODEGA])
# --- 27: trucos
P(27, [(27, 0), (27, "o que la tripulación")], [chip("Sin bolsillos en los respaldos", 620, 300, color="humo", tam=56), nota("menos que limpiar", 620, 450, dt=14, tam=58),
                                               chip("La tripulación recoge mientras bajan", 1160, 700, p=1, color="humo", tam=46)], fuente="Ryanair · AeroCorner", clips=[CABVACIA])
P((27, 1), [(27, 1), (27, 2)], [hoja(2026), panel(380, 300, [dict(c=["FACTURACIÓN", "-60 MIN"]), dict(c=["ANTES", "-40 MIN"], dt=10)], cab=["", "CIERRE"], anchos=[440, 380], tam=64),
                                col("25 min", 1160, 960, 200, "Ryanair", p=1, color="ambar", w=280, tam=80), col("45-60", 1560, 960, 420, "Tradicionales", p=1, dt=8, color="humo", w=280, tam=80)],
  fuente="Ryanair · AeroCorner", clips=[PANTALLAS])
P(28, [(28, 0), (28, 1)], [dato("+1 vuelo", 960, 400, "al día con el mismo avión", tam=230, color="ambar"), VUELA_D(y=760, w=700, dur=50), VUELA(p=1, y=820, w=600, dur=45),
                           sello("casi todo beneficio", 960, 820, p=1, dt=10, tam=80, color=VERDE)], clips=[DESP])
P(29, [(29, 0)], [VUELA(y=760, w=900, dur=60), tit("Tercera pieza: *los aeropuertos*", y=200, tam=96)], clips=[PEQ])
# --- 30-31
P(30, [(30, 0), (30, "lejos de")], [tit("Aeropuertos *pequeños*", y=180, tam=110), nota("lejos de las grandes ciudades", 960, 420, p=1, tam=80), VUELA(y=820, w=760, dur=60)], clips=[PEQ])
P((30, 1), [(30, 1), (30, "y aeropuertos que")], [chip("Tasas más bajas", 520, 270, color="verde", tam=62), chip("Menos esperas", 1400, 270, dt=10, color="verde", tam=62),
                                                 sello("Descuentos para atraerla", 960, 530, p=1, tam=66, color=AM), ENTRA("g_clientes", 960, 1090, 500, p=1, dt=14), eti("Ryanair les llevaba turistas", 960, 150, p=1, dt=24, tam=34)],
  clips=[TERM])
P(31, [(31, 0), (31, 1)], [hoja(2004), sello("Bruselas investiga", 960, 260, tam=80, color=AM), chip("Charleroi (Bélgica)", 960, 440, p=1, color="azul", tam=64),
                           dato("≈ 4 M€", 960, 700, "a devolver, dijo la Comisión", p=1, dt=12, tam=190, color="blanco")], fuente="Comisión Europea, 2004", clips=[BANDERAS])
P((31, 2), [(31, 2), (31, "el tribunal")], [sello("RYANAIR RECURRE", 960, 260, tam=80, color=AM), hoja(2008, x=960 - 90, y=420, p=1), sello("Decisión anulada", 960, 680, p=1, dt=10, tam=100, color=VERDE),
                                            CAE("g_mazo", 1560, 1060, 420, p=1, dt=4, dur=16)], fuente="Tribunal de Primera Instancia de la UE, T-196/04", clips=[JUEZ], trans=True)

# =============================================================== 4
G.cap(32, 4, "La guerra *con Aena*", "Tasas y plazas", clips=[TORRE], el="g_avion", ew=900, ex=1380, ey=820, nx=1320)
P(33, [(33, 0), (33, 1)], [dato("+6,6 %", 560, 440, "tasas de Aena para 2026", tam=200, color="rojo"), dato("≈ 0,68 €", 1400, 440, "por pasajero", p=1, tam=160, color="ambar"),
                           CAE("g_monedas", 1400, 1060, 260, p=1, dt=10)], fuente="Aviation Week · Motorpasión", clips=[TORRE])
P(34, [(34, 0), (34, 1)], [tit("Ryanair *recorta*", y=170, tam=110), dato("−1 M", 960, 580, "plazas en el invierno de 2025", p=1, tam=240, color="rojo"), VUELA(p=1, y=880, w=640, dur=50)],
  fuente="Euronews, 2025", clips=[GALICIA])
P((34, 2), [(34, 2), (34, 3), (34, 4), (34, "y el adiós")], [
    panel(260, 220, [dict(c=["SANTIAGO", "BASE CERRADA"]), dict(c=["VIGO", "CANCELADO"], p=1), dict(c=["TENERIFE N", "CANCELADO"], p=1, dt=8), dict(c=["ASTURIAS", "CANCELADO"], p=3)],
          cab=["AEROPUERTO", "ESTADO"], anchos=[420, 460], tam=54, color="#FF6A5C"), dato("−1,2 M", 1480, 720, "plazas, verano 2026", p=2, tam=150, color="rojo")],
  fuente="Euronews · Ryanair, 2025", clips=[GALICIA])
P(35, [(35, 0), (35, 1)], [neon("CHANTAJE", 960, 330, tam=170, color="#FF5A4D"), eti("Aena", 960, 510, tam=36),
                           cita("«Que baje las tasas en los aeropuertos regionales medio vacíos»", 260, 620, 1400, p=1, tam=62)], fuente="Aena · Ryanair", clips=[TORRE])
P((35, 2), [(35, 2), (35, "y que otras")], [chip("Aena", 960, 260, color="azul", tam=64), sello("Tasas entre las más bajas de Europa", 960, 470, tam=56, color=AM),
                                            nota("otras aerolíneas ocupan los huecos", 960, 720, p=1, tam=72), VUELA_D(p=1, y=920, w=600, dur=50)], fuente="Aena · Forbes", clips=[PANTALLAS])
P(36, [(36, 0), (36, 1)], [tit("Aeropuerto *por aeropuerto*", y=160, tam=92), hoja(2026, x=1720, y=360, p=1), col("−11 %", 600, 940, 380, "Girona", p=1, color="rojo", w=300, tam=96),
                           col("sube", 1000, 940, 220, "Reus", p=1, dt=8, color="verde", w=300, tam=96), col("sube", 1400, 940, 220, "Barcelona", p=1, dt=16, color="verde", w=300, tam=96)],
  fuente="Ara, 2026", clips=[PEQ])
P(37, [(37, 0), (37, 1), (37, 2)], [tit("¿Y quién *perdió*?", y=170, tam=110), chip("Los aeropuertos pequeños", 960, 400, p=1, color="humo", tam=66),
                                    dato("−31 %", 960, 680, "viajeros que esperaba Santiago", p=2, tam=220, color="rojo")], fuente="El Debate", clips=[GALICIA])
P((37, 3), [(37, 3), (37, 4), (37, 5)], [sello("LA PARADOJA", 960, 220, tam=90, color=AM), dato("≈ 67 M", 960, 560, "pasajeros de Ryanair en España, 2025", p=1, tam=250, color="ambar"),
                                         sello("Más que nadie", 960, 920, p=2, tam=80, color=VERDE)], fuente="Aena, vía Merca2", clips=[TERM])
P(38, [(38, 0), (38, 1)], [chip("Santiago, Vigo, Asturias…", 560, 260, color="rojo", tam=54, grisEn=0), flecha(900, 320, 1300, 560, dt=10), chip("¿Adónde fueron los aviones?", 1340, 640, dt=18, color="ambar", tam=50), linea("Madrid · Barcelona · Málaga · Palma", 200, 860, tam=58),
                           linea("Italia · Marruecos · Croacia", 200, 960, p=1, tam=58), VUELA(p=1, y=300, w=640, dur=50)], clips=[GLOBO])
P(39, [(39, 0), (39, 1), (39, 2)], [dato("1 de cada 5", 960, 380, "pasajeros de los aeropuertos españoles", tam=230, color="ambar"),
                                    nota("si le sube el precio, se va al de al lado", 960, 770, p=1, tam=72), VUELA(p=1, y=880, w=560, dur=40), sello("…o a otro país", 1400, 860, p=2, tam=70, color=AM)],
  fuente="Aena, vía Merca2", clips=[TERM], trans=True)

# =============================================================== 5
G.cap(40, 5, "El punto *débil*", "El combustible", clips=[REF], el="g_barril", ew=420, ex=1500, ey=1000, nx=1330)
P(41, [(41, 0)], [tit("Compra el combustible *por adelantado*", y=170, tam=72), CAE("g_barril", 560, 1020, 340), CAE("g_barril", 960, 1020, 340, dt=6), CAE("g_barril", 1360, 1020, 340, dt=12)],
  fuente="Ryanair, 2026", clips=[VALVULA])
P((41, 1), [(41, 1), (41, 2)], [reparto(260, 320, 1400, [dict(v=80, t="80 % cubierto a ≈ 67 $/barril", color="azul"), dict(v=20, t="20 % al precio del día", color="rojo")]),
                                im("g_barril", 1500, 1040, 360, p=1, luz=1.25), chip("Al precio del día", 1500, 640, p=1, dt=10, color="rojo", tam=54)], fuente="Ryanair, 2026", clips=[REF])
P(42, [(42, 0), (42, "ese precio")], [hoja(2026), chip("Conflicto en Oriente Medio", 960, 300, color="rojo", tam=64), nota("el precio del día se disparó", 960, 520, p=1, tam=96),
                                       CAE("g_barril", 1600, 1040, 360, p=1, dt=6), flecha(1300, 760, 1450, 560, p=1, dt=12)], clips=[VALVULA])
P((42, 1), [(42, 1), (42, "hasta")], [reparto(260, 220, 1400, [dict(v=80, t="Cubierto", color="azul"), dict(v=20, t="Sin cubrir", color="rojo")]),
                                     dato("−15 %", 960, 620, "beneficio del primer semestre", p=0, dt=14, tam=230, color="rojo"), chip("2.150 M€", 960, 940, p=1, color="ambar", tam=70)],
  fuente="Ryanair, 2-11-2026", clips=[BOLSA])
P(43, [(43, 0)], [dato("+2.000 M€", 960, 420, "más en combustible el año que viene", tam=240, color="rojo"), CAE("g_barril", 360, 1040, 320, dt=8), CAE("g_barril", 1560, 1040, 320, dt=14)],
  fuente="Ryanair, 2-11-2026", clips=[REF])
P((43, 1), [(43, 1), (43, "no tenemos")], [chip("Su jefe, en la última presentación", 960, 300, color="humo", tam=56),
                                          cita("«No tenemos ninguna visibilidad del último trimestre»", 260, 500, 1400, p=1, tam=70)], fuente="Ryanair, 2-11-2026", clips=[PRENSA])
P(44, [(44, 0), (44, 1), (44, "y quiere")], [tit("Aun así, *una máquina de ganar dinero*", y=170, tam=62), dato("800 M€", 560, 520, "recompra de acciones", p=1, tam=160, color="ambar"),
                                            dato("+300 M", 1380, 520, "pasajeros al año, objetivo", p=2, tam=160, color="blanco"), CAE("g_fajos", 560, 1100, 460, p=1, dt=12), VUELA_D(p=2, y=900, w=640, dur=50)],
  fuente="Ryanair, 2-11-2026", clips=[BOLSA], trans=True)

# =============================================================== CIERRE
P(45, [(45, 0)], [panel(380, 400, [SALIDAS[0]], cab=["VUELO", "DESTINO", "PRECIO"], anchos=[260, 420, 260], tam=62), tit("Entonces, ¿cómo *gana dinero*?", y=200, tam=88)], clips=[PANTALLAS])
P(46, [(46, 0), (46, 1)], [detras("ANZUELO", 960, 360, tam=240, color=AM), dato("×5", 960, 700, "el precio medio", p=1, tam=220, color="ambar")], clips=[EMB])
P((46, 2), [(46, 2), (46, 3), (46, "veinticinco minutos"), (46, "y la fuerza")], [
    reparto(260, 220, 1400, [dict(v=68, t="Billetes", color="azul"), dict(v=32, t="Todo lo demás", color="ambar")]),
    chip("Un solo avión", 440, 580, p=1, color="azul", tam=50), chip("25 minutos en tierra", 960, 760, p=2, color="azul", tam=50), chip("Se va si sube el precio", 1480, 580, p=3, color="azul", tam=50),
    VUELA(p=3, y=920, w=600, dur=45)], clips=[CABINA])
P(47, [(47, 0), (47, 1), (47, 2)], [hoja(2016), nota("«volarás gratis»", 760, 340, tam=120), sello("NO CUMPLIDO", 1380, 590, p=1, tam=80, color=ROJO),
                                    sello("El billete casi da igual", 960, 800, p=2, tam=80, color=AM)], clips=[VUELO])
P(48, [(48, 0), (48, 1), (48, 2)], [nota("no te vende un vuelo", 960, 200, tam=86),
                                    ticket(560, 300, [dict(t="Asiento", v=["10 €"], p=1), dict(t="Maleta", v=["+"], p=2), dict(t="Prioridad", v=["+"], p=2, dt=8), dict(t="Asiento elegido", v=["+"], p=2, dt=16),
                                                      dict(t="Seguro", v=["+"], p=2, dt=24)], titulo="BOARDING PASS", w=800, tam=44, rot=-1.5)], clips=[CABVACIA])
P(49, [(49, 0), (49, 1)], [ticket(300, 300, [dict(t="Dublín", v=["10 €"])], titulo="OFERTA", w=600, tam=60, rot=-3, sale=1), tit("No mires el precio…", y=180, tam=90, sale=1),
                           ENTRA("g_maleta", 960, 1040, 600, p=1), tit("Mira *la maleta*", y=200, p=1, dt=10, tam=120)], clips=[MALETA])

if __name__ == "__main__":
    G.escribe("RYANAIR")
