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

DESP, ATER, PISTA, CABINA, VUELO = "airplane_taking_off_sunset", "airplane_landing_runway", "airport_runway_aerial", "airplane_cabin_passengers_seated", "commercial_airliner_flying"
APRON, TERM, MALETA, EMB, TORRE = "aerial_view_planes_parked_airport", "airport_terminal_interior", "hand_luggage_cabin_bag", "passengers_boarding_stairs_plane", "air_traffic_control_tower"
CREW, FUEL, REF, COM, CORTE = "ground_crew_working_aircraft_tarmac", "aircraft_refueling", "oil_refinery_fuel_storage", "brussels_european_commission", "courthouse_columns"
PEQ, PRENSA, BOLSA, CALC, VACIO = "small_regional_airport_terminal", "press_conference_microphones", "stock_exchange_trading", "calculator_spreadsheet", "empty_airport_gate"
AM, ROJO, VERDE = "#F1C933", "#FF5A4D", "#2BE38A"
SALIDAS = [dict(c=["FR 0010", "DUBLIN", "10 EUR"]), dict(c=["FR 2231", "MALAGA", "51 EUR"]), dict(c=["FR 4410", "ROMA", "89 EUR"]), dict(c=["FR 7702", "PALMA", "24 EUR"])]

# =============================================================== GANCHO
P(0, [(0, 0), (0, "En los próximos")], [hoja(2016), tit("Londres", 330, 160, a="i", tam=90), cita("«En cinco a diez años, los billetes de Ryanair serán gratis»", 260, 420, 1400, p=1, tam=74),
                                         eti("Michael O'Leary, consejero delegado", 264, 760, p=1, a="i", tam=30)], fuente="IBTimes, 22-11-2016", clips=[PRENSA])
P(1, [(1, 0), (1, "En dos mil doce"), (1, "Años antes"), (1, "Su propio")], [
    chip("Cabina de pie a 1 €", 600, 330, p=1, color="ambar", tam=60), chip("Cobrar por el baño", 1300, 460, p=2, color="ambar", tam=60),
    nota("«se las inventa sobre la marcha», su portavoz", 960, 700, p=3, tam=70), sello("Publicidad gratis", 960, 880, p=3, dt=20, tam=60, color=AM)],
  fuente="RTÉ 2012 vía LADbible · NBC · Irish Times", clips=[CABINA])
P(2, [(2, 0), (2, "El plazo"), (2, "Pero todavía")], [panel(380, 330, [SALIDAS[0]], cab=["VUELO", "DESTINO", "PRECIO"], anchos=[260, 420, 260], tam=58, p=2), hoja(2026),
                                                    sello("El plazo ha vencido", 960, 820, p=1, tam=70, color=ROJO)], clips=[TERM])
P(3, [(3, 0), (3, 1)], [dato("2.260 M€", 960, 400, "de beneficio, abril 2025 - marzo 2026", tam=260, color="ambar", desde=0), chip("+40 %", 960, 720, p=1, color="verde", tam=80)], fuente="Ryanair, 18-5-2026", clips=[DESP])
P(4, [(4, 0), (4, 1)], [im("g_avion", 960, 760, 1300, de="izq"), tit("El billete *nunca fue el producto*", y=900, p=1, tam=84)], clips=[VUELO], trans=True)

# =============================================================== 1
G.cap(5, 1, "La cuenta *del avión*", "Billete y todo lo demás", clips=[APRON], el="g_avion", ew=1000, ex=1360, ey=820, nx=1320)
P((5, 1), [(5, 1), (5, 2)], [dato("208 M", 960, 380, "pasajeros en un año", tam=260, color="blanco", desde=0), sello("Ninguna aerolínea de la UE mueve más", 960, 720, p=1, tam=54, color=AM)], fuente="Ryanair, ejercicio 2026", clips=[TERM])
P(6, [(6, 0), (6, 1), (6, "Y el precio")], [
    panel(300, 260, SALIDAS, cab=["VUELO", "DESTINO", "PRECIO"], anchos=[240, 380, 240], tam=50), dato("≈ 51 €", 1560, 420, "billete medio", p=1, tam=170, color="ambar"),
    nota("10 € es el anzuelo", 1560, 700, p=1, dt=20, tam=72)], fuente="Ryanair, informe anual 2026", clips=[TERM])
P(7, [(7, 0), (7, "La maleta"), (7, "Todo eso")], [
    im("g_maleta", 420, 1000, 420, p=1), chip("Asiento", 900, 380, p=1, dt=6, color="azul", tam=50), chip("Prioridad", 1300, 460, p=1, dt=12, color="azul", tam=50),
    chip("Seguro", 960, 560, p=1, dt=18, color="azul", tam=50), chip("Coche", 1380, 640, p=1, dt=24, color="azul", tam=50), dato("4.990 M€", 1150, 820, "en extras", p=2, tam=150, color="ambar")],
  fuente="Ryanair, 18-5-2026", clips=[MALETA])
P(8, [(8, 0), (8, 1)], [reparto(260, 380, 1400, [dict(v=68, t="Billetes", color="azul"), dict(v=32, t="Extras ≈ 1 de cada 3 €", color="ambar")]),
                        dato("≈ 24 €", 960, 680, "de extras por pasajero", p=0, dt=10, tam=200, color="ambar")], fuente="cálculo nuestro sobre Ryanair FY26", clips=[CABINA])
P(9, [(9, 0), (9, 1), (9, "Cada pasajero"), (9, "Setenta")], [
    calendario(330, 260, [1] * 94 + [-1] * 6, cols=20, s=50, g=8, color=AM, ritmo=0.15), dato("94 %", 1620, 330, "ocupación", p=1, tam=130, color="ambar"),
    ticket(1180, 520, [dict(t="Billete", v=["51 €"], p=2), dict(t="Extras", v=["24 €"], p=2, dt=10)], total=dict(t="Por cabeza", v=["75 €"], p=3), w=640, tam=40, titulo="BOARDING PASS", rot=2)],
  fuente="Ryanair FY26 · cuenta nuestra", clips=[CABINA])
P(10, [(10, 0), (10, "Unos doce")], [col("75 €", 640, 920, 560, "Ingreso por pasajero", color="ambar", w=320, tam=96), col("≈ 63 €", 1160, 920, 470, "Coste por pasajero", color="humo", w=320, tam=96),
                                       sello("≈ 12 € × 208 M", 1620, 420, p=1, tam=56, color=VERDE)], fuente="cuenta nuestra con sus resultados", clips=[CALC])
P(11, [(11, 0), (11, "Y porque")], [calendario(300, 330, [0.15, 1, 1, 0.6, 1, 1], cols=6, s=170, g=26, color=AM, etiquetas=["10 €", "90 €", "75 €", "40 €", "60 €", "55 €"]),
                                     nota("el de al lado pagó 90", 760, 760, p=0, dt=20, tam=72), im("g_maleta", 1600, 1000, 300, p=1)], clips=[CABINA])
P(12, [(12, 0), (12, "Si quieres"), (12, "Y si en la puerta")], [
    im("g_bolso", 520, 1000, 380), chip("Gratis: 40 × 30 × 20 cm", 520, 320, color="verde", tam=50), im("g_maleta", 1300, 1000, 420, p=1),
    chip("Prioridad: ≈ 6 a +30 €", 1300, 320, p=1, color="ambar", tam=50), sello("En la puerta: mucho más", 960, 600, p=2, tam=60, color=ROJO)], fuente="guías de viaje 2026", clips=[MALETA])
P(13, [(13, 0), (13, 1)], [detras("LA MALETA", 960, 430, tam=260, color=AM), im("g_maleta", 960, 1040, 460, p=0, dt=10), tit("…en el centro de una batalla", y=900, p=1, tam=72)], clips=[MALETA], trans=True)

# =============================================================== 2
G.cap(14, 2, "La batalla *de la maleta*", "Consumo, tribunales y Bruselas", clips=[CORTE], el="g_maleta", ew=420, ex=1500, ey=1000, nx=1330)
P((14, 1), [(14, 1), (14, "A Ráianer"), (14, "El motivo")], [
    hoja(2024), dato("179 M€", 560, 400, "a cinco aerolíneas", tam=200, color="blanco"), dato("107.775.777 €", 1380, 400, "a Ryanair", p=1, tam=120, color="rojo"),
    chip("Por cobrar el equipaje de mano", 960, 720, p=2, color="ambar", tam=56)], fuente="Ministerio de Consumo, 22-11-2024", clips=[CORTE])
P(15, [(15, 0), (15, "Su jefe")], [sello("RECURRIDA", 960, 330, tam=100, color=AM), cita("«Loco comunista»", 600, 520, 900, p=1, tam=110), eti("O'Leary, sobre el ministro Bustinduy", 604, 830, p=1, a="i", tam=30)],
  fuente="El Debate, 29-1-2025", clips=[PRENSA])
P(16, [(16, 0), (16, "a cambio")], [hoja(2025), im("g_mazo", 560, 1040, 560), chip("TSJ de Madrid: multa suspendida", 1250, 360, color="azul", tam=50), dato("≈ 110 M€", 1250, 620, "de aval", p=1, tam=150, color="ambar"),
                                     nota("mientras, la maleta se cobra", 1250, 860, p=1, dt=20, tam=66)], fuente="Legal Today, 26-6-2025", clips=[CORTE])
P(17, [(17, 0), (17, 1), (17, "Bustinduy")], [chip("Comisión Europea", 960, 260, color="azul", tam=60), sello("Procedimiento contra ESPAÑA", 960, 470, p=1, tam=70, color=AM),
                                              nota("«los argumentos de Ryanair»", 960, 760, p=2, tam=76)], fuente="Economist & Jurist · Ara, octubre de 2025", clips=[COM])
P(18, [(18, 0), (18, "Eso sí")], [tit("Sin sentencia de fondo", y=200, tam=90), im("g_maleta", 600, 1040, 420), chip("Pasajeros que reclamaron: devuelto", 1300, 620, p=1, color="verde", tam=48)],
  fuente="Audiencia Provincial de Madrid, vía Economist & Jurist", clips=[TERM])
P(19, [(19, 0), (19, 1)], [chip("Italia", 600, 330, color="verde", tam=70), dato("256 M€", 1100, 500, "autoridad de competencia", tam=200, color="blanco"), sello("También recurrida", 1100, 780, p=1, tam=60, color=AM)],
  fuente="Ryanair, 18-5-2026", clips=[COM], trans=True)

# =============================================================== 3
G.cap(20, 3, "Gastar *menos que nadie*", "Tres piezas", clips=[CREW], el="g_avion", ew=1000, ex=1360, ey=820, nx=1320)
P(21, [(21, 0), (21, 1), (21, "Son cifras")], [
    tit("Coste por pasajero sin combustible", y=110, tam=76), col("34 €", 420, 940, 160, "Ryanair", color="ambar", w=260, tam=90), col("52 €", 780, 940, 245, "Wizz", color="humo", w=260, tam=90),
    col("79 €", 1140, 940, 370, "easyJet", color="humo", w=260, tam=90), col("164 €", 1500, 940, 600, "Lufthansa", p=1, color="humo", w=260, tam=90), eti("Según la propia Ryanair", 960, 200, p=2, tam=30)],
  fuente="Ryanair, presentación a inversores (The Flight Club, 2025)", clips=[APRON])
P(22, [(22, 0)], [detras("1 AVIÓN", 960, 460, tam=300, color=AM), tit("Primera pieza", y=860, tam=72)], clips=[APRON])
P(23, [(23, 0), (23, 1), (23, "Los mecánicos"), (23, "Las piezas")], [
    [im("g_avion", 330 + 420 * i, 520 + 60 * (i % 2), 400, dt=i * 5) for i in range(4)], dato("+640", 960, 200, "aviones, casi todos Boeing 737", tam=130, color="ambar"),
    chip("Mismos pilotos", 480, 820, p=1, color="azul", tam=46), chip("Mismos mecánicos", 960, 880, p=2, color="azul", tam=46), chip("Mismas piezas", 1440, 820, p=3, color="azul", tam=46)],
  fuente="Ryanair, informe anual 2026", clips=["airplanes_parked_row"])
P(24, [(24, 0), (24, 1), (24, "A precio"), (24, "Los primeros")], [
    hoja(2023), dato("150 + 150", 800, 400, "aviones nuevos, en firme y en opción", tam=170, color="blanco"), dato("+36.000 M€", 800, 700, "a precio de catálogo", p=1, tam=150, color="ambar"),
    chip("Primeros 16: primavera de 2027", 1450, 330, p=2, color="azul", tam=44), chip("+20 % asientos · −20 % combustible", 1450, 470, p=2, dt=10, color="verde", tam=40)],
  fuente="Irish Times, 9-5-2023 · Ryanair, 2026", clips=["airplane_hangar_maintenance"])
P(25, [(25, 0)], [im("g_reloj", 960, 980, 520), tit("Segunda pieza: *el reloj*", y=160, tam=90)], clips=[PISTA])
P(26, [(26, 0), (26, 1), (26, "Bajar")], [detras("25:00", 960, 440, tam=360, color=AM), linea("Aterriza, bajan, limpian, suben… y despega", 300, 820, p=2, tam=56)], fuente="Ryanair (objetivo publicado)", clips=[CREW])
P(27, [(27, 0), (27, "o que la tripulación"), (27, "Y desde noviembre"), (27, "Las aerolíneas")], [
    chip("Sin bolsillos en los respaldos", 600, 300, color="humo", tam=48), chip("Recogen mientras bajan", 1300, 420, p=1, color="humo", tam=48),
    chip("Facturación: 60 min antes", 700, 560, p=2, color="ambar", tam=48), col("25 min", 1200, 960, 200, "Ryanair", p=3, color="ambar", w=260, tam=80), col("45-60", 1560, 960, 420, "Tradicionales", p=3, dt=8, color="humo", w=260, tam=80)],
  fuente="Ryanair · AeroCorner", clips=[EMB])
P(28, [(28, 0), (28, 1)], [dato("+1 vuelo", 960, 420, "al día con el mismo avión", tam=230, color="ambar"), nota("casi todo beneficio", 960, 740, p=1, tam=84)], clips=[DESP])
P(29, [(29, 0)], [im("g_torre" if False else "g_avion", 1400, 800, 700), tit("Tercera pieza: *los aeropuertos*", 120, 300, a="i", tam=84, max=1000)], clips=[PEQ])
P(30, [(30, 0), (30, "Tasas"), (30, "porque")], [chip("Tasas más bajas", 640, 330, p=1, color="verde", tam=56), chip("Menos esperas", 1240, 450, p=1, dt=8, color="verde", tam=56),
                                                  chip("Descuentos para atraerla", 900, 600, p=2, color="ambar", tam=56)], clips=[PEQ])
P(31, [(31, 0), (31, "En el caso"), (31, "Ráianer recurrió")], [
    hoja(2004), chip("Charleroi", 700, 330, color="azul", tam=70), dato("≈ 4 M€", 700, 600, "a devolver, dijo Bruselas", p=1, tam=150, color="blanco"),
    hoja(2008, x=1250, y=420), sello("Decisión anulada", 1450, 640, p=2, tam=64, color=VERDE)], fuente="Tribunal de Primera Instancia de la UE, T-196/04", clips=[COM], trans=True)

# =============================================================== 4
G.cap(32, 4, "La guerra *con Aena*", "Tasas y plazas", clips=[TORRE], el="g_avion", ew=900, ex=1380, ey=820, nx=1320)
P(33, [(33, 0), (33, "Unos")], [dato("+6,6 %", 600, 420, "tasas de Aena para 2026", tam=220, color="rojo"), dato("≈ 0,68 €", 1350, 420, "por pasajero", p=1, tam=170, color="ambar")], fuente="Aviation Week · Motorpasión", clips=[TORRE])
P(34, [(34, 0), (34, 1), (34, "Cerró"), (34, "Y para el verano")], [
    panel(300, 220, [dict(c=["SANTIAGO", "CERRADA"]), dict(c=["VIGO", "CANCELADO"]), dict(c=["TENERIFE N", "CANCELADO"]), dict(c=["ASTURIAS", "CANCELADO", ], p=3)], cab=["AEROPUERTO", "ESTADO"], anchos=[420, 420], tam=52, color="#FF6A5C"),
    dato("−1 M", 1520, 420, "plazas, invierno", p=1, tam=150, color="rojo"), dato("−1,2 M", 1520, 760, "plazas, verano 2026", p=3, tam=150, color="rojo")], fuente="Euronews · Ryanair, 2025", clips=[VACIO])
P(35, [(35, 0), (35, "Ou Líari"), (35, "Aena, por su parte")], [nota("«chantaje»", 520, 300, tam=110, color=ROJO), cita("«Que baje las tasas en los aeropuertos medio vacíos»", 260, 480, 1400, p=1, tam=62),
                                                                  chip("Aena: tasas entre las más bajas de Europa", 960, 820, p=2, color="azul", tam=48)], fuente="Aena · Ryanair · Forbes", clips=[PRENSA])
P(36, [(36, 0), (36, 1)], [hoja(2026), col("−11 %", 600, 900, 360, "Girona", p=1, color="rojo", w=280, tam=90), col("+6 %", 1000, 900, 200, "Reus", p=1, dt=6, color="verde", w=280, tam=90),
                           col("+2 %", 1400, 900, 120, "Barcelona", p=1, dt=12, color="verde", w=280, tam=90)], fuente="Ara, 2026", clips=[PEQ])
P(37, [(37, 0), (37, 1), (37, "Pero mira"), (37, "Unos sesenta")], [
    dato("−31 %", 560, 380, "viajeros previstos en Santiago", p=1, tam=170, color="rojo"), dato("≈ 67 M", 1380, 380, "pasajeros en España, 2025", p=3, tam=170, color="ambar"),
    sello("Ganó pasajeros", 1380, 700, p=3, dt=12, tam=64, color=VERDE)], fuente="El Debate · Aena vía Merca2", clips=[TERM])
P(38, [(38, 0), (38, 1)], [linea("Madrid · Barcelona · Málaga · Palma", 300, 360, tam=60), linea("Italia · Marruecos · Croacia", 300, 520, p=1, tam=60), im("g_avion", 1500, 900, 700, p=1, de="der")], clips=[VUELO])
P(39, [(39, 0), (39, 1)], [dato("1 de cada 5", 960, 420, "pasajeros de los aeropuertos españoles", tam=220, color="ambar"), nota("si le subes el precio, se va al de al lado", 960, 760, p=1, tam=72)],
  fuente="Aena vía Merca2", clips=[APRON], trans=True)

# =============================================================== 5
G.cap(40, 5, "El punto *débil*", "El combustible", clips=[REF], el="g_barril", ew=420, ex=1500, ey=1000, nx=1330)
P(41, [(41, 0), (41, "Para este año"), (41, "El otro")], [
    im("g_barril", 520, 1000, 340), im("g_barril", 820, 1000, 340, dt=4), im("g_barril", 1120, 1000, 340, dt=8), im("g_barril", 1420, 1000, 340, dt=12, p=2, luz=1.2),
    reparto(260, 300, 1400, [dict(v=80, t="80 % cubierto a ≈ 67 $/barril", color="azul"), dict(v=20, t="20 % al día", color="rojo")], p=1)], fuente="Ryanair, 2026", clips=[FUEL])
P(42, [(42, 0), (42, "Ese veinte")], [chip("Oriente Medio", 960, 280, color="rojo", tam=60), dato("−15 %", 960, 520, "beneficio del semestre: 2.150 M€", p=1, tam=230, color="rojo")], fuente="Ryanair, 2-11-2026", clips=[REF])
P(43, [(43, 0), (43, "Su jefe")], [dato("+2.000 M€", 960, 380, "más en combustible el año que viene", tam=200, color="rojo"), cita("«No tenemos ninguna visibilidad del último trimestre»", 260, 640, 1400, p=1, tam=58)],
  fuente="Ryanair, 2-11-2026", clips=[BOLSA])
P(44, [(44, 0), (44, "Ha anunciado"), (44, "y quiere")], [dato("800 M€", 640, 420, "recompra de acciones", p=1, tam=170, color="ambar"), dato("+300 M", 1300, 420, "pasajeros al año, objetivo", p=2, tam=170, color="blanco")],
  fuente="Ryanair, 2-11-2026", clips=[BOLSA], trans=True)

# =============================================================== CIERRE
P(45, [(45, 0)], [panel(380, 380, [SALIDAS[0]], cab=["VUELO", "DESTINO", "PRECIO"], anchos=[260, 420, 260], tam=58), tit("¿Cómo gana dinero con esto?", y=200, tam=84)], clips=[TERM])
P(46, [(46, 0), (46, "El precio medio"), (46, "Porque casi"), (46, "Porque gasta")], [
    linea("10 € es un anzuelo: la media es 5 veces más", 300, 300, p=1, tam=54), linea("Casi 1 de cada 3 € no es el billete", 300, 440, p=2, tam=54),
    linea("Un avión, 25 minutos, y libertad para irse", 300, 580, p=3, tam=54), im("g_maleta", 1620, 1000, 300, p=2)], clips=[CABINA])
P(47, [(47, 0), (47, "Pero en cierto modo")], [hoja(2016), nota("«volarás gratis»", 760, 380, tam=110), sello("El billete casi da igual", 1100, 720, p=1, tam=70, color=AM)], clips=[VUELO])
P(48, [(48, 0), (48, 1), (48, 2)], [ticket(560, 260, [dict(t="Asiento", v=["10 €"]), dict(t="Maleta", v=["40 €"], p=2), dict(t="Prioridad", v=["8 €"], p=2, dt=8), dict(t="Asiento elegido", v=["12 €"], p=2, dt=16)],
                                     titulo="BOARDING PASS", w=800, tam=44, rot=-1.5)], clips=[EMB])
P(49, [(49, 0), (49, "Mira la maleta")], [im("g_maleta", 960, 1000, 520), tit("No mires el precio. *Mira la maleta*", y=180, p=1, tam=86)], clips=[MALETA])

if __name__ == "__main__":
    G.escribe("RYANAIR")
