"""Ryanair · «Te vende un asiento» — edicion Vox x Johnny Harris (plano «lienzo», remotion/src/vox/video/lienzo.tsx).

Papel claro con textura y una camara que viaja por un lienzo grande; metraje a sangre para situar; cada dato
se ensena como prueba (recorte, tabla, barra, mapa) y hay imagen real en cada plano de papel (L_archivo / L_foto).
La version anterior («libre denso», rechazada el 2026-12-03) esta en la historia de git.

    python ryanair.py      -> vox/ryanair.spec.json
"""
import math
from planos import *

MARCA = {"nombre": "RYANAIR", "color": "#073590", "claro": "#E8EEFA", "oscuro": "#03163D", "acento": "#F1C933"}
G = Guion("ryanair", MARCA, medios=["parallax2/proyecto/stock_aerolinea", "parallax2/proyecto/stock_aeropuerto"],
          estilo=dict(nombre="vox_jh", cortes=["corte"], grano=0.06, vineta=0.2))
G.relevo = False
P = por_parrafos(G, "RYANAIR")
LZ = G.lienzo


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


PIEZAS = [("Un solo avión", "g_avion"), ("El reloj", "g_reloj"), ("Los aeropuertos", None)]


def piezas(k, de, pasos):
    """Tablero de las tres piezas del coste: se rellena una casilla cada vez y la camara se acerca a la nueva."""
    it = [L_rotulo("¿De dónde sale?", 960, 250, tam=70, sale=1), L_tabla(360, 380, 3, 1, 400, 300, dt=4, color="tinta", w=3)]
    for j, (txt, foto) in enumerate(PIEZAS):
        x = 560 + 400 * j
        actual = j == k - 1
        it.append(L_rotulo(str(j + 1), x, 425, tam=70, color="rojo" if actual else ("tinta" if j < k else "gris"), dt=8 + 4 * j))
        if j < k - 1:
            it.append(L_texto(txt, x, 620, tam=26))
            if foto:
                it.append(L_foto(foto, x, 590, 150 if foto == "g_avion" else 100, op=0.55))
        if actual:
            if foto:
                it.append(L_foto(foto, x, 660, 260 if foto == "g_avion" else 140, p=1, dt=4))
            it.append(L_pildora(txt, x, 760, p=1, color="rojo", tam=44))
    cx = 560 + 400 * (k - 1)
    LZ(de, pasos, it, cam=[dict(x=960, y=520, z=1), dict(p=1, x=cx, y=560, z=1.35, dur=32)])


# ============================================================ 0-1 · la promesa (la muestra aprobada)
abre(0, [(0, 0)], "airplane_taking_off_sunset", "Londres · noviembre de 2016", "La promesa del jefe de Ryanair")

LZ((0, "En los próximos"), [(0, "En los próximos"), (0, "serán gratis")], [
    L_archivo(640, 400, w=980, c=0),
    L_recorte("«En cinco a diez años, los billetes de Ryanair serán *gratis*»", 1150, 700, w=1160, tam=70, marca=1, dtMarca=4, rot=-1.5, dt=16,
              cabecera="Problemas Millonarios · Hemeroteca", fecha="22 nov. 2016", fuente="IBTimes, 22-11-2016", lineas=3)],
   cam=[dict(x=700, y=430, z=1.0), dict(p=0, dt=14, x=930, y=560, z=0.95, dur=40), dict(p=1, x=1080, y=640, z=1.12, dur=26)],
   clips=["booking_flight_online_laptop"])

Y = 760
LZ(1, [(1, 0), (1, "En dos mil doce"), (1, "y aseguró"), (1, "Años antes")], [
    L_traza([[3700, Y], [150, Y]], dur=70, w=4),
    L_archivo(3300, 360, w=700, c=0),
    L_traza([[3300, Y - 22], [3300, Y + 22]], dt=4, w=4),
    L_rotulo("2016", 3300, Y + 80, tam=72),
    L_pildora("Billetes gratis", 3300, Y - 110, color="azul", tam=44, dt=6),
    L_traza([[1900, Y - 22], [1900, Y + 22]], p=1, w=4), L_rotulo("2012", 1900, Y + 80, p=1, tam=72),
    L_texto("Televisión irlandesa", 1900, Y + 140, p=1, dt=6),
    L_tabla(1600, 330, 2, 1, 300, 230, p=1, dt=10),
    L_pildora("Sentados", 1750, 270, p=1, dt=18, color="azul", tam=40), L_pildora("De pie", 2050, 270, p=1, dt=24, color="rojo", tam=40),
    L_cifra("25 €", 1750, 450, p=1, dt=26, tam=120, color="azul"), L_cifra("1 €", 2050, 450, p=1, dt=32, tam=120, color="rojo", fija=True),
    L_archivo(2560, 440, w=560, c=1, p=1, dt=4),
    L_circulo(2050, 450, 120, 85, p=2, dur=18),
    L_nota("«se llenaría antes»", 2060, 640, p=2, dt=12, tam=56),
    L_traza([[500, Y - 22], [500, Y + 22]], p=3, w=4), L_rotulo("2009", 500, Y + 80, p=3, tam=72),
    L_traza([[400, 300], [600, 300], [600, 500], [400, 500], [400, 300]], p=3, dt=4, w=6, color="azul", dur=20),
    L_rotulo("WC", 500, 400, p=3, dt=14, tam=130, color="azul"),
    L_pildora("Pagar por usar el baño", 500, Y - 140, p=3, dt=8, color="rojo", tam=44)],
   cam=[dict(x=3300, y=540, z=1), dict(p=1, x=2080, y=520, z=1.0, dur=34), dict(p=2, x=2120, y=500, z=1.1, dur=20), dict(p=3, x=560, y=560, z=1.05, dur=36)],
   clips=["wing_view_from_airplane_window", ("airplane_cabin_passengers_seated_rows_3", 1)],
   fuente="RTÉ 2012, vía LADbible · NBC, 2009")

LZ((1, "Su propio portavoz"), [(1, "Su propio portavoz"), (1, "Son publicidad")], [
    L_archivo(960, 330, w=860, c=0),
    L_titulo("«Michael se inventa muchas de estas cosas *sobre la marcha*»", 960, 730, tam=72, ancho=1500, marca=0, dtMarca=40, dt=8),
    L_texto("Su portavoz · Irish Times", 960, 900, dt=20),
    L_rotulo("Publicidad gratis", 960, 1180, p=1, tam=130, color="rojo"),
    L_traza([[620, 1270], [1300, 1270]], p=1, dt=10, w=6, dur=12)],
   cam=[dict(x=960, y=480, z=0.98), dict(p=0, dt=10, x=960, y=600, z=1.0, dur=90), dict(p=1, x=960, y=900, z=1.0, dur=24)],
   clips=["press_conference_microphones_podium"], fuente="Irish Times")

# ============================================================ 2-4 · el plazo vencio, y aun asi gana
LZ(2, [(2, 0), (2, "El plazo"), (2, "Volar no"), (2, "Pero todavía")], [
    L_traza([[160, 640], [1780, 640]], w=4, dur=30, color="tinta"),
    [L_traza([[x, 618], [x, 662]], dt=10, w=4, color="tinta") for x in (300, 960, 1620)],
    L_rotulo("2016", 300, 720, tam=64, dt=12), L_rotulo("2021", 960, 720, tam=64, dt=16, color="gris"), L_rotulo("2026", 1620, 720, tam=64, dt=20, color="rojo"),
    L_punto(1620, 640, dt=22),
    L_nota("hoy", 1700, 560, dt=30, tam=58),
    L_traza([[960, 560], [960, 520], [1620, 520], [1620, 560]], p=1, w=5, color="azul", dur=22),
    L_pildora("El plazo prometido: de 5 a 10 años", 1290, 440, p=1, dt=14, color="azul", tam=40),
    L_titulo("Volar *no es gratis*", 2900, 330, tam=110, marca=2, dtMarca=10, p=2),
    L_cifra("10 €", 2620, 640, p=3, tam=230, color="rojo", fija=True),
    L_texto("todavía existe", 2620, 780, p=3, dt=10),
    L_archivo(3230, 660, w=560, c=0, p=3, dt=4)],
   cam=[dict(x=960, y=600, z=1), dict(p=1, x=1150, y=560, z=1.08, dur=26), dict(p=2, x=2900, y=520, z=1, dur=34)],
   clips=["boarding_pass_ticket_scan"])

abre(3, [(3, 0), (3, "Un cuarenta")], "counting_euro_banknotes_hands_close", extra=[
    L_texto("Beneficio · último año completo", 124, 640, a="i", color="blanco", fijo=True, sombra=True, dt=6),
    L_cifra("2.260 M€", 110, 780, a="i", tam=210, color="blanco", fijo=True, sombra=True, dt=10),
    L_pildora("+40 % que el año anterior", 124, 930, a="i", p=1, color="rojo", tam=48, fijo=True)],
    fuente="Ryanair, 18-5-2026")

LZ(4, [(4, 0), (4, "La respuesta")], [
    L_archivo(1420, 430, w=700, c=0),
    L_titulo("¿Cómo se gana tanto dinero vendiendo vuelos a *diez euros*?", 130, 430, a="i", tam=78, ancho=920, marca=0, dtMarca=50, dt=4),
    L_rotulo("El billete nunca fue el producto", 960, 960, p=1, tam=104, color="rojo"),
    L_traza([[420, 1040], [1500, 1040]], p=1, dt=12, w=6, dur=14)],
   cam=[dict(x=960, y=470, z=1), dict(p=1, x=960, y=820, z=1.0, dur=30)],
   clips=["boarding_pass_hand_terminal_window"])

# ============================================================ 5-13 · parte 1: la cuenta del avion
capitulo(5, 1, "La cuenta *del avión*", "Billete y todo lo demás", "jet_engine_close_up_turbine_94")

LZ((5, "Entre abril"), [(5, "Entre abril"), (5, "Ninguna"), (5, "Fue la primera")], [
    L_archivo(560, 420, w=780, c=0),
    L_texto("Abril de 2025 – marzo de 2026", 1440, 250, dt=4),
    L_cifra("208", 1440, 410, tam=250, color="azul", dt=6),
    L_rotulo("millones de pasajeros", 1440, 580, tam=56, dt=14),
    L_pildora("Nadie mueve más gente en la UE", 1440, 690, p=1, color="rojo", tam=42),
    L_barra(400, 880, 1080, p=2, color="azul", h=54, valor="208 M", dur=30),
    L_traza([[1438, 820], [1438, 940]], p=2, dt=20, w=4, color="rojo"),
    L_nota("200 millones: la primera en cruzarlos", 1200, 990, p=2, dt=26, tam=50)],
   cam=[dict(x=960, y=500, z=1.02), dict(p=2, x=960, y=640, z=1.0, dur=28)],
   clips=["busy_airport_terminal_crowd"], fuente="Ryanair, ejercicio 2026 · Ryanair, 19-5-2025")

LZ(6, [(6, 0), (6, "Ese billete"), (6, "Es el anzuelo"), (6, "Y el precio medio")], [
    L_texto("Lo que pagó cada pasajero por el billete", 960, 260, dt=4),
    L_barra(640, 420, 1000, color="azul", etiqueta="Precio medio", valor="51 €", dt=8),
    L_barra(640, 560, 196, p=1, color="rojo", etiqueta="El billete barato", valor="10 €"),
    L_circulo(780, 560, 230, 70, p=2, dur=16, sale=3),
    L_nota("el anzuelo", 1180, 660, p=2, dt=10, tam=64, sale=3),
    L_texto("Precio medio del billete", 760, 1080, p=3),
    L_traza([[400, 1220], [760, 1310], [1120, 1180]], p=3, dt=6, w=6, color="azul", dur=30),
    L_punto(400, 1220, p=3, dt=4, color="azul", pulso=False), L_punto(760, 1310, p=3, dt=18, color="rojo", pulso=False), L_punto(1120, 1180, p=3, dt=34, color="azul"),
    L_pildora("−7 %", 760, 1390, p=3, dt=18, color="rojo", tam=40), L_pildora("+10 %", 1120, 1100, p=3, dt=34, color="azul", tam=40),
    L_archivo(1580, 1220, w=560, c=0, p=3, dt=4)],
   cam=[dict(x=960, y=470, z=1), dict(p=3, x=960, y=1230, z=1.0, dur=32)],
   clips=["hand_phone_booking_screen"], fuente="Ryanair, informe anual 2026 · Ryanair, 2025 y 2026")

LZ(7, [(7, 0), (7, "La maleta de cabina"), (7, "el asiento elegido"), (7, "la prioridad"), (7, "el seguro"), (7, "el coche"), (7, "Todo eso")], [
    L_titulo("Y después, *todo lo demás*", 960, 180, tam=80, marca=0, dtMarca=20, sale=6),
    L_foto("g_maleta", 480, 900, 260, p=1),
    L_pildora("La maleta de cabina", 860, 330, a="i", p=1, color="azul", tam=46),
    L_pildora("El asiento elegido", 860, 450, a="i", p=2, color="azul", tam=46),
    L_pildora("La prioridad para embarcar", 860, 570, a="i", p=3, color="azul", tam=46),
    L_pildora("El seguro", 860, 690, a="i", p=4, color="azul", tam=46),
    L_pildora("El coche de alquiler", 860, 810, a="i", p=5, color="azul", tam=46),
    L_traza([[1640, 300], [1700, 300], [1700, 840], [1640, 840]], p=6, w=5, dur=20),
    L_flecha([[1720, 570], [1960, 570]], p=6, dt=12, w=5),
    L_cifra("5.000 M€", 2400, 520, p=6, dt=20, tam=150, color="rojo", fija=True),
    L_texto("Casi · «ingresos auxiliares»", 2400, 660, p=6, dt=26)],
   cam=[dict(x=960, y=540, z=1), dict(p=6, x=1700, y=540, z=0.9, dur=34)],
   fuente="Ryanair, 18-5-2026")

LZ(8, [(8, 0), (8, "Casi uno")], [
    L_cifra("24 €", 700, 400, tam=250, color="azul", dt=4),
    L_texto("de extras por pasajero", 700, 560, dt=12),
    L_foto("g_monedas", 360, 900, 170, dt=10),
    L_tabla(1050, 380, 3, 1, 230, 230, p=1, color="tinta", w=3),
    L_mancha([[1510, 380], [1740, 380], [1740, 610], [1510, 610]], p=1, dt=24, color="rojo", op=0.85),
    L_texto("billetes", 1280, 680, p=1, dt=20), L_texto("extras", 1625, 680, p=1, dt=30, color="rojo"),
    L_nota("1 de cada 3 euros", 1400, 820, p=1, dt=36, tam=64)],
   cam=[dict(x=880, y=560, z=1.06), dict(p=1, x=1100, y=560, z=1.0, dur=26)],
   fuente="cálculo nuestro sobre Ryanair FY26")

LZ(9, [(9, 0), (9, "Ciento noventa"), (9, "De cada"), (9, "Cada pasajero"), (9, "Setenta y cinco")], [
    L_foto("g_avion", 960, 380, 820, dt=4),
    L_rotulo("197 asientos", 960, 470, p=1, tam=70, sale=3),
    L_tabla(366, 540, 33, 6, 36, 36, p=1, dt=4, color="azul", w=2, sobra=10),
    L_mancha([[366, 540], [1482, 540], [1482, 756], [366, 756]], p=2, color="azul", op=0.35),
    L_cifra("94 %", 1700, 650, p=2, dt=6, tam=110, color="azul"),
    L_texto("ocupados", 1700, 740, p=2, dt=14),
    L_cifra("51 €", 560, 1060, p=3, tam=130, color="azul", fija=True), L_texto("billete", 560, 1160, p=3),
    L_rotulo("+", 820, 1060, p=3, dt=10, tam=110),
    L_cifra("24 €", 1080, 1060, p=3, dt=14, tam=130, color="rojo", fija=True), L_texto("extras", 1080, 1160, p=3, dt=14),
    L_rotulo("=", 1330, 1060, p=4, tam=110),
    L_cifra("75 €", 1600, 1060, p=4, dt=4, tam=150, color="tinta", fija=True), L_texto("por cabeza", 1600, 1170, p=4, dt=8),
    L_circulo(1600, 1060, 190, 110, p=4, dt=14)],
   cam=[dict(x=960, y=400, z=1.05), dict(p=1, x=960, y=600, z=1.0, dur=26), dict(p=3, x=1080, y=1000, z=1.0, dur=30)],
   fuente="Ryanair, informe anual 2026 · cuenta nuestra")

LZ(10, [(10, 0), (10, "Unos doce"), (10, "Multiplica")], [
    L_texto("Por pasajero", 960, 300, dt=4),
    L_barra(640, 440, 900, color="azul", etiqueta="Ingresa", valor="75 €", dt=6),
    L_barra(640, 580, 756, color="tinta", etiqueta="Le cuesta", valor="63 €", dt=20),
    L_mancha([[1396, 552], [1540, 552], [1540, 608], [1396, 608]], p=1, color="rojo", op=0.9),
    L_nota("12 € de margen", 1460, 700, p=1, dt=10, tam=62),
    L_rotulo("× 208 millones de pasajeros", 2700, 440, p=2, tam=84, color="rojo"),
    L_archivo(2700, 760, w=820, c=0, p=2, dt=6)],
   cam=[dict(x=1000, y=520, z=1.0), dict(p=1, x=1200, y=560, z=1.12, dur=24), dict(p=2, x=2700, y=580, z=1, dur=30)],
   clips=["crowd_airport_walking_travelers"], fuente="cuenta nuestra con sus resultados")

LZ(11, [(11, 0), (11, "porque el pasajero"), (11, "Y porque la maleta")], [
    L_tabla(510, 360, 3, 1, 300, 240, color="tinta", w=3),
    L_texto("Tú", 660, 320, dt=6), L_cifra("10 €", 660, 480, tam=110, color="rojo", fija=True, dt=8),
    L_texto("Tu vecino", 960, 320, p=1), L_cifra("90 €", 960, 480, p=1, dt=4, tam=110, color="azul", fija=True),
    L_texto("Una maleta", 1260, 320, p=2), L_cifra("40 €", 1260, 480, p=2, dt=4, tam=110, color="azul", fija=True),
    L_foto("g_maleta", 1260, 900, 160, p=2, dt=8),
    L_nota("el billete barato no pierde dinero", 760, 720, p=2, dt=24, tam=56)],
   cam=[dict(x=700, y=520, z=1.15), dict(p=1, x=960, y=540, z=1.0, dur=26)])

LZ(12, [(12, 0), (12, "Si quieres"), (12, "puede costar"), (12, "Y si en la puerta")], [
    L_foto("g_bolso", 520, 760, 320, dt=4),
    L_traza([[360, 800], [680, 800]], dt=14, w=3, color="tinta"), L_texto("40 cm", 520, 840, dt=16),
    L_traza([[720, 760], [720, 480]], dt=18, w=3, color="tinta"), L_texto("30 cm", 800, 620, dt=20, a="i"),
    L_texto("20 cm de fondo", 520, 890, dt=22),
    L_pildora("Gratis: debajo del asiento", 520, 360, color="azul", tam=42, dt=10),
    L_foto("g_maleta", 1320, 800, 360, p=1),
    L_pildora("10 kg: pagas la prioridad", 1320, 360, p=1, dt=8, color="rojo", tam=42, sale=2),
    L_traza([[2000, 520], [2900, 520]], p=2, w=6, color="rojo", dur=24),
    L_punto(2000, 520, p=2, pulso=False), L_punto(2900, 520, p=2, dt=20),
    L_cifra("6 €", 2000, 400, p=2, tam=110, color="rojo", fija=True), L_cifra("+30 €", 2900, 400, p=2, dt=20, tam=110, color="rojo", fija=True),
    L_texto("según la ruta y el día", 2450, 600, p=2, dt=24),
    L_archivo(2450, 850, w=640, c=0, p=3),
    L_nota("en la puerta: mucho más", 2450, 1100, p=3, dt=10, tam=62)],
   cam=[dict(x=700, y=600, z=1.1), dict(p=1, x=960, y=600, z=1.0, dur=26), dict(p=2, x=2450, y=540, z=1.0, dur=30), dict(p=3, x=2450, y=760, z=1.0, dur=24)],
   clips=["boarding_gate_passengers"], fuente="Ryanair, condiciones de equipaje · guías de viaje 2026")

abre(13, [(13, 0)], "suitcase_luggage_conveyor", extra=[
    L_titulo("La maleta, *producto estrella*", 116, 900, a="i", tam=100, color="blanco", sombra=True, fijo=True, marca=0, dtMarca=30, dt=6)])
capitulo((13, "Y en España"), 2, "La batalla *de la maleta*", "Consumo, tribunales y Bruselas", "legal_desk_gavel_scales")

# ============================================================ 14-19 · parte 2: la batalla de la maleta
LZ(14, [(14, 0), (14, "A Ráianer"), (14, "El motivo")], [
    L_recorte("Consumo confirma *179 millones* en multas a cinco aerolíneas de bajo coste", 900, 520, w=1180, tam=66, marca=0, dtMarca=60, rot=1.2,
              cabecera="Problemas Millonarios · Hemeroteca", fecha="22 nov. 2024", fuente="Ministerio de Consumo, 22-11-2024", lineas=3),
    L_barra(2050, 420, 900, p=1, color="tinta", etiqueta="Las cinco", valor="179 M€"),
    L_barra(2050, 560, 542, p=1, dt=14, color="rojo", etiqueta="Ryanair", valor="107,8 M€"),
    L_cifra("107.775.000 €", 2500, 760, p=1, dt=26, tam=110, color="rojo", fija=True),
    L_foto("g_maleta", 3150, 1290, 190, p=2),
    L_pildora("Motivo principal: cobrar el equipaje de mano", 2450, 1240, p=2, dt=8, color="rojo", tam=42)],
   cam=[dict(x=920, y=520, z=1.02), dict(p=1, x=2450, y=580, z=1.0, dur=32), dict(p=2, x=2450, y=860, z=0.95, dur=26)],
   fuente="Ministerio de Consumo, 22-11-2024")

LZ(15, [(15, 0), (15, "Su jefe"), (15, "loco comunista")], [
    L_rotulo("Ryanair recurre", 960, 180, tam=80, color="rojo"),
    L_traza([[700, 240], [1220, 240]], dt=10, w=5),
    L_pildora("Michael O'Leary · Ryanair", 430, 470, p=1, color="azul", tam=44),
    L_pildora("Pablo Bustinduy · Consumo", 1480, 470, p=1, dt=16, color="tinta", tam=44),
    L_flecha([[800, 470], [1120, 470]], p=1, dt=26, w=5),
    L_nota("«loco comunista»", 950, 370, p=2, tam=72),
    L_archivo(960, 790, w=620, c=0, p=1, dt=6)],
   cam=[dict(x=960, y=460, z=1.0), dict(p=2, x=960, y=500, z=1.0, dur=20)],
   clips=["press_conference_microphones_podium"], fuente="El Debate, 29-1-2025")

LZ(16, [(16, 0), (16, "a cambio de un aval"), (16, "Mientras tanto")], [
    L_archivo(960, 360, w=900, c=0),
    L_titulo("TSJ de Madrid: multa *suspendida* de forma cautelar", 960, 760, tam=74, ancho=1500, marca=0, dtMarca=70, dt=6),
    L_texto("Junio de 2025 · mientras se resuelve el fondo", 960, 870, dt=16),
    L_pildora("Aval: unos 110 M€", 960, 980, p=1, color="azul", tam=46),
    L_nota("y la maleta se sigue cobrando", 1060, 1130, p=2, dt=8, tam=60)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=1, x=960, y=640, z=1.0, dur=26), dict(p=2, x=1160, y=860, z=1.0, dur=24)],
   clips=["courthouse_columns_facade_steps"], fuente="Legal Today, 26-6-2025")

abre(17, [(17, 0)], "brussels_european_commission_building", "Bruselas · octubre de 2025", "La Comisión Europea abre un procedimiento contra España")

LZ((17, "Según Bruselas"), [(17, "Según Bruselas"), (17, "que garantiza"), (17, "Bustinduy respondió")], [
    L_tabla(360, 300, 2, 1, 600, 300, color="tinta", w=3),
    L_pildora("Ley española", 660, 240, color="rojo", tam=44, dt=6),
    L_pildora("Derecho europeo", 1260, 240, color="azul", tam=44, dt=12),
    L_texto("Equipaje de mano incluido", 660, 450, dt=16),
    L_texto("Las aerolíneas fijan sus precios", 1260, 450, p=1),
    L_flecha([[760, 500], [1100, 500]], dt=24, w=5),
    L_nota("«va más allá»", 930, 548, dt=34, tam=50),
    L_titulo("«Bruselas hace suyos los *argumentos de Ryanair*»", 960, 820, p=2, tam=70, ancho=1500, marca=2, dtMarca=30),
    L_texto("Pablo Bustinduy, ministro de Consumo", 960, 960, p=2, dt=14)],
   cam=[dict(x=960, y=440, z=1.06), dict(p=2, x=960, y=620, z=1.0, dur=28)],
   fuente="Comisión Europea, vía Ara · Ara, octubre de 2025")

LZ(18, [(18, 0), (18, "Y la maleta"), (18, "Eso sí")], [
    L_traza([[200, 560], [2300, 560]], w=4, dur=40, color="tinta"),
    L_punto(400, 560, dt=6, pulso=False), L_rotulo("Nov. 2024", 400, 640, tam=48, dt=6), L_texto("Multa", 400, 480, dt=8),
    L_punto(1000, 560, dt=14, pulso=False), L_rotulo("Jun. 2025", 1000, 640, tam=48, dt=14), L_texto("Suspendida", 1000, 480, dt=16),
    L_punto(1600, 560, dt=22, pulso=False), L_rotulo("Oct. 2025", 1600, 640, tam=48, dt=22), L_texto("Bruselas", 1600, 480, dt=24),
    L_punto(2200, 560, dt=30, color="azul"), L_rotulo("Hoy", 2200, 640, tam=48, dt=30, color="azul"),
    L_pildora("Sin sentencia de fondo", 2200, 450, dt=36, color="azul", tam=40),
    L_nota("y la maleta se sigue cobrando", 1900, 760, p=1, tam=60),
    L_archivo(2200, 1060, w=640, c=0, p=2),
    L_pildora("Algunos pasajeros recuperan lo pagado", 2200, 1310, p=2, dt=10, color="rojo", tam=40)],
   cam=[dict(x=900, y=560, z=1.0), dict(p=0, dt=20, x=1500, y=560, z=1.0, dur=60), dict(p=1, x=1900, y=600, z=1.05, dur=24), dict(p=2, x=2100, y=960, z=1.0, dur=26)],
   clips=["judge_gavel_court"], fuente="Audiencia Provincial de Madrid, vía Economist & Jurist")

LZ(19, [(19, 0), (19, "En Italia"), (19, "que Ráianer también")], [
    L_rotulo("No es el único frente", 960, 220, tam=74),
    L_archivo(560, 600, w=720, c=0, p=1),
    L_pildora("Italia · autoridad de competencia", 1380, 470, p=1, dt=6, color="azul", tam=42),
    L_cifra("256 M€", 1380, 640, p=1, dt=12, tam=170, color="rojo"),
    L_pildora("Recurrida", 1380, 820, p=2, color="tinta", tam=42)],
   cam=[dict(x=960, y=400, z=1.06), dict(p=1, x=960, y=560, z=1.0, dur=24)],
   clips=["auction_gavel_hammer_table"], fuente="Ryanair, 18-5-2026")

# ============================================================ 20-31 · parte 3: gastar menos que nadie
capitulo(20, 3, "Gastar *menos que nadie*", "Tres piezas", "jet_engine_spinning_airplane_close")

LZ(21, [(21, 0), (21, "El de ísiyet"), (21, "El de Lufthansa"), (21, "Son cifras")], [
    L_archivo(1500, 250, w=540, c=0),
    L_texto("Coste por pasajero, sin combustible", 560, 420, a="i", dt=4),
    L_barra(560, 540, 204, color="rojo", etiqueta="Ryanair", valor="34 €", dt=8),
    L_barra(560, 670, 474, p=1, color="tinta", etiqueta="easyJet", valor="79 €"),
    L_barra(560, 800, 984, p=2, color="tinta", etiqueta="Lufthansa", valor="164 €"),
    L_nota("cifras de la propia Ryanair", 1100, 940, p=3, tam=56),
    L_circulo(680, 540, 200, 70, p=3, dt=10)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=1000, y=580, z=1.0, dur=24)],
   clips=["ground_crew_working_aircraft_tarmac"], fuente="Ryanair, presentación a inversores")

piezas(1, 22, [(22, 0), (22, "Primera pieza")])

LZ(23, [(23, 0), (23, "Los pilotos"), (23, "Los mecánicos"), (23, "Las piezas")], [
    L_cifra("640", 480, 420, tam=230, color="azul", dt=4), L_texto("aviones, y más", 480, 570, dt=12),
    [L_silueta("g_avion", 1000 + 250 * (j % 4), 340 + 150 * (j // 4), 220, dt=10 + 3 * j, color="azul") for j in range(12)],
    L_pildora("Casi todos, Boeing 737", 1380, 820, dt=40, color="rojo", tam=44),
    L_archivo(2500, 440, w=760, c=0, p=1), L_pildora("Los pilotos vuelan cualquiera", 2500, 760, p=1, dt=8, color="azul", tam=40),
    L_archivo(3500, 440, w=760, c=1, p=2), L_pildora("Los mecánicos los conocen todos", 3500, 760, p=2, dt=8, color="azul", tam=40),
    L_rotulo("Dublín", 4350, 440, p=3, tam=80), L_rotulo("=", 4600, 440, p=3, dt=6, tam=80, color="rojo"), L_rotulo("Málaga", 4850, 440, p=3, dt=10, tam=80),
    L_texto("las mismas piezas de recambio", 4600, 560, p=3, dt=14)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=1, x=2500, y=540, z=1.0, dur=30), dict(p=2, x=3500, y=540, z=1.0, dur=28), dict(p=3, x=4600, y=520, z=1.05, dur=28)],
   clips=["pilot_cockpit_controls_flying", ("gloved_hands_assembling_machine_part", 2)], fuente="Ryanair, informe anual 2026")

LZ(24, [(24, 0), (24, "En dos mil veintitrés"), (24, "A precio"), (24, "Ninguna"), (24, "Los primeros"), (24, "Según")], [
    L_recorte("Ryanair encarga *150 aviones* a Boeing, con opción a otros 150", 900, 480, w=1120, tam=64, marca=1, dtMarca=10, rot=-1,
              cabecera="Problemas Millonarios · Hemeroteca", fecha="9 may. 2023", fuente="Irish Times, 9-5-2023", lineas=2),
    L_cifra("36.000 M€", 900, 860, p=2, tam=150, color="rojo", fija=True), L_texto("Más de · a precio de catálogo", 900, 970, p=2, dt=8),
    L_nota("una aerolínea pequeña no puede negociar así", 900, 1080, p=3, tam=54),
    L_traza([[1800, 640], [2900, 640]], p=4, w=4, color="tinta", dur=20), L_punto(2600, 640, p=4, dt=14),
    L_rotulo("Primavera de 2027", 2600, 720, p=4, dt=14, tam=56), L_texto("llegan los 16 primeros", 2600, 790, p=4, dt=20),
    L_foto("g_avion", 2600, 580, 520, p=4, dt=6),
    L_pildora("+20 % asientos", 2350, 940, p=5, color="azul", tam=46), L_pildora("−20 % combustible", 2850, 940, p=5, dt=14, color="rojo", tam=46),
    L_texto("según Ryanair", 2600, 1030, p=5, dt=20)],
   cam=[dict(x=900, y=520, z=1.05), dict(p=2, x=900, y=720, z=1.0, dur=28), dict(p=4, x=2500, y=700, z=1.0, dur=32)],
   fuente="Irish Times, 9-5-2023 · Ryanair, 2026")

piezas(2, 25, [(25, 0), (25, 0.3)])

abre(26, [(26, 0)], "airport_ground_crew_working_aircraft_192", "Un avión en el suelo no gana dinero")

LZ((26, "Así que"), [(26, "Así que"), (26, "Bajar"), (26, "limpiar"), (26, "subir a otros"), (26, "y salir")], [
    L_traza([[960 + 230 * math.sin(a / 30 * 3.1416), 420 - 230 * math.cos(a / 30 * 3.1416)] for a in range(0, 61)],
            w=4, color="tinta", dur=24),
    L_traza([[960 + 200 * math.sin(a / 30 * 3.1416), 420 - 200 * math.cos(a / 30 * 3.1416)] for a in range(0, 26)],
            dt=16, w=26, color="rojo", dur=40),
    L_cifra("25", 960, 400, dt=10, tam=170, color="tinta"), L_texto("minutos en tierra", 960, 520, dt=18),
    L_pildora("Bajan 190", 420, 860, p=1, color="azul", tam=44), L_flecha([[600, 860], [700, 860]], p=2, w=4),
    L_pildora("Limpiar", 840, 860, p=2, dt=4, color="azul", tam=44), L_flecha([[980, 860], [1080, 860]], p=3, w=4),
    L_pildora("Suben 190", 1260, 860, p=3, dt=4, color="azul", tam=44), L_flecha([[1440, 860], [1540, 860]], p=4, w=4),
    L_pildora("Despegar", 1680, 860, p=4, dt=4, color="rojo", tam=44)],
   cam=[dict(x=960, y=440, z=1.08), dict(p=1, x=1050, y=640, z=1.0, dur=28)],
   fuente="Ryanair (objetivo publicado)")

LZ(27, [(27, 0), (27, "o que la tripulación"), (27, "Y desde noviembre"), (27, "Las aerolíneas tradicionales")], [
    L_archivo(620, 460, w=860, c=0),
    L_circulo(620, 470, 300, 160, dt=24),
    L_nota("sin bolsillos: menos que limpiar", 640, 790, dt=34, tam=56),
    L_pildora("Recoger mientras aún bajan", 1450, 460, p=1, color="azul", tam=44),
    L_texto("Cierre de la facturación en el aeropuerto", 2420, 360, p=2, a="i"),
    L_barra(2600, 480, 400, p=2, dt=6, color="tinta", etiqueta="Antes", valor="40 min"),
    L_barra(2600, 610, 600, p=2, dt=18, color="rojo", etiqueta="Desde nov. 2026", valor="1 h"),
    L_mancha([[3050, 700], [3200, 700], [3200, 760], [3050, 760]], p=3, color="azul", op=0.45),
    L_texto("Tradicionales: de 45 min a 1 h", 3125, 810, p=3, dt=6)],
   cam=[dict(x=900, y=520, z=1.02), dict(p=1, x=1150, y=500, z=1.0, dur=24), dict(p=2, x=2850, y=560, z=1.0, dur=30)],
   clips=["empty_airplane_cabin_rows_seats"], fuente="Ryanair · AeroCorner")

LZ(28, [(28, 0), (28, "Y un vuelo más")], [
    L_archivo(960, 280, w=640, c=0),
    L_texto("Un día de un avión", 960, 560, dt=6),
    L_traza([[260, 700], [1660, 700]], w=3, color="tinta", dur=20),
    [L_mancha([[300 + 230 * j, 660], [480 + 230 * j, 660], [480 + 230 * j, 740], [300 + 230 * j, 740]], dt=10 + 6 * j, color="azul", op=0.9) for j in range(5)],
    L_texto("vuelo", 390, 790, dt=14),
    L_mancha([[1450, 660], [1630, 660], [1630, 740], [1450, 740]], p=1, color="rojo"),
    L_pildora("Uno más: casi todo beneficio", 1540, 860, p=1, dt=10, color="rojo", tam=42)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=1, x=1200, y=620, z=1.08, dur=24)],
   clips=["commercial_airplane_sky_3"])

piezas(3, 29, [(29, 0), (29, 0.3)])

abre(30, [(30, 0)], "airport_runway_aerial_0", "Aeropuertos pequeños, lejos de las ciudades")

LZ((30, "Tasas"), [(30, "Tasas"), (30, "menos esperas"), (30, "y aeropuertos que competían"), (30, "porque Ráianer")], [
    L_pildora("Tasas más bajas", 300, 360, a="i", color="azul", tam=48),
    L_pildora("Menos esperas", 300, 500, a="i", p=1, color="azul", tam=48),
    L_pildora("Descuentos para atraerla", 300, 640, a="i", p=2, color="azul", tam=48),
    L_flecha([[1000, 640], [1180, 640]], p=3, w=5), L_nota("le llevaba turistas", 1090, 560, p=3, dt=6, tam=54),
    L_archivo(1500, 560, w=560, c=0, p=3)],
   cam=[dict(x=800, y=500, z=1.05), dict(p=3, x=1000, y=540, z=1.0, dur=24)],
   clips=["tourists_travel_vacation"])

LZ(31, [(31, 0), (31, "En el caso"), (31, "Ráianer recurrió")], [
    L_archivo(1500, 300, w=560, c=0),
    L_recorte("Bruselas ordena devolver *unos 4 millones* por el aeropuerto de Charleroi", 800, 560, w=1100, tam=62, marca=1, dtMarca=30, rot=1, p=1,
              cabecera="Problemas Millonarios · Hemeroteca", fecha="2004", fuente="Comisión Europea, 2004", lineas=2),
    L_pildora("2008 · el tribunal europeo la anula", 960, 900, p=2, dt=16, color="azul", tam=44)],
   cam=[dict(x=1100, y=420, z=1.0), dict(p=1, x=880, y=600, z=1.05, dur=24)],
   clips=["courthouse_columns_facade_steps"], fuente="Comisión Europea, 2004 · Tribunal de la UE, T-196/04")

# ============================================================ 32-39 · parte 4: la guerra con Aena
capitulo(32, 4, "La guerra *con Aena*", "Tasas y plazas", "air_traffic_control_tower_7")

LZ((32, "Aena es la empresa"), [(32, "Aena es la empresa"), (32, "y el Estado")], [
    L_archivo(560, 480, w=760, c=0),
    L_rotulo("Aena", 1400, 330, tam=120, color="azul"),
    L_texto("gestiona los aeropuertos españoles", 1400, 430, dt=8),
    L_barra(1060, 600, 700, p=1, color="tinta", h=50),
    L_barra(1060, 600, 380, p=1, dt=14, color="rojo", h=50),
    L_texto("El Estado: la mayoría", 1250, 680, p=1, dt=24, color="rojo")],
   cam=[dict(x=980, y=500, z=1.02)], clips=["airport_terminal_interior_5"])

LZ(33, [(33, 0), (33, "Unos sesenta")], [
    L_texto("Tasas de Aena para 2026", 600, 300),
    L_cifra("+6,6 %", 600, 470, tam=220, color="rojo", fija=True, dt=6),
    L_foto("g_monedas", 1400, 760, 170, p=1),
    L_cifra("0,68 €", 1400, 330, p=1, dt=8, tam=150, color="azul", fija=True), L_texto("por pasajero", 1400, 440, p=1, dt=14)],
   cam=[dict(x=800, y=480, z=1.05), dict(p=1, x=1050, y=500, z=1.0, dur=24)],
   fuente="Aviation Week · Motorpasión")

A = {k: geo(*v) for k, v in AEROPUERTOS.items()}


def tacha(x, y, p, dt=0):
    return [L_traza([[x - 30, y - 30], [x + 30, y + 30]], p=p, dt=dt, w=9, color="rojo", dur=8),
            L_traza([[x + 30, y - 30], [x - 30, y + 30]], p=p, dt=dt + 6, w=9, color="rojo", dur=8)]


LZ(34, [(34, 0), (34, "Un millón"), (34, "Cerró su base"), (34, "Dejó de volar"), (34, "Y para el verano"), (34, "el adiós")], [
    L_mapa_espana(),
    L_rotulo("Ryanair recorta", 1800, 150, a="d", tam=76, color="rojo", fijo=True, dt=10),
    L_pildora("Invierno 2025: −1 millón de plazas", 1800, 250, a="d", p=1, color="rojo", tam=40, fijo=True),
    L_punto(*A["Santiago"], p=2, pulso=False), L_rotulo("Santiago", A["Santiago"][0] + 50, A["Santiago"][1], a="i", p=2, tam=50), tacha(*A["Santiago"], p=2, dt=10),
    L_punto(*A["Vigo"], p=3, pulso=False), L_rotulo("Vigo", A["Vigo"][0] + 50, A["Vigo"][1], a="i", p=3, tam=50), tacha(*A["Vigo"], p=3, dt=10),
    L_pildora("Tenerife Norte: adiós", 124, 980, a="i", p=3, dt=16, color="tinta", tam=40, fijo=True),
    L_pildora("Verano 2026: −1,2 millones más", 1800, 340, a="d", p=4, color="rojo", tam=40, fijo=True),
    L_punto(*A["Asturias"], p=5, pulso=False), L_rotulo("Asturias", A["Asturias"][0] + 50, A["Asturias"][1] - 40, a="i", p=5, tam=50), tacha(*A["Asturias"], p=5, dt=10),
    L_archivo(1640, 820, w=440, c=0, p=2, fijo=True)],
   cam=[dict(x=700, y=560, z=0.78), dict(p=2, x=300, y=250, z=1.5, dur=30), dict(p=4, x=700, y=520, z=0.85, dur=28), dict(p=5, x=520, y=200, z=1.4, dur=24)],
   clips=["empty_airport_gate_no_passengers"], fuente="Euronews · Ryanair, 2025")

LZ(35, [(35, 0), (35, "Ou Líari respondió"), (35, "Aena, por su parte"), (35, "y que otras aerolíneas")], [
    L_traza([[960, 200], [960, 1000]], w=3, color="tinta", dur=20),
    L_pildora("Aena", 520, 220, color="rojo", tam=50), L_pildora("Ryanair", 1400, 220, color="azul", tam=50),
    L_titulo("«*Chantaje*»", 520, 380, tam=100, marca=0, dtMarca=10, dt=6),
    L_titulo("Que baje las tasas en los aeropuertos medio vacíos", 1400, 380, tam=52, ancho=760, p=1),
    L_archivo(1400, 700, w=600, c=0, p=1, dt=10),
    L_titulo("Sus tasas, entre las más bajas de Europa", 520, 620, tam=52, ancho=760, p=2),
    L_titulo("Otras aerolíneas ocupan los huecos", 520, 820, tam=52, ancho=760, p=3)],
   cam=[dict(x=700, y=520, z=1.1), dict(p=1, x=1200, y=520, z=1.1, dur=26), dict(p=2, x=960, y=560, z=1.0, dur=26)],
   clips=["empty_airport_terminal_6"], fuente="Aena · Ryanair · Forbes")

LZ(36, [(36, 0), (36, "En marzo"), (36, "mientras subía")], [
    L_mapa_espana(),
    L_punto(*A["Girona"], p=1), L_rotulo("Girona", A["Girona"][0] - 50, A["Girona"][1] - 40, a="d", p=1, tam=50),
    L_pildora("−11 %", A["Girona"][0] + 40, A["Girona"][1] - 70, a="i", p=1, dt=8, color="rojo", tam=40),
    L_punto(*A["Barcelona"], p=2, color="azul"), L_rotulo("Barcelona", A["Barcelona"][0] + 30, A["Barcelona"][1] + 55, a="i", p=2, tam=50),
    L_punto(*A["Reus"], p=2, dt=8, color="azul"), L_rotulo("Reus", A["Reus"][0] - 40, A["Reus"][1] + 10, a="d", p=2, dt=8, tam=50),
    L_pildora("Suben", A["Barcelona"][0] + 30, A["Barcelona"][1] + 120, a="i", p=2, dt=14, color="azul", tam=40)],
   cam=[dict(x=700, y=560, z=0.8), dict(p=1, x=1150, y=320, z=1.9, dur=34)],
   fuente="Ara, 2026")

LZ(37, [(37, 0), (37, "Los aeropuertos pequeños"), (37, "Santiago esperaba"), (37, "Pero mira"), (37, "Unos sesenta")], [
    L_rotulo("¿Quién perdió?", 960, 200, tam=84),
    L_archivo(560, 560, w=760, c=0, p=1),
    L_cifra("−31 %", 1400, 480, p=2, tam=190, color="rojo"), L_texto("de viajeros esperados en Santiago", 1400, 620, p=2, dt=10),
    L_titulo("La *paradoja*", 2700, 300, p=3, tam=110, marca=3, dtMarca=16),
    L_cifra("67 millones", 2700, 520, p=4, tam=150, color="azul"),
    L_texto("pasajeros de Ryanair en España en 2025", 2700, 640, p=4, dt=10),
    L_pildora("Más que nadie", 2700, 760, p=4, dt=24, color="azul", tam=44)],
   cam=[dict(x=960, y=420, z=1.05), dict(p=1, x=960, y=500, z=1.0, dur=24), dict(p=3, x=2700, y=520, z=1.0, dur=30)],
   clips=["abandoned_airport_empty_terminal_35"], fuente="El Debate · Aena, vía Merca2")

LZ(38, [(38, 0), (38, "Y a otros países")], [
    L_mapa_espana(),
    [L_punto(*A[k], dt=4, color="tinta", pulso=False) for k in ("Santiago", "Vigo", "Asturias")],
    [L_punto(*A[k], dt=12 + 4 * j, color="azul") for j, k in enumerate(("Madrid", "Barcelona", "Málaga", "Palma"))],
    [L_rotulo(k, A[k][0], A[k][1] + 55, dt=12 + 4 * j, tam=44) for j, k in enumerate(("Madrid", "Barcelona", "Málaga", "Palma"))],
    L_flecha([A["Santiago"], [A["Madrid"][0] - 30, A["Madrid"][1] - 20]], dt=24, w=4, color="azul"),
    L_flecha([A["Asturias"], [A["Barcelona"][0] - 40, A["Barcelona"][1]]], dt=30, w=4, color="azul"),
    L_flecha([A["Vigo"], [A["Málaga"][0] - 20, A["Málaga"][1] - 30]], dt=36, w=4, color="azul"),
    L_flecha([A["Palma"], [1900, 420]], p=1, w=5), L_pildora("Italia", 1900, 360, p=1, dt=14, color="rojo", tam=44),
    L_flecha([A["Barcelona"], [1850, 150]], p=1, dt=8, w=5), L_pildora("Croacia", 1850, 100, p=1, dt=22, color="rojo", tam=44),
    L_flecha([A["Málaga"], [600, 1330]], p=1, dt=16, w=5), L_pildora("Marruecos", 600, 1390, p=1, dt=30, color="rojo", tam=44)],
   cam=[dict(x=720, y=560, z=0.82), dict(p=1, x=1000, y=700, z=0.66, dur=30)],
   fuente="Aena, vía Merca2")

LZ(39, [(39, 0), (39, "Si un aeropuerto"), (39, "O a otro país")], [
    L_archivo(960, 260, w=600, c=0),
    [L_punto(560 + 200 * j, 640, dt=8 + 4 * j, r=60, color="rojo" if j == 0 else "gris", pulso=False) for j in range(5)],
    L_texto("1 de cada 5 pasajeros de los aeropuertos españoles", 960, 760, dt=28),
    L_punto(600, 1100, p=1, r=40, color="tinta", pulso=False), L_punto(1000, 1100, p=1, dt=14, r=40, color="azul", pulso=False),
    L_flecha([[660, 1100], [940, 1100]], p=1, dt=6, w=5), L_nota("al de al lado", 800, 1020, p=1, dt=16, tam=52),
    L_flecha([[1060, 1100], [1560, 1100]], p=2, w=5), L_pildora("Otro país", 1700, 1100, p=2, dt=14, color="rojo", tam=44)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=1, x=1100, y=980, z=1.0, dur=26)],
   clips=["busy_airport_terminal_crowd"], fuente="Aena, vía Merca2")

# ============================================================ 40-44 · parte 5: el punto debil
capitulo(40, 5, "El punto *débil*", "El combustible", "oil_refinery_fuel_storage_tanks")

LZ(41, [(41, 0), (41, "Para este año"), (41, "El otro")], [
    L_foto("g_barril", 480, 760, 320, dt=4),
    L_texto("Lo compra por adelantado, a precio fijado", 1200, 300, dt=10),
    L_barra(760, 480, 840, p=1, color="azul", h=90),
    L_texto("80 % · precio fijado", 1180, 590, p=1, dt=14, color="azul"),
    L_barra(1600, 480, 210, p=2, color="rojo", h=90),
    L_texto("20 % · precio del día", 1705, 400, p=2, dt=10, color="rojo")],
   cam=[dict(x=1000, y=520, z=1.0), dict(p=2, x=1200, y=500, z=1.06, dur=24)],
   fuente="Ryanair, 2026")

LZ(42, [(42, 0), (42, "Ese veinte")], [
    L_archivo(1500, 300, w=560, c=0),
    L_texto("Precio del combustible en 2026 (esquema)", 300, 260, a="i", dt=4),
    L_traza([[300, 760], [500, 740], [650, 770], [800, 720], [900, 600], [980, 450], [1100, 480], [1200, 380]], dt=10, w=6, color="rojo", dur=40),
    L_nota("Oriente Medio", 900, 360, dt=40, tam=54),
    L_barra(300, 980, 210, p=1, color="rojo", h=70, etiqueta=None, valor="20 % sin cubrir", tamV=44),
    L_flecha([[860, 980], [1100, 980]], p=1, dt=16, w=5),
    L_cifra("−15 %", 1400, 950, p=1, dt=24, tam=150, color="rojo"), L_texto("beneficio del primer semestre: 2.150 M€", 1400, 1060, p=1, dt=32)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=1, x=960, y=820, z=1.0, dur=26)],
   clips=["stock_market_data_screen"], fuente="Ryanair, 2-11-2026")

LZ(43, [(43, 0), (43, "Su jefe")], [
    L_archivo(560, 430, w=740, c=0),
    L_cifra("+2.000 M€", 1380, 380, tam=150, color="rojo", dt=6), L_texto("más en combustible el año que viene", 1380, 490, dt=14),
    L_titulo("«No tenemos ninguna *visibilidad* del último trimestre»", 960, 860, p=1, tam=72, ancho=1500, marca=1, dtMarca=50)],
   cam=[dict(x=960, y=440, z=1.0), dict(p=1, x=960, y=680, z=1.0, dur=26)],
   clips=["fuel_gauge_industrial_pipes"], fuente="Ryanair, 2-11-2026")

LZ(44, [(44, 0), (44, "Ha anunciado"), (44, "y quiere llegar")], [
    L_titulo("Aun así, *una máquina de ganar dinero*", 960, 200, tam=74, marca=0, dtMarca=20, sale=2),
    L_archivo(560, 520, w=720, c=0),
    L_pildora("Recompra de acciones", 1400, 420, p=1, color="azul", tam=44), L_cifra("800 M€", 1400, 580, p=1, dt=8, tam=150, color="azul"),
    L_barra(560, 880, 624, p=2, color="azul", etiqueta="Hoy", valor="208 M"),
    L_barra(560, 1000, 900, p=2, dt=14, color="tinta", etiqueta="Objetivo", valor="+300 M"),
    L_texto("pasajeros al año", 1000, 1090, p=2, dt=24)],
   cam=[dict(x=960, y=440, z=1.0), dict(p=2, x=960, y=760, z=1.0, dur=26)],
   clips=["stock_exchange_trading_floor_screens"], fuente="Ryanair, 2-11-2026")

# ============================================================ 45-49 · cierre
abre(45, [(45, 0)], "airplane_taking_off_sunset", extra=[
    L_titulo("¿Cómo gana dinero con un vuelo a *10 €*?", 116, 900, a="i", tam=96, color="blanco", sombra=True, fijo=True, marca=0, dtMarca=40, dt=6)])

LZ(46, [(46, 0), (46, "El precio medio"), (46, "Porque casi"), (46, "Porque gasta"), (46, "un solo avión"), (46, "veinticinco minutos"), (46, "y la fuerza")], [
    L_rotulo("El anzuelo", 500, 220, tam=70, color="rojo"),
    L_barra(360, 400, 500, color="azul", valor="51 €", dt=6, h=54), L_barra(360, 500, 98, color="rojo", valor="10 €", dt=10, h=54),
    L_pildora("× 5", 500, 640, p=1, color="azul", tam=56),
    L_rotulo("Los extras", 1460, 220, p=2, tam=70, color="rojo"),
    L_tabla(1160, 330, 3, 1, 200, 200, p=2, color="tinta", w=3),
    L_mancha([[1560, 330], [1760, 330], [1760, 530], [1560, 530]], p=2, dt=20, color="rojo", op=0.85),
    L_nota("casi 1 de cada 3 €", 1460, 640, p=2, dt=28, tam=54),
    L_rotulo("Gasta menos que nadie", 2480, 220, p=3, tam=70, color="rojo"),
    L_pildora("1 · un solo avión", 2480, 380, p=4, color="azul", tam=44),
    L_pildora("2 · 25 minutos en tierra", 2480, 500, p=5, color="azul", tam=44),
    L_pildora("3 · irse si se pone caro", 2480, 620, p=6, color="azul", tam=44)],
   cam=[dict(x=560, y=440, z=1.15), dict(p=2, x=1460, y=440, z=1.15, dur=28), dict(p=3, x=2480, y=440, z=1.15, dur=28)])

LZ(47, [(47, 0), (47, "No lo ha cumplido"), (47, "Pero en cierto")], [
    L_recorte("«En cinco a diez años, los billetes de Ryanair serán *gratis*»", 960, 480, w=1160, tam=70, marca=0, dtMarca=20, rot=-1.5,
              cabecera="Problemas Millonarios · Hemeroteca", fecha="22 nov. 2016", fuente="IBTimes, 22-11-2016", lineas=3),
    L_circulo(1100, 488, 120, 48, p=1, dur=16),
    L_nota("No lo ha cumplido", 1250, 760, p=1, dt=10, tam=62),
    L_titulo("Pero tenía razón: el billete *casi da igual*", 960, 980, p=2, tam=74, marca=2, dtMarca=40)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=2, x=960, y=740, z=1.0, dur=26)])

abre(48, [(48, 0), (48, "Te vende"), (48, "Y luego")], "airplane_cabin_passengers_seated_rows_3", extra=[
    L_rotulo("No te vende un vuelo", 120, 700, a="i", tam=84, color="blanco", fijo=True, sombra=True, dt=6),
    L_rotulo("Te vende un asiento", 120, 810, a="i", tam=84, color="ama", fijo=True, sombra=True, p=1),
    L_rotulo("Y luego, todo lo demás", 120, 920, a="i", tam=84, color="blanco", fijo=True, sombra=True, p=2)])

LZ(49, [(49, 0), (49, "no mires"), (49, "Mira la maleta")], [
    L_cifra("10 €", 960, 420, tam=260, color="rojo", fija=True, dt=4, sale=2),
    L_traza([[700, 470], [1220, 360]], p=1, w=12, color="tinta", dur=12, sale=2),
    L_foto("g_maleta", 960, 1180, 420, p=2),
    L_titulo("Mira *la maleta*", 960, 1300, p=2, tam=96, marca=2, dtMarca=14)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=960, y=1000, z=1.0, dur=26)])

if __name__ == "__main__":
    G.escribe("RYANAIR")
