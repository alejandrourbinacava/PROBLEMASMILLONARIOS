"""Gimnasio · «Quién paga el gimnasio de 20 € al mes al que nadie va» — estilo «lienzo» sobre fondo OSCURO
(Vox x Johnny Harris, remotion/src/vox/video/lienzo.tsx).

Recursos propios del tema:
  · el AFORO: la planta del club dibujada a trazo y los socios como puntos (cada punto ≈ 29 socios): casi vacía
    en el gancho, llena de puntos cuando pasa de 2.701 a 2.902 socios, frente a 3 empleados, y comparada con Synergym;
  · la TABLA cuota frente a uso real (cuota mensual / bono de 10 usos) del estudio de DellaVigna y Malmendier;
  · la CURVA de un socio: alta, visitas que caen, última visita y 2,31 meses pagando sin ir (ilustración con las
    medias del estudio), con la fila de recibos que sigue corriendo;
  · el AÑO PARTIDO en 12 meses frente a 13 periodos de 4 semanas (el recibo n.º 13) y la permanencia de 52 semanas.
La versión anterior (rechazada) está en vox/flujo/viejos/gimnasio_libre.py. Fuentes: GIMNASIO/notas.md.

    python gimnasio.py      -> vox/gimnasio.spec.json
"""
import math
from planos import *

MARCA = {"nombre": "GIMNASIO", "color": "#FF5A36", "claro": "#FFF0E8", "oscuro": "#14161B", "acento": "#E8F04A"}
G = Guion("gimnasio", MARCA, medios=["parallax2/proyecto/stock_gimnasio"],
          estilo=dict(nombre="vox_jh_gimnasio", cortes=["corte"], grano=0.06, vineta=0.2))
G.relevo = False
G.paleta = dict(papel="#1E2328", tinta="#F2F2F2", texto="#A7B0B8", rojo="#FF5A36", azul="#4FB3BF", ama="#E8F04A",
                fibra="0.2", oscuro="1", tintaMarca="#1B1B1B", cond="M Black")
P = por_parrafos(G, "GIMNASIO")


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
SUELO, COLA, VACIA, SALA = "gym_floor_people_training_3", "queue_waiting_line_people_30", "empty_gym_no_people_36", "gym_interior_equipment_wide_0"
PAPELES, OFICINA, TPV, CINTA = "invoices_bills_paperwork_desk_46", "man_working_laptop_office_51", "person_paying_card_reader_43", "treadmill_running_gym_9"
DATAFONO, MUJER, ESPEJO, MANCUERNAS = "credit_card_payment_terminal_42", "woman_working_out_gym_12", "gym_mirror_reflection_training_24", "dumbbells_rack_close_up_6"
BARRA, RINDE, MODERNO, CLASE = "barbell_weight_plates_loading_7", "person_giving_up_quitting_35", "modern_fitness_center_interior_1", "trainer_showing_exercise_form_17"
ALQUILER, RECEP, BANCA, PESAS = "commercial_lease_contract_signing_48", "gym_reception_desk_staff_21", "man_doing_bench_press_13", "weight_room_dumbbells_racks_2"
OBRA, BANCO, RELOJ, BAJA = "cement_mixer_construction_60", "bank_building_facade_50", "clock_ticking_time_78", "person_cancelling_phone_app_66"
CUERDAS, SUELO_ROJO, AEREO, SPIN = "man_training_punching_bag_31", "dumbbells_gym_floor_8", "city_street_shops_aerial_70", "spinning_bike_class_gym_11"
YOGA, VESTUARIO, TAQUILLAS, CUOTA = "yoga_class_studio_people_15", "gym_locker_room_18", "lockers_row_keys_20", "monthly_subscription_payment_phone_41"
GRUPO, REMO, CINTA_METRICA = "group_fitness_class_instructor_14", "gym_machines_row_equipment_4", "measuring_tape_body_fitness_76"

OSC = "#1B1B1B"      # texto oscuro sobre pildoras claras
APAG = "#46505A"     # puntos y bloques apagados
TIERRA = "#2C343B"   # tierra de los mapas sobre el fondo oscuro
QUIETO = -60         # dt negativo: la pieza ya esta dibujada al entrar al plano

HEM = "Problemas Millonarios · Hemeroteca"
DV = "DellaVigna y Malmendier, American Economic Review, vol. 96, n.º 3 (2006)"
DVC = DV + " · conversión a euros aproximada"
BF = "Basic-Fit, informe anual 2025"
QU = "Basic-Fit, resultados 2025 (Quartr, 11-3-2026)"
WEB = "basic-fit.com/es, consultada el 1-12-2026"
EA = "España Activa y Deloitte, 28-4-2026"
SYN = "El Español, 22-2-2026 · El Debate, 16-2-2026"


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
        L_pildora("Parte %d" % n, 120, 690, a="i", color="ama", tinta=OSC, tam=40, fijo=True, dt=4),
        L_titulo(titulo, 116, 820, a="i", tam=124, color="blanco", sombra=True, fijo=True, dt=8, marca=0, dtMarca=30),
        L_texto(sub, 124, 940, a="i", color="blanco", sombra=True, fijo=True, dt=22)],
       fondo="clip", clips=[clip])


def pil(t, x, y, color="azul", **k):
    """Pildora con texto oscuro (sobre el fondo oscuro las pildoras van en color claro)."""
    k.setdefault("tinta", OSC)
    return L_pildora(t, x, y, color=color, **k)


def rect(x0, y0, x1, y1):
    return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]


def caja(x0, y0, x1, y1, color=APAG, **k):
    return L_mancha(rect(x0, y0, x1, y1), color=color, **k)


def marco(x0, y0, x1, y1, color="texto", w=3, dur=20, **k):
    return L_traza(rect(x0, y0, x1, y1) + [[x0, y0]], color=color, w=w, dur=dur, **k)


def disco(x, y, r, color="azul", **k):
    return L_mancha([[round(x + r * math.cos(a * math.pi / 8)), round(y + r * math.sin(a * math.pi / 8))] for a in range(16)], color=color, **k)


def rejilla(x0, y0, n, color, cols=10, paso=56, r=18, p=0, dt=0, ritmo=2, desde=0, **k):
    """Puntos de socios en filas de `cols`; color puede ser funcion del indice."""
    return [disco(x0 + paso * (j % cols), y0 + paso * (j // cols), r, color(j) if callable(color) else color,
                  p=p, dt=dt + ritmo * ((j - desde) // cols), **k) for j in range(desde, n)]


def tacha(x, y, p=0, dt=0, s=34):
    return [L_traza([[x - s, y - s], [x + s, y + s]], p=p, dt=dt, w=9, color="rojo", dur=8),
            L_traza([[x + s, y - s], [x - s, y + s]], p=p, dt=dt + 6, w=9, color="rojo", dur=8)]


def club(x0, y0, x1, y1, p=0, dt=0, maquinas=False, sale=None):
    """Planta del club a trazo, con la puerta abajo en el centro (y filas de cintas si maquinas)."""
    cx = (x0 + x1) // 2
    it = [L_traza([[cx + 70, y1], [x1, y1], [x1, y0], [x0, y0], [x0, y1], [cx - 70, y1]], p=p, dt=dt, color="tinta", w=5, dur=30, sale=sale),
          L_traza([[cx - 70, y1], [cx - 20, y1 - 46]], p=p, dt=dt + 30, color="tinta", w=3, dur=8, sale=sale)]
    if maquinas:
        for f, yy in enumerate((y0 + 70, y0 + 300)):
            for j in range(5):
                xx = x0 + 70 + 125 * j
                it.append(marco(xx, yy, xx + 70, yy + 120, p=p, dt=dt + 20 + 3 * j + 6 * f, color=APAG, w=3, dur=10, sale=sale))
    return it


def fila(x0, y, n, ancho, alto, hueco=10, color=APAG, p=0, dt=0, ritmo=2, ultimo=None, **k):
    """n bloques seguidos que ocupan `ancho` (meses, periodos de 4 semanas, dias)."""
    w = ancho / n
    return [caja(round(x0 + w * j), y, round(x0 + w * (j + 1) - hueco), y + alto,
                 color=(ultimo if (ultimo and j == n - 1) else color), p=p, dt=dt + ritmo * j, **k) for j in range(n)]


# ============================================================ 0-4 · el gancho
LZ(0, [(0, 0), (0, "Dos mil novecientas personas")], [
    L_cifra("2.902", 960, 430, tam=300, color="blanco", sombra=True, fijo=True, dt=6),
    L_texto("socios por club · media de sus clubes propios · 2025", 960, 590, color="blanco", sombra=True, fijo=True, dt=18, tam=28),
    L_rotulo("Pagando cada mes", 120, 900, a="i", p=1, dt=4, tam=76, color="blanco", fijo=True, sombra=True),
    L_traza([[122, 952], [640, 952]], p=1, dt=14, color="ama", w=5, dur=14, fijo=True)],
   fondo="clip", clips=[SUELO, (COLA, 1)], fuente=QU)

DENTRO = [(330, 540), (520, 520), (700, 548), (400, 772), (780, 760), (610, 786)]
LZ(1, [(1, 0), (1, "Ni mucho menos"), (2, 0), (2, "Es el negocio")], [
    L_rotulo("El club", 550, 220, tam=56),
    club(200, 290, 900, 840, maquinas=True),
    L_rotulo("2.902 socios", 1381, 220, tam=56, dt=20, color="azul"),
    rejilla(1120, 330, 100, "azul", dt=24, ritmo=2),
    L_texto("ilustración · cada punto ≈ 29 socios", 1381, 920, dt=40),
    [disco(x, y, 18, "rojo", dt=50 + 4 * j) for j, (x, y) in enumerate(DENTRO)],
    L_nota("nunca todos a la vez", 550, 940, p=1, tam=56),
    L_archivo(2900, 470, w=1000, c=0, p=2),
    L_titulo("No es un error de cálculo. *Es el negocio.*", 2900, 900, p=2, dt=10, tam=70, marca=3, dtMarca=4)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=2, x=2900, y=560, z=1.0, dur=30)],
   clips=[VACIA], fuente=QU + " · ilustración")

LZ(3, [(3, 0), (3, "Y ganó"), (3, "Un uno por ciento")], [
    L_rotulo("Basic-Fit · 2025", 140, 170, a="i", tam=70),
    L_barra(480, 390, 1000, etiqueta="Ingresos", valor="1.420,5 M€", color="azul", dt=8),
    L_barra(480, 530, 10, p=1, etiqueta="Beneficio", valor="14,3 M€", color="rojo"),
    L_circulo(614, 530, 124, 58, p=2, color="ama"),
    L_cifra("≈ 1 %", 560, 790, p=2, dt=6, tam=180, color="rojo", fija=True),
    L_texto("de beneficio sobre lo que ingresa", 560, 900, p=2, dt=14),
    L_archivo(1450, 800, w=600, c=0, dt=10)],
   cam=[dict(x=960, y=540, z=1.0)], clips=[SALA], fuente=BF)

LZ(4, [(4, 0), (4, "¿Y quién lo paga"), (4, "La respuesta"), (4, "Y no te va a gustar")], [
    L_titulo("¿Cómo se sostiene un gimnasio de *25 € al mes* que apenas gana dinero?", 140, 260, a="i", tam=72, ancho=1100, marca=0, dtMarca=40),
    L_rotulo("¿Y quién lo paga de verdad?", 144, 520, a="i", p=1, tam=70, color="rojo"),
    L_foto("g_periodico", 1520, 800, 560, p=2),
    L_texto("dos economistas · hace 20 años", 1520, 870, p=2, dt=10),
    L_nota("y no te va a gustar", 560, 800, p=2, dt=45, tam=72)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=2, x=1000, y=560, z=1.0, dur=24)])

# ============================================================ 5-16 · parte 1: el estudio
capitulo(5, 1, "Pagar por *no ir*", "Un estudio de 2006", PAPELES)

LZ((5, "publicaron un estudio"), [(5, "publicaron un estudio"), (5, "Lo titularon")], [
    L_recorte("DellaVigna y Malmendier: «*Pagar por no ir* al gimnasio»", 820, 470, w=1100, tam=66, marca=1, dtMarca=10, rot=-1.2,
              cabecera=HEM, fecha="2006", fuente="American Economic Review, vol. 96, n.º 3", lineas=3),
    pil("Una de las revistas de economía más prestigiosas", 820, 880, color="azul", dt=24, tam=34),
    L_archivo(1640, 820, w=440, c=0, dt=30)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=1, x=980, y=560, z=1.04, dur=30)], clips=[OFICINA], fuente=DV)

TICKS = sorted({210 + (j * 137) % 1080 for j in range(64)})
LZ(6, [(6, 0), (6, "Siete mil"), (6, "seguidos durante"), (6, "Cada vez que alguien")], [
    L_cifra("3", 300, 300, tam=200, color="azul", fija=True), L_texto("gimnasios de EE. UU.", 300, 430, dt=8),
    L_cifra("7.752", 880, 300, p=1, tam=200, color="rojo"), L_texto("socios", 880, 430, p=1, dt=8),
    L_cifra("3", 1460, 300, p=2, tam=200, color="azul", fija=True), L_texto("años, día a día", 1460, 430, p=2, dt=8),
    L_traza([[200, 720], [1300, 720]], p=2, dt=10, color="tinta", w=3, dur=24),
    [L_traza([[x, 700], [x, 740]], p=2, dt=14, color="tinta", w=3, dur=6) for x in (200, 567, 933, 1300)],
    [L_texto(t, x, 780, p=2, dt=20, tam=22) for t, x in (("año 1", 383), ("año 2", 750), ("año 3", 1117))],
    [L_traza([[x, 650], [x, 706]], p=3, dt=(x * 7) % 26, color="ama", w=3, dur=4) for x in TICKS],
    L_texto("cada raya, una pasada de tarjeta · ilustración", 750, 610, p=3, dt=24, tam=22),
    L_archivo(1610, 760, w=480, c=0, p=3)],
   cam=[dict(x=960, y=540, z=1.0)], clips=[TPV], fuente=DV)

# la tabla cuota frente a uso real (planos 7-9, mismas coordenadas)
TX, TY, TW, TH = 140, 300, 480, 150


def celda(c, r):
    return TX + TW * c + TW // 2, TY + TH * r + TH // 2


def tabla_cuota(p=0, dt=0):
    return [L_tabla(TX, TY, 3, 3, TW, TH, p=p, dt=dt, color="texto", w=3),
            [L_rotulo(t, *celda(0, r), p=p, dt=dt + 12, tam=40, color="texto") for r, t in enumerate(("Lo que pagas", "Visitas al mes", "Cada visita"))]]


def cuota_mensual(p=0, dt=0, d2=0):
    return [pil("Cuota mensual", celda(1, 0)[0], 240, p=p, dt=dt, color="rojo", tam=40),
            L_rotulo("≈ 60 € al mes", *celda(1, 0), p=p, dt=dt + 10, tam=50),
            L_rotulo("4,3", *celda(1, 1), p=p + d2, dt=dt, tam=70, color="ama")]


def bono(p=0, dt=0, d2=0):
    return [pil("Bono de 10 usos", celda(2, 0)[0], 240, p=p, dt=dt, color="azul", tam=40),
            L_rotulo("≈ 8,60 € la visita", *celda(2, 0), p=p, dt=dt + 10, tam=40),
            L_texto("pagas solo cuando vas", *celda(2, 1), p=p, dt=dt + 16),
            L_rotulo("≈ 8,60 €", *celda(2, 2), p=p + d2, dt=dt, tam=80, color="azul")]


LZ(7, [(7, 0), (7, "Los socios que pagaban"), (7, "fueron de media")], [
    L_archivo(-1100, 560, w=1200, c=0),
    L_rotulo("Y descubrieron esto", -1100, 150, tam=70),
    tabla_cuota(p=1),
    cuota_mensual(p=1, dt=14, d2=1),
    L_archivo(1390, 880, w=380, c=1, p=1, dt=24)],
   cam=[dict(x=-1100, y=540, z=1.0), dict(p=1, x=960, y=520, z=1.0, dur=30)], clips=[CINTA, (CLASE, 1)], fuente=DVC)

LZ(8, [(8, 0), (8, "Y el mismo gimnasio"), (8, "Unos ocho euros")], [
    tabla_cuota(dt=QUIETO), cuota_mensual(dt=QUIETO),
    L_rotulo("≈ 15 €", *celda(1, 2), tam=80, color="rojo", dt=6),
    bono(p=1, d2=1),
    L_circulo(TX + TW * 2, celda(1, 2)[1], 440, 66, p=2, dt=12, color="ama"),
    L_archivo(1390, 880, w=380, c=0, dt=QUIETO)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=960, y=540, z=1.03, dur=24)], clips=[CLASE], fuente=DVC)

LZ(9, [(9, 0), (9, "El ochenta"), (9, "De media, pagaron")], [
    tabla_cuota(dt=QUIETO), cuota_mensual(dt=QUIETO), bono(dt=QUIETO), L_rotulo("≈ 15 €", *celda(1, 2), tam=80, color="rojo", dt=QUIETO),
    L_nota("haz la cuenta", 960, 900, tam=64),
    L_archivo(1390, 880, w=380, c=0, dt=QUIETO),
    [disco(380 + 110 * j, 1300, 40, "rojo" if j < 8 else APAG, p=1, dt=3 * j) for j in range(10)],
    L_cifra("80 %", 1560, 1290, p=1, tam=180, color="rojo"),
    L_texto("de los socios mensuales habría ahorrado pagando por día", 1000, 1420, p=1, dt=14),
    L_cifra("+70 %", 640, 1620, p=2, tam=160, color="ama", fija=True),
    L_texto("pagaron de más, de media, frente a ir sueltos", 640, 1730, p=2, dt=10),
    L_foto("g_monedas", 1560, 1800, 150, p=2, dt=6)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=1, x=960, y=1480, z=1.0, dur=30)], clips=[CLASE], fuente=DV)

LZ(10, [(10, 0), (10, "Y de esos")], [
    L_rotulo("Lo que dejó cada socio", 140, 170, a="i", tam=70),
    L_texto("en toda su afiliación · al cambio actual, aproximado", 144, 245, a="i", dt=10),
    L_barra(520, 420, 900, etiqueta="Pagado", valor="≈ 1.200 €", color="azul", dt=10),
    L_barra(520, 560, 386, p=1, etiqueta="De más", valor="≈ 515 €", color="rojo"),
    L_archivo(960, 850, w=520, c=0, dt=20)],
   cam=[dict(x=960, y=540, z=1.0)], clips=[DATAFONO], fuente=DVC)

LZ(11, [(11, 0), (11, "Al apuntarse"), (11, "Fueron cuatro"), (11, "Menos de la mitad")], [
    L_texto("visitas al mes", 200, 230, a="i"),
    L_traza([[200, 260], [200, 900], [1300, 900]], color="texto", w=3, dur=20),
    [L_texto(str(v), 180, 900 - 60 * v, a="d", tam=20, dt=10) for v in (0, 5, 10)],
    L_traza([[200, 330], [1300, 330]], p=1, color="azul", w=6, dur=24),
    L_rotulo("Lo que creían: 9,5", 230, 290, a="i", p=1, dt=10, tam=48, color="azul"),
    L_traza([[200, 650], [1300, 650]], p=2, color="rojo", w=6, dur=24),
    L_rotulo("Lo que fueron: 4,17", 230, 610, a="i", p=2, dt=10, tam=48, color="rojo"),
    L_flecha([[1200, 350], [1200, 628]], p=3, color="ama", w=5),
    L_nota("menos de la mitad", 1170, 500, a="d", p=3, dt=10, tam=56, color="ama"),
    L_archivo(1620, 560, w=500, c=0, dt=10)],
   cam=[dict(x=960, y=560, z=1.0)], clips=[MUJER], fuente=DV)

LZ(12, [(12, 0), (12, "Cuando firmamos"), (12, "Pagamos por la persona")], [
    pil("Exceso de confianza", 140, 200, a="i", color="ama", tam=48),
    L_archivo(1480, 520, w=760, c=0, dt=6),
    L_rotulo("No pagamos por quien somos", 140, 420, a="i", p=1, tam=44, color="texto"),
    L_titulo("Pagamos por quien *creemos que vamos a ser*", 140, 680, a="i", p=2, tam=66, ancho=900, marca=2, dtMarca=20)],
   cam=[dict(x=960, y=540, z=1.0)], clips=[ESPEJO], fuente=DV)

# la curva de un socio (ilustracion con las medias del estudio)
CURVA = [(260, 430), (380, 470), (500, 560), (620, 600), (740, 690), (860, 750), (980, 820)]
RECIBOS = [260 + 60 * j for j in range(20)]


def curva(p=0, dt=0, sale=None):
    return [L_traza([[200, 360], [200, 820], [1500, 820]], p=p, dt=dt, color="texto", w=3, dur=16, sale=sale),
            L_texto("visitas", 214, 340, a="i", p=p, dt=dt + 6, tam=20, sale=sale),
            L_traza([list(q) for q in CURVA], p=p, dt=dt + 10, color="azul", w=6, dur=30, sale=sale),
            L_rotulo("Alta", 260, 380, p=p, dt=dt + 8, tam=40, color="azul", sale=sale),
            L_traza([[980, 400], [980, 960]], p=p, dt=dt + 36, color="tinta", w=2, dur=12, sale=sale),
            L_rotulo("Última visita", 980, 360, p=p, dt=dt + 40, tam=36, sale=sale),
            L_texto("recibos", 236, 920, a="d", p=p, dt=dt + 10, tam=20, sale=sale)]


LZ(13, [(13, 0), (13, "y el día en que"), (13, "dos coma treinta"), (13, "Más de dos meses")], [
    curva(),
    [disco(x, 920, 14, "azul", dt=12 + 2 * j) for j, x in enumerate(RECIBOS) if x <= 980],
    L_traza([[1400, 400], [1400, 960]], p=1, color="rojo", w=3, dur=12),
    L_rotulo("Baja", 1400, 360, p=1, dt=6, tam=40, color="rojo"),
    caja(984, 400, 1396, 820, color="rojo", op=0.18, p=2),
    L_rotulo("2,31 meses", 1190, 560, p=2, dt=6, tam=72, color="ama"),
    L_texto("de media, entre la última visita y la baja", 1190, 640, p=2, dt=14, tam=20),
    [disco(x, 920, 14, "rojo", p=3, dt=3 * j) for j, x in enumerate(x for x in RECIBOS if 980 < x <= 1400)],
    L_nota("pagando sin ir", 1190, 1000, p=3, dt=12, tam=56),
    L_texto("ilustración con las medias del estudio", 200, 1040, a="i", dt=30, tam=20),
    L_archivo(1700, 600, w=300, c=0, dt=20)],
   cam=[dict(x=960, y=600, z=1.0)], clips=[RINDE], fuente=DV + " · curva: ilustración")

LZ(14, [(14, 0), (14, "Los socios mensuales"), (14, "tenían un diecisiete"), (14, "Pagaban por la libertad")], [
    L_rotulo("Un detalle casi cómico", 960, 150, tam=70),
    pil("Cuota mensual", 520, 300, p=1, color="rojo", tam=48),
    L_texto("pagaban más para poder irse cuando quisieran", 520, 370, p=1, dt=10),
    pil("Contrato anual", 1400, 300, p=1, dt=14, color="azul", tam=48),
    L_texto("firmaron por un año", 1400, 370, p=1, dt=22),
    L_foto("g_movil", 520, 720, 170, p=1, dt=6),
    L_foto("g_escritura", 1400, 700, 380, p=1, dt=20),
    L_cifra("+17 %", 520, 860, p=2, tam=130, color="rojo", fija=True),
    L_texto("más probabilidad de seguir apuntados al cabo de un año", 960, 970, p=2, dt=10),
    L_nota("pagaban por irse… y no se iban", 1400, 850, p=3, tam=52)],
   cam=[dict(x=960, y=540, z=1.0)], fuente=DV)

LZ(15, [(15, 0), (15, "y el propósito"), (15, "Y hay un dato")], [
    L_texto("El estudio empieza citando…", 140, 220, a="i"),
    L_titulo("«El diario de *Bridget Jones*»", 140, 340, a="i", tam=84, marca=0, dtMarca=30, italica=True),
    pil("Su propósito de Año Nuevo: ir al gimnasio", 144, 520, a="i", p=1, color="ama", tam=40),
    L_archivo(1440, 780, w=640, c=0, p=1, dt=6)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=2, x=1000, y=580, z=1.04, dur=30)], clips=[BARRA], fuente=DV)

LZ((15, "Según un estudio"), [(15, "Según un estudio"), (15, "el ochenta y ocho"), (16, 0), (16, "Tómalo")], [
    L_texto("Richard Wiseman · Universidad de Bristol · unas 3.000 personas", 760, 200),
    L_cifra("88 %", 760, 420, p=1, tam=240, color="rojo"),
    L_texto("de los propósitos de Año Nuevo fracasa", 760, 570, p=1, dt=10),
    L_barra(360, 700, 1056, p=1, dt=10, color="rojo", h=56),
    L_barra(1424, 700, 136, p=1, dt=30, color=APAG, h=56),
    pil("Ojo: no se publicó en una revista científica", 960, 860, p=2, color="ama", tam=40),
    L_nota("con cautela", 960, 950, p=2, dt=60, tam=60, color="ama"),
    L_archivo(1620, 380, w=420, c=0, dt=10)],
   cam=[dict(x=960, y=540, z=1.0)], clips=[CINTA_METRICA], fuente="Richard Wiseman, Universidad de Bristol (2007) · sin revista científica")

# ============================================================ 17-24 · parte 2: el low cost de hoy
capitulo(17, 2, "El low cost *de hoy*", "Basic-Fit", GRUPO)

LZ(18, [(18, 0), (18, "y cinco coma ocho")], [
    L_rotulo("Basic-Fit · final de 2025", 960, 150, tam=60),
    L_cifra("2.151", 500, 420, tam=200, color="azul"), L_texto("clubes", 500, 550, dt=10),
    L_cifra("5,8 M", 1420, 420, p=1, tam=200, color="rojo"), L_texto("socios", 1420, 550, p=1, dt=10),
    L_foto("g_globo", 960, 1010, 260, dt=10)],
   cam=[dict(x=960, y=540, z=1.0)], fuente=BF)

MX0, MY0, MK = 500, 560, 52
FRANCIA = [(-1.8, 43.38), (-1.4, 43.05), (-0.7, 42.85), (0.7, 42.85), (1.45, 42.45), (2.2, 42.43), (3.18, 42.43), (3.1, 43.1), (4.0, 43.5),
           (5.0, 43.35), (6.2, 43.1), (7.5, 43.78), (7.0, 44.2), (6.9, 45.1), (6.8, 46.0), (6.1, 46.4), (7.0, 47.5), (7.6, 47.6), (8.2, 48.9),
           (6.4, 49.5), (4.8, 50.1), (4.2, 50.3), (2.5, 51.1), (1.6, 50.9), (1.6, 50.2), (0.2, 49.7), (-1.2, 49.7), (-1.9, 48.7), (-3.0, 48.8),
           (-4.7, 48.5), (-4.4, 47.9), (-2.5, 47.3), (-2.2, 46.9), (-1.2, 46.2), (-1.2, 45.1), (-1.4, 44.2), (-1.8, 43.38)]
ES_C, FR_C = geo(-3.7, 40.0, MX0, MY0, MK), geo(2.4, 46.8, MX0, MY0, MK)
LZ((18, "En España tiene"), [(18, "En España tiene"), (18, "veintiuno más"), (18, "Aun así"), (18, "ochocientos noventa")], [
    L_mapa_espana(MX0, MY0, MK, tierra=TIERRA, color="texto"),
    L_cifra("230", ES_C[0], ES_C[1] - 30, tam=120, color="azul", dt=20),
    L_texto("clubes propios en España", ES_C[0], ES_C[1] + 50, dt=30),
    pil("+21 en un año", ES_C[0], ES_C[1] + 130, p=1, color="azul", tam=34),
    L_mancha([geo(a, b, MX0, MY0, MK) for a, b in FRANCIA], p=2, color=TIERRA),
    L_traza([geo(a, b, MX0, MY0, MK) for a, b in FRANCIA], p=2, color="texto", w=3, dur=40),
    L_cifra("893", FR_C[0], FR_C[1] - 30, p=3, tam=130, color="rojo"),
    L_texto("clubes en Francia · septiembre de 2025", FR_C[0], FR_C[1] + 60, p=3, dt=10),
    L_texto("según Investing.com", FR_C[0], FR_C[1] + 96, p=3, dt=16, tam=20),
    L_foto("g_tienda", 1640, 1000, 300, p=2, dt=20)],
   cam=[dict(x=860, y=830, z=1.25), dict(p=2, x=1000, y=600, z=0.95, dur=34)],
   fuente=BF + " · Investing.com, 17-10-2025")

LZ(19, [(19, 0), (19, "veintinueve"), (19, "y treinta y cuatro"), (20, "No es al mes"), (20, "Es cada cuatro")], [
    L_texto("Los tres planes de su web española", 340, 210, a="i"),
    L_barra(340, 340, 650, color="azul", valor="24,99 €", dt=6),
    L_barra(340, 480, 780, p=1, color="azul", valor="29,99 €"),
    L_barra(340, 620, 910, p=2, color="azul", valor="34,99 €"),
    pil("al mes", 520, 830, p=3, color=APAG, tinta="tinta", tam=52),
    tacha(520, 830, p=3, dt=10, s=44),
    pil("cada 4 semanas", 960, 830, p=4, color="ama", tam=60),
    L_foto("g_movil", 1720, 1000, 260, dt=10)],
   cam=[dict(x=960, y=540, z=1.0)], fuente=WEB)

YX, YW = 220, 1440
LZ(21, [(21, 0), (21, "Tiene trece"), (21, "Con el plan más barato")], [
    L_texto("un año en 12 meses", YX, 260, a="i"),
    fila(YX, 300, 12, YW, 100, hueco=12, color="azul", dt=4, ritmo=2),
    L_texto("un año en periodos de 4 semanas", YX, 480, a="i", p=1),
    fila(YX, 520, 13, YW, 100, hueco=10, color=APAG, p=1, dt=4, ritmo=3, ultimo="rojo"),
    L_rotulo("13", YX + YW * 12.5 / 13 - 5, 570, p=1, dt=44, tam=56, color=OSC),
    L_rotulo("13 × 24,99 € = 324,87 € al año", YX, 780, a="i", p=2, tam=64, color="rojo"),
    L_rotulo("12 × 24,99 € = 299,88 €", YX, 880, a="i", p=2, dt=16, tam=56, color="texto"),
    L_archivo(1560, 850, w=400, c=0, dt=20)],
   cam=[dict(x=960, y=560, z=1.0)], clips=[DATAFONO], fuente=WEB + " · cuenta nuestra")

X13 = round(YX + YW * 12.5 / 13 - 5)
LZ(22, [(22, 0), (22, "Pero el resultado"), (22, "hay un recibo")], [
    L_texto("un año en 12 meses", YX, 260, a="i", dt=QUIETO), fila(YX, 300, 12, YW, 100, hueco=12, color="azul", dt=QUIETO),
    L_texto("un año en periodos de 4 semanas", YX, 480, a="i", dt=QUIETO),
    fila(YX, 520, 13, YW, 100, hueco=10, color=APAG, dt=QUIETO, ultimo="rojo"),
    L_rotulo("13", X13, 570, dt=QUIETO, tam=56, color=OSC),
    L_rotulo("13 × 24,99 € = 324,87 € al año", YX, 780, a="i", tam=64, color="rojo", dt=QUIETO, sale=1),
    L_rotulo("12 × 24,99 € = 299,88 €", YX, 880, a="i", tam=56, color="texto", dt=QUIETO, sale=1),
    pil("Es nuestra cuenta, no un dato de la empresa", 960, 140, color="ama", tam=36, dt=6, sale=1),
    L_archivo(2080, 780, w=360, c=0, p=1, dt=10),
    L_nota("el recibo n.º 13: ≈ 25 €", X13, 720, p=2, tam=50, color="ama"),
    L_circulo(X13, 570, 80, 70, p=2, dt=10, color="ama")],
   cam=[dict(x=960, y=560, z=1.0), dict(p=1, x=X13 + 60, y=640, z=1.5, dur=34)], clips=[CUOTA], fuente=WEB + " · cuenta nuestra")

TL0, TL1 = 300, 1500          # linea de 52 semanas
SEM = (TL1 - TL0) / 52


def entrada(dt=0, p=0, quieto=False):
    q = dict(dt=QUIETO) if quieto else {}
    return [L_titulo("La puerta de entrada, *pensada para atarte*", 140, 170, a="i", tam=64, marca=0, dtMarca=30, **(q or dict(dt=dt))),
            L_foto("g_escritura", 1620, 400, 380, **(q or dict(dt=dt + 10)))]


LZ(23, [(23, 0), (23, "El primer periodo"), (23, "pero solo si"), (23, "Con él, la permanencia")], [
    entrada(),
    L_traza([[TL0, 620], [TL1 + 140, 620]], p=1, color="texto", w=2, dur=20),
    caja(TL0, 590, round(TL0 + 4 * SEM), 650, color="ama", p=1, dt=10),
    L_rotulo("9,99 €", TL0 + 46, 540, p=1, dt=14, tam=48, color="ama"),
    L_texto("primer periodo", TL0 + 46, 690, p=1, dt=18, tam=20),
    pil("Solo con contrato anual", 760, 400, p=2, color="rojo", tam=40),
    L_barra(round(TL0 + 4 * SEM), 620, round(48 * SEM), p=3, color="azul", h=60),
    L_rotulo("Permanencia mínima: 52 semanas", 900, 740, p=3, dt=16, tam=44, color="azul")],
   cam=[dict(x=960, y=540, z=1.0)], fuente=WEB)

LZ(24, [(24, 0), (24, "A eso súmale")], [
    entrada(quieto=True),
    L_traza([[TL0, 620], [TL1 + 140, 620]], color="texto", w=2, dt=QUIETO),
    caja(TL0, 590, round(TL0 + 4 * SEM), 650, color="ama", dt=QUIETO),
    L_rotulo("9,99 €", TL0 + 46, 540, tam=48, color="ama", dt=QUIETO),
    L_texto("primer periodo", TL0 + 46, 690, tam=20, dt=QUIETO),
    pil("Solo con contrato anual", 760, 400, color="rojo", tam=40, dt=QUIETO),
    L_barra(round(TL0 + 4 * SEM), 620, round(48 * SEM), color="azul", h=60, dt=QUIETO),
    L_rotulo("Permanencia mínima: 52 semanas", 900, 740, tam=44, color="azul", dt=QUIETO),
    caja(TL1, 590, round(TL1 + 4 * SEM), 650, color="rojo", dt=6),
    L_rotulo("+4 semanas de aviso", TL1 + 46, 540, dt=12, tam=40, color="rojo"),
    caja(170, 590, 270, 650, color="ama", p=1),
    L_rotulo("Inscripción", 210, 466, p=1, dt=6, tam=34, color="ama"),
    L_rotulo("4,99 – 19,99 €", 240, 830, p=1, dt=12, tam=48, color="ama"),
    L_texto("según el plan", 240, 890, p=1, dt=18, tam=20)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=1, x=920, y=560, z=1.0, dur=24)], fuente=WEB)

# ============================================================ 25-33 · parte 3: un club por dentro
capitulo(25, 3, "Un club *por dentro*", "Basic-Fit no publica las cuentas de cada club: estimación nuestra", VESTUARIO)

LZ(26, [(26, 0), (26, "Un año antes"), (26, "Más socios")], [
    L_texto("el mismo club", 550, 230),
    club(200, 270, 900, 860),
    rejilla(316, 330, 100, "azul", paso=52, r=16, dt=10, ritmo=2),
    [disco(316 + 52 * (j % 10), 330 + 52 * (j // 10), 16, "rojo", p=1, dt=10 + 3 * (j - 93)) for j in range(93, 100)],
    L_cifra("2.902", 1420, 300, tam=150, color="azul"), L_texto("socios por club propio · 2025", 1420, 400, dt=10),
    L_rotulo("2024: 2.701", 1420, 500, p=1, tam=52, color="texto"),
    L_archivo(1420, 760, w=500, c=0, dt=20),
    L_nota("más socios, el mismo espacio", 1420, 980, p=2, tam=54),
    L_texto("cada punto ≈ 29 socios", 550, 920, dt=30, tam=20)],
   cam=[dict(x=960, y=560, z=1.0)], clips=[CLASE], fuente=QU)

LZ(27, [(27, 0), (27, "Eso son")], [
    L_cifra("2.902", 430, 380, tam=130, color="azul", fija=True), L_texto("socios", 430, 470),
    L_rotulo("×", 690, 380, tam=90, color="texto", dt=6),
    L_cifra("24,91 €", 980, 380, tam=130, color="azul", fija=True, dt=8), L_texto("al mes, de media", 980, 470, dt=8),
    L_rotulo("×", 1270, 380, tam=90, color="texto", dt=14),
    L_cifra("12", 1460, 380, tam=130, color="azul", fija=True, dt=16), L_texto("meses", 1460, 470, dt=16),
    L_cifra("≈ 867.000 €", 860, 720, p=1, tam=170, color="rojo"),
    L_texto("al año por club · estimación nuestra", 860, 840, p=1, dt=10),
    L_foto("g_monedas", 1640, 1000, 160, p=1, dt=6)],
   cam=[dict(x=960, y=540, z=1.0)], fuente=BF + " · estimación nuestra")

LZ(28, [(28, 0), (28, "Repartido entre")], [
    caja(300, 380, 460, 900, color="azul", dt=6), L_rotulo("≈ 867.000 €", 380, 330, tam=44, color="azul", dt=10),
    L_traza([[220, 900], [800, 900]], color="texto", w=3, dur=16),
    L_texto("por club y año", 510, 950, dt=12),
    L_texto("ingresos", 380, 870, dt=14, tam=20, color=OSC),
    L_archivo(1400, 300, w=560, c=0, dt=6),
    L_texto("Alquiler de todos sus clubes · 2025", 1400, 540, dt=10),
    L_cifra("295 M€", 1400, 650, tam=120, color="azul", fija=True, dt=14),
    L_texto("÷ unos 1.700 clubes propios", 1400, 770, p=1),
    L_cifra("≈ 172.000 €", 1400, 880, p=1, dt=8, tam=110, color="rojo", fija=True),
    L_texto("por local", 1400, 970, p=1, dt=14),
    caja(540, 797, 700, 900, color="rojo", p=1, dt=24), L_rotulo("≈ 172.000 €", 620, 750, p=1, dt=28, tam=44, color="rojo"),
    L_texto("alquiler", 620, 870, p=1, dt=30, tam=20, color=OSC)],
   cam=[dict(x=960, y=560, z=1.0)], clips=[ALQUILER], fuente=BF + " · estimación nuestra")

LZ(29, [(29, 0), (29, "un club funciona"), (30, 0), (30, "De sus más")], [
    L_rotulo("¿Cuánta gente trabaja ahí?", 960, 140, tam=64),
    L_archivo(960, 520, w=900, c=0, dt=4),
    L_cifra("3", 2440, 330, p=1, tam=220, color="ama", fija=True),
    [disco(2300 + 140 * j, 560, 50, "ama", p=1, dt=8 + 4 * j) for j in range(3)],
    L_texto("empleados a jornada completa", 2440, 680, p=1, dt=14),
    L_texto("por club · según la empresa", 2440, 720, p=1, dt=18, tam=20),
    L_texto("socios por club: casi 2.900", 3252, 250, p=2),
    rejilla(3000, 300, 100, "azul", p=2, dt=4, ritmo=2),
    L_texto("cada punto ≈ 29 socios", 3252, 860, p=2, dt=20, tam=20),
    pil("Más de 9.000 empleados: el 91 % trabaja en los clubes", 2860, 970, p=3, color="rojo", tam=36)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=1, x=2860, y=560, z=1.0, dur=34)], clips=[RECEP], fuente=BF)

LZ(31, [(31, 0), (31, "El alquiler, las máquinas"), (31, "Tu ausencia"), (31, "Pero tu recibo")], [
    L_rotulo("La clave del modelo", 960, 90, tam=56, color="ama"),
    L_archivo(500, 330, w=640, c=0, dt=4), L_texto("si vas todos los días", 500, 550, dt=10),
    L_archivo(1420, 330, w=640, c=1, p=1), L_texto("si no vas nunca", 1420, 550, p=1, dt=6),
    L_rotulo("≈", 960, 330, tam=140, color="ama", p=1, dt=12),
    [pil(t, x, 680, p=1, dt=20 + 6 * j, color="azul", tam=40) for j, (t, x) in enumerate((("Alquiler", 450), ("Máquinas", 770), ("Luz", 1060), ("3 empleados", 1380)))],
    L_texto("cuestan casi lo mismo", 960, 760, p=1, dt=44),
    L_nota("tu ausencia apenas le cuesta nada", 960, 860, p=2, tam=52),
    pil("Pero tu recibo entra igual", 960, 970, p=3, color="rojo", tam=44)],
   cam=[dict(x=960, y=550, z=1.0)], clips=[CINTA, (VACIA, 1)])

LZ(32, [(32, 0), (32, "ocupa sitio"), (32, "El que se apuntó"), (32, "solo deja dinero")], [
    L_archivo(560, 420, w=760, c=0),
    pil("Desgasta las máquinas", 560, 720, color="azul", tam=40, dt=10),
    pil("Ocupa sitio", 560, 810, p=1, color="azul", tam=40),
    pil("Llena el vestuario", 560, 900, p=1, dt=12, color="azul", tam=40),
    L_texto("el que entrena cinco días a la semana", 560, 170, dt=6),
    L_texto("el que se apuntó en enero y no ha vuelto", 1450, 360, p=2),
    L_foto("g_monedas", 1450, 760, 170, p=2, dt=6),
    pil("Solo deja dinero", 1450, 860, p=3, color="ama", tam=52)],
   cam=[dict(x=960, y=540, z=1.0)], clips=[BANCA])

LZ(33, [(33, 0), (33, "sus clubes maduros")], [
    L_rotulo("Funciona", 140, 180, a="i", tam=80, color="ama"),
    L_cifra("31 %", 560, 500, p=1, tam=260, color="rojo"),
    L_texto("al año sobre lo invertido", 560, 670, p=1, dt=10),
    L_texto("clubes maduros · según Basic-Fit", 560, 720, p=1, dt=14, tam=20),
    L_archivo(1400, 540, w=760, c=0, dt=6)],
   cam=[dict(x=960, y=540, z=1.0)], clips=[REMO], fuente=BF)

# ============================================================ 34-39 · parte 4: crecer cuesta
capitulo(34, 4, "Crecer *cuesta*", "¿Por qué gana tan poco?", OBRA)

LZ((35, "En dos mil veinticinco invirtió"), [(35, "En dos mil veinticinco invirtió"), (35, "Sus ingresos"), (36, 0), (36, "Si se cuentan")], [
    L_rotulo("Basic-Fit · 2025", 140, 170, a="i", tam=64),
    L_archivo(1560, 250, w=460, c=0, dt=10),
    L_barra(600, 380, 248, etiqueta="Inversión", valor="775 M€", color="azul", dt=4),
    L_barra(600, 520, 455, p=1, etiqueta="Ingresos", valor="1.420,5 M€", color="azul"),
    pil("+17 %", 1420, 520, a="i", p=1, dt=24, color="ama", tam=40),
    L_barra(600, 660, 356, p=2, etiqueta="Deuda neta", valor="1.113 M€", color="rojo"),
    L_barra(600, 800, 975, p=3, etiqueta="Con alquileres", valor="3.048 M€", color="rojo"),
    L_texto("deuda contando los alquileres comprometidos", 604, 870, a="i", p=3, dt=20, tam=20)],
   cam=[dict(x=960, y=540, z=1.0)], clips=[BANCO], fuente=BF)

LZ(37, [(37, 0), (37, "No cuántas veces"), (37, "Cuánto tiempo")], [
    L_texto("con un margen del 1 % y esa deuda…", 140, 200, a="i"),
    L_rotulo("Un número que vale oro", 140, 300, a="i", tam=80, color="ama"),
    L_rotulo("Cuántas veces vas", 140, 520, a="i", p=1, tam=60, color="texto"),
    L_traza([[124, 520], [690, 520]], p=1, dt=14, color="rojo", w=7, dur=10),
    L_titulo("Cuánto tiempo *sigues pagando*", 140, 700, a="i", p=2, tam=80, marca=2, dtMarca=20),
    L_foto("g_reloj", 1600, 900, 360, dt=8)],
   cam=[dict(x=960, y=540, z=1.0)])

LZ(38, [(38, 0), (38, "En dos mil veinticinco"), (38, "Un mes más"), (38, "Multiplícalo")], [
    L_texto("meses que sigue apuntado un socio, de media", 300, 270, a="i"),
    L_rotulo("2024", 270, 380, a="d", tam=40, color="texto"),
    fila(300, 356, 23, 23 * 56, 48, hueco=8, color="azul", dt=6, ritmo=1),
    L_rotulo("23 meses", 1620, 380, a="i", dt=34, tam=44, color="azul"),
    L_rotulo("2025", 270, 540, a="d", p=1, tam=40, color="texto"),
    fila(300, 516, 24, 24 * 56, 48, hueco=8, color="azul", p=1, ritmo=1, ultimo="rojo"),
    L_rotulo("24", 1676, 540, a="i", p=1, dt=30, tam=44, color="rojo"),
    L_circulo(1612, 540, 50, 46, p=2, color="ama"),
    L_nota("un mes más por socio", 1500, 640, p=2, dt=8, tam=48, color="ama"),
    L_rotulo("+1 mes × 4,82 M socios × 24,91 € al mes", 300, 790, a="i", p=3, tam=48, color="ama"),
    L_texto("socios en sus clubes propios · ingreso medio por socio", 304, 860, a="i", p=3, dt=12, tam=20),
    L_archivo(1650, 860, w=400, c=0, dt=20)],
   cam=[dict(x=960, y=560, z=1.0)], clips=[TPV], fuente=BF)

LZ(39, [(39, 0), (39, "Es el socio que se da")], [
    L_texto("para Basic-Fit, el gran enemigo…", 560, 220),
    pil("El socio que no va", 560, 400, color=APAG, tinta="tinta", tam=52, dt=6),
    L_traza([[260, 400], [860, 400]], p=1, color="rojo", w=8, dur=12),
    pil("El socio que se da de baja", 560, 600, p=1, dt=6, color="rojo", tam=60),
    L_archivo(1460, 520, w=640, c=0, dt=10)],
   cam=[dict(x=960, y=540, z=1.0)], clips=[CUOTA])

# ============================================================ 40-51 · parte 5: la pelea
capitulo(40, 5, "La pelea *por los gimnasios*", "Fondos y franquicias", CUERDAS)

LZ((40, "ciento sesenta millones"), [(40, "ciento sesenta millones"), (40, "y hasta quince"), (40, "Cléver Fit tenía"), (40, "Casi todos")], [
    L_recorte("Basic-Fit compra la alemana *Clever Fit*", 760, 420, w=980, tam=68, marca=0, dtMarca=30, rot=-1.4,
              cabecera=HEM, fecha="27 oct. 2025", fuente="Investing.com · EuropeActive · Brussels Times", lineas=2),
    L_cifra("160 M€", 1560, 330, tam=120, color="azul", fija=True, dt=20), L_texto("al contado", 1560, 420, dt=26),
    L_rotulo("+ hasta 15 M€", 1560, 530, p=1, tam=56, color="ama"), L_texto("en tres años", 1560, 590, p=1, dt=8),
    L_rotulo("493 clubes · 7 países", 1300, 1240, p=2, tam=64),
    rejilla(380, 1150, 100, APAG, p=2, dt=6, ritmo=2),
    L_texto("cada punto ≈ 5 clubes", 632, 1720, p=2, dt=20, tam=20),
    rejilla(380, 1150, 92, "azul", p=3, ritmo=2),
    pil("Casi todos, franquicias", 1300, 1380, p=3, dt=10, color="azul", tam=44),
    L_texto("454 de 493", 1300, 1460, p=3, dt=18),
    L_foto("g_tienda", 1760, 1720, 220, p=2, dt=10)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=2, x=1000, y=1420, z=1.0, dur=34)],
   fuente="Investing.com · EuropeActive · Brussels Times")

LZ(41, [(41, 0), (41, "Y estudia franquiciar")], [
    L_foto("g_globo", 1500, 960, 360, dt=6),
    L_titulo("La mayor *franquicia de fitness* de Europa", 140, 300, a="i", tam=76, ancho=1000, marca=0, dtMarca=30),
    L_texto("estudia franquiciar su propia marca en", 144, 560, a="i", p=1),
    pil("Francia", 144, 650, a="i", p=1, dt=8, color="azul", tam=44),
    pil("Alemania", 400, 650, a="i", p=1, dt=14, color="azul", tam=44),
    pil("España", 690, 650, a="i", p=1, dt=20, color="rojo", tam=44)],
   cam=[dict(x=960, y=540, z=1.0)], fuente="Investing.com · EuropeActive · Brussels Times")

LZ((41, "Eso sí"), [(41, "Eso sí"), (41, "de cien a cincuenta")], [
    L_texto("aperturas propias previstas para 2026 · según el banco UBS", 960, 220),
    L_barra(520, 420, 1000, etiqueta="Antes", valor="100", color=APAG, dt=10),
    L_barra(520, 580, 500, p=1, etiqueta="Tras la compra", valor="50", color="rojo"),
    L_foto("g_tienda", 1540, 1000, 260, dt=16)],
   cam=[dict(x=960, y=540, z=1.0)], fuente="UBS vía Investing.com")

EX0, EY0, EK = 60, 60, 90
PORTUGAL = [(-8.87, 41.87), (-8.8, 41.2), (-8.65, 40.6), (-9.0, 39.8), (-9.45, 39.3), (-9.5, 38.75), (-8.9, 38.5), (-8.8, 38.0), (-8.85, 37.1),
            (-8.0, 37.0), (-7.4, 37.2), (-7.5, 37.6), (-7.0, 38.0), (-7.2, 38.6), (-7.0, 39.0), (-7.5, 39.6), (-6.9, 40.2), (-6.8, 41.0),
            (-6.2, 41.6), (-6.6, 41.95), (-7.4, 41.85), (-8.1, 42.05), (-8.87, 41.87)]
MAD = geo(-3.7, 40.2, EX0, EY0, EK)
LZ(42, [(42, 0), (42, "el negocio del fitness"), (42, "Hay unos siete"), (42, "El dieciséis")], [
    L_mapa_espana(EX0, EY0, EK, tierra=TIERRA, color="texto"),
    L_rotulo("Y en España…", 1580, 200, tam=56),
    L_cifra("3.235 M€", MAD[0], MAD[1], p=1, tam=120, color="ama"),
    L_texto("movió el fitness en 2025", MAD[0], MAD[1] + 90, p=1, dt=10),
    L_foto("g_cola", 1600, 470, 560, p=2),
    L_rotulo("≈ 7 millones", 1600, 560, p=2, dt=10, tam=56),
    L_texto("de abonados", 1600, 625, p=2, dt=16),
    L_barra(1340, 720, 520, p=3, color=APAG, h=50),
    L_barra(1340, 720, 86, p=3, dt=10, color="rojo", h=50),
    L_cifra("16,5 %", 1600, 840, p=3, dt=10, tam=100, color="rojo", fija=True),
    L_texto("de los mayores de 15 años", 1600, 920, p=3, dt=16)],
   cam=[dict(x=960, y=540, z=1.0)], fuente=EA)

LZ(43, [(43, 0), (43, "se quedan con"), (43, "Según la consultora"), (43, "Y las diez primeras")], [
    L_texto("las cadenas de gimnasios en España", 440, 210, a="i"),
    L_rotulo("Gimnasios", 410, 320, a="d", tam=40, color="texto"),
    caja(440, 290, 750, 350, color="rojo", dt=6), caja(750, 290, 1440, 350, dt=12),
    L_rotulo("31 % cadenas", 456, 320, a="i", dt=16, tam=34, color=OSC),
    L_rotulo("Abonados", 410, 470, a="d", p=1, tam=40, color="texto"),
    caja(440, 440, 1120, 500, color="rojo", p=1), caja(1120, 440, 1440, 500, p=1, dt=6),
    L_rotulo("68 % en cadenas", 456, 470, a="i", p=1, dt=10, tam=34, color=OSC),
    L_texto("cuota de mercado · 2024 · consultora DBK", 440, 640, a="i", p=2),
    L_barra(440, 740, 370, p=2, dt=6, etiqueta="5 primeras", valor="37 %", color="azul"),
    L_barra(440, 880, 542, p=3, etiqueta="10 primeras", valor="54,2 %", color="azul"),
    L_archivo(1540, 820, w=520, c=0, dt=10)],
   cam=[dict(x=960, y=540, z=1.0)], clips=[SUELO_ROJO], fuente=EA + " · DBK (2024)")

LZ(44, [(44, 0), (44, "acumularon"), (44, "En dos mil veintitrés")], [
    L_recorte("Las 15 grandes cadenas acumulan *más de 420 millones* de pérdidas entre 2020 y 2023", 760, 400, w=1100, tam=54,
              marca=1, dtMarca=10, rot=-1, cabecera=HEM, fecha="30 abr. 2026", fuente="Xataka", lineas=2),
    L_foto("g_persiana", 1640, 640, 360, dt=10),
    [disco(300 + 90 * j, 860, 30, "ama" if j < 5 else APAG, p=2, dt=3 * j) for j in range(15)],
    L_texto("en 2023, solo 5 de las 15 ganaron dinero", 930, 960, p=2, dt=20)],
   cam=[dict(x=960, y=540, z=1.0)], fuente="Xataka, 30-4-2026")

LZ(45, [(45, 0), (46, 0), (46, "compró en dos mil"), (46, "Y en dos mil veinticinco"), (46, "Y en abril")], [
    L_titulo("Y aun así, los fondos *se las pelean*", 960, 150, tam=72, marca=0, dtMarca=24),
    pil("VivaGym", 300, 560, p=1, color="rojo", tam=56),
    L_texto("de un fondo estadounidense", 300, 640, p=1, dt=10),
    L_traza([[460, 560], [1800, 560]], p=1, dt=16, color="texto", w=3, dur=24),
    L_punto(800, 560, p=2, pulso=False, color="azul"), L_rotulo("2024", 800, 490, p=2, tam=44, color="azul"),
    L_texto("Altafit y Smartfit", 800, 620, p=2, dt=8),
    L_punto(1200, 560, p=3, pulso=False, color="azul"), L_rotulo("2025", 1200, 490, p=3, tam=44, color="azul"),
    L_texto("otras siete cadenas", 1200, 620, p=3, dt=8),
    L_punto(1600, 560, p=4, pulso=False, color="rojo"), L_rotulo("Abril de 2026", 1600, 490, p=4, tam=44, color="rojo"),
    pil("Synergym", 1600, 640, p=4, dt=8, color="rojo", tam=44),
    L_texto("con el visto bueno", 1600, 715, p=4, dt=14), L_texto("de Competencia", 1600, 750, p=4, dt=16),
    L_foto("g_escritura", 960, 1000, 360, p=1, dt=20)],
   cam=[dict(x=960, y=540, z=1.0)], fuente="Xataka · El Español · Health Club Management")

LZ(47, [(47, 0), (47, "cerca de un millón"), (47, "y más de doscientos")], [
    L_mancha([geo(a, b, EX0, EY0, EK) for a, b in ESPANA], color="#2F5F66"),
    L_mancha([geo(a, b, EX0, EY0, EK) for a, b in PORTUGAL], color="#2F5F66", dt=8),
    L_traza([geo(a, b, EX0, EY0, EK) for a, b in ESPANA], color="texto", w=3, dur=40),
    L_traza([geo(a, b, EX0, EY0, EK) for a, b in PORTUGAL], color="texto", w=3, dur=30, dt=8),
    L_rotulo("VivaGym + Synergym", MAD[0], MAD[1], tam=56, dt=20),
    L_cifra("+450", 1580, 250, tam=110, color="ama", fija=True, dt=10), L_texto("clubes en España y Portugal", 1580, 330, dt=16),
    L_cifra("≈ 1 M", 1580, 460, p=1, tam=110, color="ama", fija=True), L_texto("de socios", 1580, 540, p=1, dt=6),
    L_cifra("+270 M€", 1580, 670, p=2, tam=110, color="ama", fija=True), L_texto("de facturación", 1580, 750, p=2, dt=6),
    L_archivo(1580, 920, w=380, c=0, dt=20)],
   cam=[dict(x=960, y=540, z=1.0)], clips=[AEREO], fuente="Xataka · El Español · Health Club Management")

MALAGA = geo(-4.42, 36.72, EX0, EY0, EK)
LZ(48, [(48, 0), (48, "Nació en Málaga")], [
    L_mapa_espana(EX0, EY0, EK, tierra=TIERRA, color="texto", dt=QUIETO),
    L_rotulo("¿Por qué Synergym?", 1610, 300, tam=50, sale=1),
    L_texto("mira sus números", 1610, 365, dt=10, sale=1),
    L_punto(*MALAGA, p=1),
    L_rotulo("Málaga", MALAGA[0], MALAGA[1] - 70, p=1, dt=6, tam=52),
    pil("Nace en 2013", MALAGA[0], MALAGA[1] - 150, p=1, dt=12, color="rojo", tam=36),
    L_archivo(1200, 960, w=360, c=0, p=1, dt=10)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=1, x=780, y=780, z=1.45, dur=34)], clips=[SPIN], fuente=SYN)

LZ(49, [(49, 0), (49, "un cuarenta y cuatro"), (49, "Y su beneficio"), (49, "En el último trimestre")], [
    L_rotulo("Synergym · 2025", 140, 170, a="i", tam=64),
    L_barra(520, 380, 722, etiqueta="Ingresos", valor="72,2 M€", color="azul", dt=6),
    pil("+44 %", 1540, 380, a="i", p=1, color="ama", tam=40),
    L_barra(520, 540, 271, p=2, etiqueta="Ebitda", valor="27,1 M€", color="ama"),
    L_texto("beneficio antes de amortizaciones e intereses", 524, 610, a="i", p=2, dt=10, tam=20),
    L_cifra("40 %", 620, 820, p=3, tam=170, color="rojo"),
    L_texto("de margen en el último trimestre", 620, 940, p=3, dt=10),
    L_archivo(1500, 800, w=520, c=0, dt=10)],
   cam=[dict(x=960, y=540, z=1.0)], clips=[YOGA], fuente=SYN)

LZ(50, [(50, 0), (50, "y cuotas de veinte"), (50, "Llegó a abrir"), (50, "Haciendo la división")], [
    L_cifra("160", 300, 280, tam=120, color="azul", fija=True), L_texto("clubes", 300, 360, dt=6),
    L_cifra("+300.000", 820, 280, tam=120, color="azul", fija=True, dt=8), L_texto("socios", 820, 360, dt=14),
    L_cifra("20 – 40 €", 1440, 280, p=1, tam=120, color="ama", fija=True), L_texto("de cuota al mes", 1440, 360, p=1, dt=6),
    fila(300, 520, 9, 9 * 90, 76, hueco=14, color=APAG, p=2, ritmo=3, ultimo="rojo"),
    L_texto("un gimnasio nuevo cada 9 días", 700, 650, p=2, dt=24),
    L_archivo(1560, 640, w=520, c=0, dt=10),
    L_texto("socios por club", 2900, 160, p=3, dt=10),
    L_rotulo("Basic-Fit: 2.902", 2500, 240, p=3, dt=10, tam=44, color="azul"),
    rejilla(2250, 300, 100, "azul", p=3, dt=12, ritmo=1),
    L_rotulo("Synergym: ≈ 1.875", 3300, 240, p=3, dt=10, tam=44, color="rojo"),
    rejilla(3050, 300, 65, "rojo", p=3, dt=12, ritmo=1),
    L_texto("cada punto ≈ 29 socios · división nuestra", 2900, 880, p=3, dt=30, tam=20)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=3, x=2900, y=540, z=1.0, dur=34)], clips=[SPIN], fuente=SYN + " · división nuestra")

LZ(51, [(51, 0), (51, "cuatro quedaban")], [
    L_texto("Synergym · último trimestre de 2025", 960, 200),
    [disco(330 + 140 * j, 440, 56, APAG, dt=2 * j) for j in range(10)],
    [L_rotulo("€", 330 + 140 * j, 440, dt=2 * j + 4, tam=56, color="tinta") for j in range(10)],
    [disco(330 + 140 * j, 440, 56, "ama", p=1, dt=4 * j) for j in range(4)],
    [L_rotulo("€", 330 + 140 * j, 440, p=1, dt=4 * j + 2, tam=56, color=OSC) for j in range(4)],
    L_texto("de cada 10 € de cuota", 960, 580),
    pil("4 € de margen antes de deuda y amortizaciones", 960, 690, p=1, dt=16, color="ama", tam=40),
    L_foto("g_monedas", 960, 1040, 140, p=1, dt=24)],
   cam=[dict(x=960, y=560, z=1.0)], fuente=SYN)

# ============================================================ 52-54 · parte 6: lo que cuesta irse
capitulo(52, 6, "Lo que cuesta *irse*", "Permanencias y bajas", TAQUILLAS)

LZ((53, "la ocu de Málaga"), [(53, "la ocu de Málaga"), (53, "permanencias muy largas"), (53, "el contrato se firma"), (53, "La ocu no nombró"), (53, "Y es una denuncia")], [
    L_recorte("La OCU de Málaga denuncia *permanencias muy largas* en los gimnasios low cost", 760, 370, w=1050, tam=56, marca=1, dtMarca=10,
              rot=-1.2, cabecera=HEM, fecha="28 ene. 2025", fuente="OCU de Málaga", lineas=2),
    L_foto("g_movil", 1620, 760, 250, p=2),
    pil("Contrato en pantalla, sin copia", 760, 720, p=2, dt=8, color="rojo", tam=40),
    L_texto("en la mayoría de los casos, según la OCU", 760, 785, p=2, dt=16, tam=20),
    pil("No nombra a ninguna cadena", 760, 870, p=3, color="azul", tam=40),
    pil("Es una denuncia, no una sanción", 760, 960, p=4, color="ama", tam=40)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=2, x=980, y=580, z=1.0, dur=26)], fuente="OCU de Málaga, 28-1-2025")

LZ(54, [(54, 0), (54, "Y si contratas")], [
    L_foto("g_mazo", 420, 520, 520, dt=4),
    L_titulo("Penalización desproporcionada por cancelar: *abusiva*", 800, 300, a="i", tam=62, ancho=1000, marca=0, dtMarca=40),
    L_texto("Ley de Consumidores, arts. 82 y 87", 804, 450, a="i", dt=16),
    fila(200, 680, 14, 14 * 90, 76, hueco=14, color="azul", p=1, ritmo=2),
    L_cifra("14 días", 1660, 718, p=1, dt=20, tam=80, color="azul", fija=True),
    L_texto("para echarte atrás si contratas por internet", 960, 850, p=1, dt=24)],
   cam=[dict(x=960, y=540, z=1.0)], fuente="Ley General de Consumidores (arts. 82 y 87) · OCU")

# ============================================================ 55-59 · cierre
LZ(55, [(55, 0), (56, 0), (56, "El que va todos")], [
    L_titulo("¿Quién paga el gimnasio de *20 € al mes*?", 116, 900, a="i", tam=80, ancho=1760, color="blanco", sombra=True, fijo=True,
             marca=0, dtMarca=30, dt=6, sale=1),
    L_rotulo("No lo paga el que va", 120, 860, a="i", p=1, dt=6, tam=80, color="blanco", sombra=True, fijo=True),
    L_texto("el que va todos los días es el cliente más caro", 124, 940, a="i", p=2, color="blanco", sombra=True, fijo=True, tam=30)],
   fondo="clip", clips=[CINTA])

LZ(57, [(57, 0), (57, "El que siguió"), (57, "El que no echó")], [
    L_texto("Lo paga el que se apuntó pensando que iría…", 960, 220),
    L_barra(560, 420, 720, etiqueta="Creía", valor="9 al mes", color="azul", dt=6),
    L_barra(560, 560, 320, etiqueta="Fue", valor="4", color="rojo", dt=16),
    L_archivo(960, 840, w=440, c=0, dt=14),
    L_texto("el que siguió pagando después de su última visita", 2900, 220, p=1),
    L_traza([[2300, 560], [3500, 560]], p=1, color="texto", w=3, dur=18),
    L_punto(2700, 560, p=1, dt=10, pulso=False, color="azul"), L_texto("última visita", 2700, 620, p=1, dt=12),
    caja(2706, 520, 3200, 600, color="rojo", op=0.35, p=1, dt=18),
    L_rotulo("2 meses pagando sin ir", 2950, 720, p=1, dt=24, tam=48, color="ama"),
    L_foto("g_reloj", 2900, 1010, 190, p=1, dt=20),
    L_texto("el que no echó la cuenta", 4840, 220, p=2),
    fila(4300, 510, 13, 1080, 100, hueco=10, color=APAG, p=2, ritmo=2, ultimo="rojo"),
    L_rotulo("El recibo n.º 13", 4840, 660, p=2, dt=30, tam=56, color="rojo"),
    L_archivo(4840, 860, w=360, c=1, p=2, dt=20)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=1, x=2900, y=560, z=1.0, dur=30), dict(p=2, x=4840, y=560, z=1.0, dur=30)],
   clips=[MUJER, (CUOTA, 2)], fuente=DV + " · cuenta nuestra")

LZ(58, [(58, 0), (58, "Te vende")], [
    L_rotulo("El gimnasio no te vende ejercicio", 140, 280, a="i", tam=56, color="texto"),
    L_titulo("Te vende *la persona que crees que vas a ser*", 140, 540, a="i", p=1, tam=84, ancho=880, marca=1, dtMarca=20),
    L_archivo(1480, 560, w=720, c=0, dt=6)],
   cam=[dict(x=960, y=540, z=1.0)], clips=[ESPEJO])

LZ(59, [(59, 0), (59, "Con tu dinero")], [
    L_rotulo("Las luces siguen encendidas", 120, 820, a="i", tam=80, color="blanco", fijo=True, sombra=True, dt=6),
    L_titulo("*Con tu dinero.*", 116, 940, a="i", p=1, tam=96, color="blanco", sombra=True, fijo=True, marca=1, dtMarca=10)],
   fondo="clip", clips=[VACIA])

if __name__ == "__main__":
    G.escribe("GIMNASIO")
