"""DECATHLON · «Por qué Decathlon casi no vende marcas conocidas» — edición «lienzo» (Vox × Johnny Harris).

Papel azul grisáceo con textura y una cámara que viaja por un lienzo grande (remotion/src/vox/video/lienzo.tsx).
Recursos propios de este vídeo: la pared de zapatillas con Nike/Adidas/Puma tachadas, el árbol de la «galaxia
Mulliez» (carro · taladro · balón colgando de la asociación familiar), la zapatilla de otro como barra repartida
(margen, estrellas, anuncios, lo que sobra) que se vuelve entera tuya, las monedas «de cada 10 €» (Intersport frente
a Decathlon), el triángulo diseñador-fabricante-distribuidor, el podio de países proveedores, las 13 marcas como
etiquetas colgantes, la tienda de campaña y la máscara dibujadas a trazo, el círculo de la segunda vida, la cascada
de las cuentas y la rejilla de 60 espacios especializados.
La versión anterior («libre», rechazada) está en vox/flujo/viejos/decathlon_libre.py.

    python decathlon.py      -> vox/decathlon.spec.json
"""
import math
from planos import *

MARCA = {"nombre": "DECATHLON", "color": "#0082C3", "claro": "#E6F4FB", "oscuro": "#003A5C", "acento": "#7AFF3D"}
G = Guion("decathlon", MARCA, medios=["parallax2/proyecto/stock_gimnasio", "parallax2/proyecto/stock_aeropuerto",
                                      "parallax2/proyecto/stock_loteria", "parallax2/proyecto/stock_hotel",
                                      "parallax2/proyecto/stock_farmacia", "parallax2/proyecto/stock_mercadona",
                                      "parallax2/proyecto/stock_estanco", "parallax2/proyecto/stock_aerolinea",
                                      "parallax2/proyecto/stock_banco"],
          estilo=dict(nombre="vox_jh_decathlon", cortes=["corte"], grano=0.06, vineta=0.2))
G.relevo = False
G.paleta = dict(papel="#E3E8EC", rojo="#E4572E", azul="#0B5FA5", ama="#F6E05E", serif="C Old", cond="M Semi")  # Anton (cond por defecto) corta las tildes de las mayúsculas
P = por_parrafos(G, "DECATHLON")
LZ = G.lienzo

# metraje (nombre completo: un solo fichero por alias; todos revisados con fotograma)
PASILLO = "supermarket_aisle_shelves_customer_109"
CINTA = "treadmill_running_gym_9"
BICI = "spinning_bike_class_gym_11"
CLASE = "group_fitness_class_instructor_14"
GYM = "woman_working_out_gym_12"
NIEVE = "snowy_trees_winter_mountain_65"
VALLE = "valley_village_mountains_aerial_40"
DOCTOR = "doctor_consultation_patient_office_27"
PUERTO = "container_port_reach_stacker_logistics_223"
NAVE = "warehouse_racks_aisle_logistics_117"
RODILLOS = "machine_rollers_boxes_factory_40"
MONTA = "gloved_hands_assembling_machine_part_51"
PARKING = "empty_parking_lot_painted_lines_aerial_109"
CARNE = "raw_meat_cutting_board_91"
GENTE = "crowd_walking_aerial_plaza_111"
PAQUETE = "employee_handling_package_8"
ROPA = "clothes_shop_assistant_customer_d0"
COLA = "crowd_waiting_line_19"
BOLSA = "stock_market_data_screen_39"
FIRMA = "commercial_lease_contract_signing_48"
CONSEJO = "executives_meeting_boardroom_table_150"
JUNTA = "corporate_meeting_boardroom_152"
SALA = "conference_room_hotel_empty_chairs_31"
DIBUJO = "hands_drawing_paper_desk_d5"
ONLINE = "online_shopping_phone_hands_parcel_62"
BILLETES = "counting_euro_banknotes_hands_close_140"
COSTA = "green_coast_northern_spain_cliffs_41"
CAMPO = "spain_landscape_countryside_aerial_40"

PAPEL_B = "#FBFBF8"
GRIS_C = "#CBD3DA"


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


def circ(cx, cy, r, n=32, a0=0.0, a1=2 * math.pi):
    return [[round(cx + r * math.cos(a0 + (a1 - a0) * j / n)), round(cy - r * math.sin(a0 + (a1 - a0) * j / n))] for j in range(n + 1)]


def moneda(cx, cy, r, f, p=0, dt=0, color="azul"):
    """Moneda a trazo; f = parte rellena (0..1) desde la izquierda."""
    it = [L_circulo(cx, cy, r, r, p=p, dt=dt, color="tinta", w=3, dur=10)]
    if f >= 0.999:
        it.append(L_mancha(circ(cx, cy, r - 4), p=p, dt=dt + 6, color=color))
    elif f > 0:
        xc = cx - r + 2 * r * f
        al = math.acos(max(-1, min(1, (xc - cx) / (r - 4))))
        it.append(L_mancha(circ(cx, cy, r - 4, 24, al, 2 * math.pi - al), p=p, dt=dt + 6, color=color))
    return it


def monedas10(x0, y, llenas, p=0, dt=0, color="azul", r=44, paso=106):
    it = []
    for j in range(10):
        f = max(0.0, min(1.0, llenas - j))
        it += moneda(x0 + j * paso, y, r, f, p=p, dt=dt + 3 * j, color=color)
    return it


def etiqueta(x, y, nombre=None, deporte=None, p=0, dt=0, w=250, h=140):
    """Etiqueta colgante de producto (ficha de marca propia): papel blanco, ojal y nombre."""
    pts = [[x - w / 2 + 44, y - h / 2], [x + w / 2, y - h / 2], [x + w / 2, y + h / 2], [x - w / 2 + 44, y + h / 2], [x - w / 2, y]]
    it = [L_mancha(pts, p=p, dt=dt, color=PAPEL_B),
          L_traza(pts + [pts[0]], p=p, dt=dt, color="tinta", w=3, dur=12),
          L_circulo(x - w / 2 + 34, y, 9, 9, p=p, dt=dt + 4, color="tinta", w=3, dur=6)]
    if nombre:
        it.append(L_rotulo(nombre, x + 22, y - 18, p=p, dt=dt + 6, tam=34, color="azul"))
    if deporte:
        it.append(L_texto(deporte, x + 22, y + 36, p=p, dt=dt + 10, tam=17))
    return it


def tick(x, y, p=0, dt=0, color="azul"):
    return L_traza([[x - 20, y], [x - 6, y + 16], [x + 24, y - 22]], p=p, dt=dt, color=color, w=7, dur=8)


def rect(x0, y0, x1, y1):
    return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]


# =============================================================== GANCHO
LZ(0, [(0, 0), (0, "Recorre todos"), (0, "No las vas"), (0, "Ni Adidas"), (0, "Ni Puma"), (1, 0), (1, "Es porque")], [
    L_archivo(560, 470, w=820, c=0),
    L_texto("todos los pasillos", 560, 740, p=1),
    L_texto("la pared de zapatillas", 1445, 210, dt=10),
    L_tabla(1100, 260, 3, 1, 230, 200, dt=12, color="tinta", w=3),
    L_rotulo("Nike", 1215, 360, dt=24, tam=52),
    L_traza([[1130, 362], [1300, 358]], p=2, dt=6, color="rojo", w=8, dur=8),
    L_rotulo("Adidas", 1445, 360, p=3, tam=52), L_traza([[1350, 362], [1540, 358]], p=3, dt=10, color="rojo", w=8, dur=8),
    L_rotulo("Puma", 1675, 360, p=4, tam=52), L_traza([[1600, 362], [1750, 358]], p=4, dt=10, color="rojo", w=8, dur=8),
    L_nota("no es que Nike no quiera venderle", 1445, 560, p=5, tam=50),
    L_titulo("Decathlon *decidió* no venderlas", 960, 900, p=6, tam=86, marca=6, dtMarca=12)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=5, x=960, y=620, z=1.0, dur=26)],
   clips=[PASILLO])

LZ(2, [(2, 0), (2, "La mayor cadena"), (2, "con mil novecientas"), (2, "en ochenta y dos"), (2, "renuncia")], [
    L_titulo("Parece *una locura*", 960, 160, tam=80, marca=0, dtMarca=20),
    L_foto("g_globo", 470, 980, 380, p=1),
    L_texto("la mayor cadena de tiendas de deporte", 1250, 330, p=1, dt=6),
    L_cifra("1.902", 1000, 520, p=2, tam=150, color="azul"), L_texto("tiendas", 1000, 620, p=2, dt=10),
    L_cifra("82", 1500, 520, p=3, tam=150, color="azul"), L_texto("países y regiones", 1500, 620, p=3, dt=10),
    L_pildora("Sin las marcas que más quiere la gente", 1250, 800, p=4, color="rojo", tam=40)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=1, x=1000, y=560, z=1.03, dur=60)],
   fuente="Decathlon, nota de prensa, 02-04-2026 · The Drum, 19-03-2024")

LZ((2, "Y aun así"), [(2, "Y aun así"), (2, "ganó novecientos"), (2, "Un dieciséis")], [
    L_rotulo("Beneficio neto del grupo", 300, 250, a="i", tam=56),
    L_texto("2024", 300, 360, a="i", dt=6), L_barra(300, 420, 860, dt=8, color="tinta", h=80),
    L_rotulo("787 M€", 1190, 420, a="i", dt=22, tam=54),
    L_texto("2025", 300, 530, a="i", p=1), L_barra(300, 590, 994, p=1, dt=4, color="azul", h=80),
    L_rotulo("910 M€", 1324, 590, a="i", p=1, dt=20, tam=64, color="azul"),
    L_pildora("+16 % en un año", 1200, 740, p=2, color="rojo", tam=44),
    L_archivo(480, 860, w=560, c=0, p=1, dt=10)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=1, x=960, y=570, z=1.0, dur=30)],
   clips=[BILLETES], fuente="Decathlon, nota de prensa, 02-04-2026")

LZ(3, [(3, 0), (3, "Y por qué una")], [
    L_archivo(520, 540, w=760, c=0),
    L_titulo("¿Cómo se gana tanto dinero *sin vender lo que todos buscan*?", 1360, 380, tam=64, ancho=860, marca=0, dtMarca=40),
    L_titulo("¿Y por qué echar a las marcas *más famosas del planeta*?", 1360, 720, p=1, tam=64, ancho=860, marca=1, dtMarca=30)],
   clips=[GENTE])

# =============================================================== PARTE 1 · EL ORIGEN
capitulo(4, 1, "El carnicero *de Lille*", "Cómo empezó todo", PARKING)

LZ(5, [(5, 0), (5, "Anglós"), (5, "En el aparcamiento"), (5, "La idea es sencilla"), (5, "y que el cliente")], [
    L_cifra("27 · 07 · 1976", 960, 230, tam=140, color="azul", fija=True, sale=3),
    L_texto("Englos, junto a Lille · norte de Francia", 960, 340, p=1, sale=3),
    L_archivo(540, 690, w=700, c=0, p=2),
    L_foto("g_grande", 1400, 870, 760, p=2, dt=10),
    L_pildora("En el aparcamiento de un Auchan", 1400, 950, p=2, dt=20, color="tinta", tam=40),
    L_titulo("Todos los deportes *bajo el mismo techo*", 960, 1110, p=3, tam=70, marca=3, dtMarca=30),
    L_pildora("Y el cliente se sirve solo", 960, 1230, p=4, color="azul", tam=44)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=3, x=960, y=820, z=1.0, dur=30)],
   clips=[PARKING], fuente="Decathlon, «Key dates»")

LZ(6, [(6, 0), (6, "Leclérc había"), (6, "Y Oshán lo había"), (6, "Michél se inspiró")], [
    L_rotulo("Michel Leclercq", 560, 240, tam=60, color="azul"), L_texto("abre la primera tienda", 560, 310, dt=8),
    L_archivo(560, 600, w=620, c=0, p=1),
    L_texto("antes: carnicero en Auchan", 560, 830, p=1, dt=8),
    L_rotulo("Gérard Mulliez", 1400, 240, p=2, tam=60, color="rojo"), L_texto("fundador de Auchan", 1400, 310, p=2, dt=8),
    L_traza([[915, 245], [1070, 245]], p=2, dt=6, color="tinta", w=4, dur=10), L_nota("primos", 992, 190, p=2, dt=14, tam=48),
    L_foto("g_carro", 1400, 800, 400, p=2, dt=12),
    L_flecha([[1170, 620], [895, 620]], p=3, w=6, color="tinta"),
    L_nota("se inspiró en el modelo de su primo", 980, 950, p=3, dt=8, tam=50)],
   clips=[CARNE], fuente="Ara · Modaes")

LZ(7, [(7, 0), (7, "se negaban"), (7, "Alegaban")], [
    L_recorte("Al principio, muchas marcas *se negaban a venderle*", 780, 380, w=1040, tam=60, marca=1, dtMarca=4, rot=-1,
              cabecera="Problemas Millonarios · Hemeroteca", fecha="Modaes", fuente="Modaes", lineas=2),
    L_foto("g_escritura", 1520, 860, 560, p=1),
    L_traza([[1300, 640], [1740, 860]], p=1, dt=14, color="rojo", w=8, dur=8),
    L_traza([[1740, 640], [1300, 860]], p=1, dt=20, color="rojo", w=8, dur=8),
    L_nota("decían que detrás estaba el dinero de los Mulliez", 720, 820, p=2, tam=52)],
   fuente="Modaes")

LZ(8, [(8, 0), (8, "Fabricas tú"), (8, "Esa idea"), (8, "Pero la semilla")], [
    L_titulo("Si no te venden, ¿qué haces?", 960, 180, tam=76),
    L_titulo("*Fabricas tú*", 960, 320, p=1, tam=110, color="azul", marca=1, dtMarca=12),
    L_foto("g_fabrica", 960, 800, 800, p=1, dt=8),
    L_traza([[300, 930], [1620, 930]], p=2, w=4, color="tinta", dur=24),
    L_punto(300, 930, p=2), L_rotulo("1976", 300, 995, p=2, tam=46),
    L_punto(1620, 930, p=2, dt=20), L_rotulo("2018", 1620, 995, p=2, dt=22, tam=46),
    L_nota("décadas", 960, 990, p=2, dt=12, tam=52),
    L_nota("la semilla", 300, 860, p=3, tam=56)],
   fuente="Decathlon, «Key dates» · Fashion Network, 2018")

# =============================================================== PARTE 2 · LA FAMILIA
capitulo(9, 2, "La familia *manda*", "De quién es Decathlon", CONSEJO)

LZ((9, "Decatlón no cotiza"), [(9, "Decatlón no cotiza"), (9, "Forma parte"), (9, "Oshán, Leruá"), (10, 0), (10, "Tiene unos"),
                               (10, "todos descendientes")], [
    L_archivo(380, 300, w=500, c=0, sale=3),
    L_pildora("No cotiza en bolsa", 380, 500, dt=10, color="tinta", tam=40, sale=3),
    L_rotulo("La galaxia Mulliez", 1300, 150, p=1, tam=60, sale=3),
    L_foto("g_carro", 900, 520, 300, p=2), L_rotulo("Auchan", 900, 585, p=2, dt=6, tam=46),
    L_foto("g_taladro", 1300, 520, 230, p=2, dt=10), L_rotulo("Leroy Merlin", 1300, 585, p=2, dt=16, tam=46),
    L_foto("g_balon", 1700, 520, 240, p=2, dt=20), L_rotulo("Decathlon", 1700, 585, p=2, dt=26, tam=46, color="azul"),
    L_traza([[900, 625], [900, 720], [1700, 720], [1700, 625]], p=3, color="tinta", w=4, dur=20),
    L_traza([[1300, 625], [1300, 860]], p=3, dt=10, color="tinta", w=4, dur=14),
    L_rotulo("Asociación Familiar Mulliez", 1300, 910, p=3, dt=14, tam=56),
    L_cifra("1955", 1300, 1020, p=3, dt=20, tam=80, color="azul", fija=True),
    L_pildora("≈ 950 miembros", 1300, 1130, p=4, color="rojo", tam=42),
    L_texto("todos descendientes de Louis y Marguerite Mulliez", 1300, 1210, p=5)],
   cam=[dict(x=1000, y=440, z=0.95), dict(p=3, x=1100, y=760, z=0.95, dur=34)],
   clips=[BOLSA], fuente="Bloomberg vía Gulf News · prensa francesa")

LZ(11, [(11, 0), (11, "Lo que se sabe"), (11, "junto a la familia"), (11, "y los propios")], [
    L_texto("Reparto del capital de Decathlon", 640, 180),
    L_circulo(640, 540, 290, 290, color="tinta", w=4, dur=24),
    L_cifra("?", 640, 540, dt=14, tam=260, color="gris", fija=True),
    L_nota("no está publicado", 640, 900, dt=20, tam=56),
    L_pildora("Familia Mulliez", 1400, 300, p=1, color="azul", tam=46),
    L_pildora("Familia fundadora", 1400, 410, p=2, color="azul", tam=46),
    L_pildora("Los trabajadores", 1400, 520, p=3, color="azul", tam=46),
    L_archivo(1400, 800, w=480, c=0, p=1, dt=10)],
   clips=[FIRMA], fuente="Fortune, 30-01-2025")

LZ((11, "Desde mil"), [(11, "Desde mil"), (11, "Hoy lo son"), (11, "La mitad")], [
    L_cifra("1987", 400, 250, tam=110, color="tinta", fija=True),
    L_texto("los empleados pueden ser accionistas", 400, 340, dt=8),
    L_archivo(400, 660, w=560, c=0, dt=6),
    L_cifra("52.491", 1320, 360, p=1, tam=180, color="azul"),
    L_texto("empleados accionistas · 2025", 1320, 480, p=1, dt=10),
    L_barra(920, 660, 800, p=1, dt=30, color="tinta", h=70),
    L_barra(920, 660, 408, p=1, dt=44, color="azul", h=70),
    L_rotulo("51 %", 1124, 662, p=1, dt=64, tam=40, color="blanco"),
    L_texto("toda la plantilla", 1320, 740, p=1, dt=36),
    L_nota("la mitad", 1124, 820, p=2, tam=58)],
   clips=[PAQUETE], fuente="Decathlon, nota de prensa, 02-04-2026")

LZ(12, [(12, 0), (13, 0), (13, "impusieron"), (13, "dejar de vender")], [
    L_cifra("2018", 960, 210, tam=150, color="rojo", fija=True),
    L_texto("la estructura choca", 960, 310, dt=10),
    L_recorte("Los Mulliez imponen *dejar de vender marcas internacionales*", 760, 620, w=1000, tam=56, marca=3, dtMarca=4, rot=1,
              cabecera="Problemas Millonarios · Hemeroteca", fecha="2018", fuente="Fashion Network, julio de 2018", lineas=2, p=1),
    L_archivo(1590, 640, w=460, c=0, p=1, dt=8),
    L_texto("Nike · Adidas · Puma", 760, 880, p=3, dt=10)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=1, x=960, y=580, z=1.0, dur=30)],
   clips=[JUNTA], fuente="Fashion Network, 2018 · Modaes")

LZ(14, [(14, 0), (14, "no estaba de acuerdo"), (14, "Prefería"), (14, "Y en julio")], [
    L_traza([[960, 200], [960, 800]], color="tinta", w=3, dur=20),
    L_pildora("Los Mulliez", 480, 230, color="azul", tam=44),
    L_titulo("Corte *radical*", 480, 360, tam=72, marca=0, dtMarca=20),
    L_archivo(480, 610, w=540, c=0, dt=8),
    L_pildora("Matthieu Leclercq", 1440, 230, color="rojo", tam=44),
    L_texto("hijo del fundador", 1440, 300, dt=8),
    L_texto("presidente del consejo de supervisión", 1440, 340, dt=12),
    L_texto("desde 2012", 1440, 378, dt=14),
    L_nota("no estaba de acuerdo", 1440, 450, p=1, tam=54),
    L_titulo("Transición *más suave*", 1440, 590, p=2, tam=72, marca=2, dtMarca=20),
    L_pildora("Julio de 2018 · dimite de todos sus cargos", 960, 930, p=3, color="rojo", tam=44)],
   clips=[CONSEJO], fuente="Fashion Network, julio de 2018")

LZ(15, [(15, 0), (15, "El hijo del hombre"), (15, "Y se va")], [
    L_archivo(640, 530, w=1000, c=0),
    L_titulo("El hijo del fundador *pierde en su propia casa*", 1500, 420, p=1, tam=62, ancho=600, marca=1, dtMarca=40),
    L_rotulo("Y se va", 1500, 700, p=2, tam=72, color="rojo")],
   clips=[SALA])

# =============================================================== PARTE 3 · SER LA MARCA
capitulo(16, 3, "Intermediario *o marca*", "Por qué tanto empeño", CINTA)

LZ((16, "La marca se queda"), [(16, "La marca se queda"), (16, "paga a sus estrellas"), (16, "paga sus anuncios"), (16, "y a ti te deja"),
                               (16, "Y compites")], [
    L_rotulo("Vender la zapatilla de otro", 960, 190, tam=60),
    L_texto("esquema · sin cifras", 960, 255, dt=8),
    L_texto("la marca · su margen", 520, 450, dt=6), L_barra(260, 540, 520, dt=8, color="azul", h=110),
    L_texto("sus estrellas", 930, 450, p=1), L_barra(780, 540, 300, p=1, dt=4, color="tinta", h=110),
    L_texto("sus anuncios", 1245, 450, p=2), L_barra(1080, 540, 330, p=2, dt=4, color="ama", h=110),
    L_foto("g_valla", 1245, 960, 300, p=2, dt=10),
    L_barra(1410, 540, 250, p=3, color="rojo", h=110),
    L_rotulo("A ti: lo que sobra", 1535, 655, p=3, dt=10, tam=40, color="rojo"),
    L_archivo(540, 830, w=520, c=0, p=4),
    L_pildora("Y compites con todas las tiendas", 1000, 1040, p=4, dt=8, color="tinta", tam=40)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=4, x=960, y=600, z=1.0, dur=24)],
   clips=[ROPA])

LZ(17, [(17, 0), (17, "No pagas"), (17, "Y decides tú"), (17, "Ya no compites"), (17, "Compites con Náik")], [
    L_rotulo("Cuando la zapatilla es tuya", 960, 180, tam=60),
    L_texto("el margen de marca es tuyo", 960, 300, dt=12),
    L_barra(260, 400, 1400, dt=6, color="azul", h=110),
    L_nota("sin intermediario · sin patrocinios millonarios", 960, 530, p=1, tam=52),
    L_pildora("Decides tú el precio", 960, 640, p=2, color="tinta", tam=44),
    L_rotulo("Intersport", 560, 820, p=3, tam=64), L_traza([[380, 824], [740, 816]], p=3, dt=16, color="rojo", w=8, dur=8),
    L_texto("ya no compites con…", 560, 900, p=3, dt=6),
    L_rotulo("Nike", 1120, 820, p=4, tam=64, color="azul"), L_circulo(1120, 822, 150, 66, p=4, dt=2, color="rojo", w=4, dur=10),
    L_texto("compites con…", 1120, 920, p=4),
    L_archivo(1650, 790, w=420, c=0, p=2, dt=8)],
   clips=[CINTA])

LZ(18, [(18, 0), (18, "Decatlón quiere")], [
    L_recorte("Decathlon quiere ser *una marca deportiva*, no un distribuidor", 760, 450, w=1000, tam=60, marca=1, dtMarca=10, rot=-1,
              cabecera="Problemas Millonarios · Hemeroteca", fecha="2024", fuente="Fortune, 30-01-2025", lineas=2),
    L_archivo(1590, 560, w=480, c=0, dt=10),
    L_nota("lo dijo la dirección en 2024", 760, 800, p=1, tam=52)],
   clips=[GYM], fuente="Fortune, 30-01-2025 · L'Essentiel de l'Éco")

LZ(19, [(19, 0), (19, "Intersport, que vive"), (19, "solo saca"), (19, "En Decatlón, según"), (19, "las marcas propias rondan"), (19, "Ojo")], [
    L_titulo("De cada 10 €, ¿cuántos son *de marca propia*?", 980, 190, tam=66, marca=0, dtMarca=30),
    L_rotulo("Intersport", 470, 400, a="d", p=1, tam=50),
    monedas10(560, 400, 1.7, p=2, color="rojo"),
    L_rotulo("17 %", 1620, 400, a="i", p=2, dt=34, tam=60, color="rojo"),
    L_texto("vive de vender marcas de otros · según un portal francés de comercio electrónico", 1030, 490, p=1, dt=10),
    L_rotulo("Decathlon", 470, 680, a="d", p=3, tam=50, color="azul"),
    monedas10(560, 680, 8, p=4, color="azul"),
    L_rotulo("≈ 80 %", 1620, 680, a="i", p=4, dt=34, tam=60, color="azul"),
    L_texto("≈ 8 de cada 10 € · según la prensa del sector", 1030, 770, p=4, dt=20),
    L_nota("estimación de la prensa: la empresa no publica la cifra", 760, 1000, p=5, tam=48),
    L_archivo(1560, 980, w=460, c=0, p=3)],
   cam=[dict(x=980, y=520, z=0.95), dict(p=3, x=980, y=630, z=0.95, dur=30)],
   clips=[ROPA], fuente="Ecommerce Nation · Modaes; ISPO, 2018")

LZ(20, [(20, 0), (20, "diseñador"), (20, "fabricante"), (20, "distribuidor"), (20, "Y dice que")], [
    L_titulo("¿Y cómo se fabrica *todo eso*?", 960, 140, tam=70, marca=0, dtMarca=20),
    L_rotulo("Diseñador", 960, 300, p=1, tam=60, color="azul"),
    L_archivo(1500, 330, w=400, c=0, p=1, dt=6),
    L_foto("g_fabrica", 520, 760, 420, p=2), L_rotulo("Fabricante", 520, 830, p=2, dt=6, tam=60, color="azul"),
    L_foto("g_grande", 1400, 760, 440, p=3), L_rotulo("Distribuidor", 1400, 830, p=3, dt=6, tam=60, color="azul"),
    L_flecha([[850, 360], [600, 540]], p=2, w=5, color="tinta"),
    L_flecha([[780, 830], [1150, 830]], p=3, w=5, color="tinta"),
    L_flecha([[1310, 560], [1080, 370]], p=3, dt=12, w=5, color="tinta"),
    L_pildora("La mejor relación calidad-precio · según la empresa", 960, 960, p=4, color="tinta", tam=36)],
   clips=[DIBUJO], fuente="Decathlon, nota de prensa, 02-04-2026")

LZ(21, [(21, 0), (21, "en cuarenta y cinco"), (21, "Tiene más de dos mil"), (21, "y algunos centros")], [
    L_foto("g_globo", 380, 1000, 400),
    L_tabla(760, 240, 2, 2, 520, 220, dt=6, color="tinta", w=3),
    L_cifra("1.240", 1020, 320, dt=12, tam=110, color="azul"), L_texto("proveedores", 1020, 410, dt=18),
    L_cifra("45", 1540, 320, p=1, tam=110, color="azul"), L_texto("países y regiones", 1540, 410, p=1, dt=6),
    L_cifra("> 2.000", 1020, 540, p=2, tam=100, color="azul", fija=True), L_texto("empleados en producción", 1020, 630, p=2, dt=6),
    L_texto("centros propios", 1540, 500, p=3),
    L_rotulo("Marruecos · China", 1540, 565, p=3, dt=6, tam=40, color="azul"),
    L_rotulo("Tailandia · Francia", 1540, 620, p=3, dt=12, tam=40, color="azul"),
    L_archivo(1280, 880, w=500, c=0, p=1, dt=10)],
   clips=[PUERTO], fuente="Decathlon, sostenibilidad (a 31-12-2024)")

LZ(22, [(22, 0), (22, "China, Vietnam"), (22, "Vietnam y")], [
    L_rotulo("Principales países proveedores", 760, 170, tam=56),
    L_texto("por este orden · según Disclose", 760, 235, dt=8),
    L_foto("g_barco", 1650, 400, 460, dt=10),
    L_mancha(rect(560, 520, 960, 900), dt=16, color=GRIS_C), L_traza(rect(560, 520, 960, 900) + [[560, 520]], dt=16, color="tinta", w=3, dur=14),
    L_rotulo("1", 760, 700, dt=24, tam=110, color="azul"), L_rotulo("China", 760, 465, p=1, tam=58),
    L_mancha(rect(160, 640, 560, 900), dt=24, color=GRIS_C), L_traza(rect(160, 640, 560, 900) + [[160, 640]], dt=24, color="tinta", w=3, dur=14),
    L_rotulo("2", 360, 780, dt=32, tam=100, color="azul"), L_rotulo("Vietnam", 360, 585, p=1, dt=8, tam=58),
    L_mancha(rect(960, 720, 1360, 900), dt=32, color=GRIS_C), L_traza(rect(960, 720, 1360, 900) + [[960, 720]], dt=32, color="tinta", w=3, dur=14),
    L_rotulo("3", 1160, 820, dt=40, tam=90, color="azul"), L_rotulo("Bangladés", 1160, 665, p=2, dt=2, tam=58)],
   fuente="Disclose")

LZ((22, "Esa misma"), [(22, "Esa misma"), (22, "Son denuncias"), (22, "Decatlón las niega"), (22, "y no hay ninguna")], [
    L_recorte("Investigación sobre *las condiciones laborales* en fábricas de proveedores", 760, 380, w=1040, tam=56, marca=0, dtMarca=50, rot=-1,
              cabecera="Problemas Millonarios · Hemeroteca", fecha="Disclose", fuente="Disclose", lineas=2),
    L_archivo(1610, 400, w=440, c=0, dt=10),
    L_pildora("Son denuncias periodísticas", 960, 720, p=1, color="tinta", tam=44),
    L_pildora("Decathlon las niega", 960, 820, p=2, color="azul", tam=44),
    L_pildora("No hay ninguna condena", 960, 920, p=3, color="azul", tam=44)],
   clips=[RODILLOS], fuente="Disclose")

LZ(23, [(23, 0), (23, "Desde finales"), (23, "y centros de diseño"), (23, "El de montaña"), (23, "al pie del Mont")], [
    L_titulo("El diseño es *otra cosa*", 960, 160, tam=80, marca=0, dtMarca=20),
    L_rotulo("Finales de los 90", 520, 320, p=1, tam=52, color="azul"),
    L_texto("un laboratorio que estudia el cuerpo en movimiento", 520, 385, p=1, dt=8),
    L_archivo(520, 630, w=600, c=0, p=1, dt=6),
    L_texto("y centros de diseño por deporte", 1400, 320, p=2),
    L_archivo(1400, 600, w=600, c=1, p=3),
    L_rotulo("Montaña: Chamonix", 1400, 830, p=3, dt=8, tam=50),
    L_texto("al pie del Mont Blanc", 1400, 890, p=4)],
   clips=[BICI, (NIEVE, 3)], fuente="Fortune, 30-01-2025")

LZ(24, [(24, 0), (24, "vendió mil"), (24, "Si haces la cuenta"), (24, "más de tres")], [
    L_rotulo("El resultado de toda esa máquina", 960, 190, tam=56),
    L_cifra("1.230 M", 560, 430, p=1, tam=140, color="azul", fija=True), L_texto("productos vendidos · 2025", 560, 530, p=1, dt=8),
    L_rotulo("÷ 365", 1080, 430, p=2, tam=80), L_texto("días", 1080, 530, p=2, dt=6),
    L_cifra("> 3 M", 1540, 430, p=3, tam=140, color="rojo", fija=True), L_circulo(1540, 432, 220, 95, p=3, dt=10, color="rojo", w=4),
    L_texto("productos al día · cuenta nuestra", 1540, 560, p=3, dt=14),
    L_archivo(960, 830, w=620, c=0)],
   clips=[NAVE], fuente="Decathlon, nota de prensa, 02-04-2026 · cuenta nuestra")

T9 = [(230 + 330 * (j % 3), 400 + 200 * (j // 3)) for j in range(9)]
T4 = [(1260 + 330 * (j % 2), 500 + 200 * (j // 2)) for j in range(4)]
LZ(25, [(25, 0), (25, "Tenía decenas"), (25, "Las redujo"), (25, "Nueve para"), (25, "como Quechua"), (25, "Domios"), (25, "o Kipsta"),
        (25, "Y cuatro"), (25, "como Kiprun"), (25, "o Van Ráisel")], [
    L_rotulo("2024", 220, 190, tam=70, color="azul"),
    L_texto("de decenas de marcas propias…", 690, 190, p=1),
    L_rotulo("… a 13", 1150, 190, p=2, tam=80, color="rojo"),
    sum([etiqueta(x, y, p=3, dt=2 * j, w=300, h=160) for j, (x, y) in enumerate(T9)], []),
    etiqueta(*T9[0], "Quechua", "montaña", p=4, w=300, h=160),
    etiqueta(*T9[1], "Domyos", "gimnasio", p=5, w=300, h=160),
    etiqueta(*T9[2], "Kipsta", "deportes de equipo", p=6, w=300, h=160),
    L_rotulo("9 · una por deporte", 560, 930, p=3, dt=10, tam=44),
    sum([etiqueta(x, y, p=7, dt=2 * j, w=300, h=160) for j, (x, y) in enumerate(T4)], []),
    etiqueta(*T4[0], "Kiprun", "correr", p=8, w=300, h=160),
    etiqueta(*T4[1], "Van Rysel", "ciclismo", p=9, w=300, h=160),
    L_rotulo("4 · para expertos", 1425, 930, p=7, dt=10, tam=44),
    L_archivo(1640, 200, w=380, c=0, p=5)],
   clips=[GYM], fuente="Expansión · Paris Match, 19-03-2024")

# =============================================================== PARTE 4 · PRODUCTOS CON FAMA PROPIA
capitulo(26, 4, "Productos *con fama propia*", "Una tienda que se monta sola · una máscara", VALLE)

TC, TB, TR = 1450, 860, 300
LZ(27, [(27, 0), (27, "soñó con"), (27, "En dos mil cinco"), (27, "La lanzas"), (27, "y se abre")], [
    L_traza([[300, 240], [1250, 240]], color="tinta", w=4, dur=20),
    L_punto(300, 240, dt=6), L_rotulo("2003", 300, 305, dt=8, tam=56, color="azul"),
    L_texto("Jean-François Ratel, jefe de producto de Quechua", 560, 370, dt=14),
    L_nota("la imagina", 300, 430, p=1, tam=52),
    L_punto(1250, 240, p=2), L_rotulo("2005", 1250, 305, p=2, dt=4, tam=56, color="azul"),
    L_texto("sale a la venta", 1250, 370, p=2, dt=10),
    L_archivo(560, 750, w=600, c=0, p=1, dt=6),
    L_nota("la lanzas al aire…", TC, 960, p=3, tam=54),
    L_traza([[TC - TR - 60, TB], [TC + TR + 60, TB]], p=4, color="tinta", w=4, dur=8),
    L_traza([[round(TC + TR * math.cos(t)), round(TB - 0.75 * TR * math.sin(t))] for t in [math.pi * j / 24 for j in range(25)]],
            p=4, dt=2, color="azul", w=7, dur=10),
    L_traza([[round(TC - 0.25 * TR + 0.75 * TR * math.cos(t)), round(TB - 0.75 * TR * math.sin(t))] for t in [math.pi * j / 20 for j in range(21)]],
            p=4, dt=6, color="azul", w=4, dur=8),
    L_traza([[round(TC + 0.25 * TR + 0.75 * TR * math.cos(t)), round(TB - 0.75 * TR * math.sin(t))] for t in [math.pi * j / 20 for j in range(21)]],
            p=4, dt=8, color="azul", w=4, dur=8),
    L_cifra("2 s", 1700, 470, p=4, dt=10, tam=150, color="rojo", fija=True),
    L_circulo(1700, 472, 130, 90, p=4, dt=18, color="rojo", w=4)],
   clips=[NIEVE], fuente="Decathlon Bélgica y Reino Unido")

LZ(28, [(28, 0), (28, "lanzó la"), (28, "la primera máscara"), (28, "que cubre toda"), (28, "y deja respirar")], [
    L_cifra("2014", 500, 210, tam=110, color="tinta", fija=True),
    L_rotulo("Easybreath", 500, 320, p=1, tam=72, color="azul"),
    L_texto("la primera máscara de buceo de superficie", 500, 390, p=2),
    L_texto("que cubre toda la cara", 500, 430, p=3),
    L_archivo(500, 680, w=620, c=0, p=1, dt=6),
    L_traza([[1300, 250], [1300, 110], [1340, 80]], p=2, color="tinta", w=16, dur=10),
    L_circulo(1300, 540, 230, 290, p=3, color="tinta", w=6, dur=20),
    L_circulo(1300, 470, 170, 175, p=3, dt=10, color="azul", w=4, dur=16),
    L_traza([[1220, 690], [1300, 760], [1380, 690]], p=4, color="azul", w=5, dur=10),
    L_nota("respiras por la nariz y por la boca", 1300, 920, p=4, dt=6, tam=50)],
   clips=[COSTA], fuente="Decathlon Francia")

abre(29, [(29, 0), (29, "Marzo de dos")], DOCTOR, rotulo="Italia · marzo de 2020", sub="en lo peor de la pandemia")

LZ((29, "Un médico"), [(29, "Un médico"), (29, "pidió ayuda"), (29, "Diseñaron una"), (29, "para conectar"), (29, "La patentaron"), (29, "y la dejaron")], [
    L_rotulo("Un médico", 480, 200, tam=56), L_texto("de un hospital cerca de Brescia", 480, 260, dt=8),
    L_flecha([[480, 300], [480, 380]], p=1, color="tinta", w=4),
    L_rotulo("Isinnova", 480, 430, p=1, dt=6, tam=56), L_texto("una empresa de ingeniería", 480, 490, p=1, dt=12),
    L_flecha([[480, 530], [480, 610]], p=2, color="tinta", w=4),
    L_rotulo("Una válvula impresa en 3D", 480, 660, p=2, dt=6, tam=52, color="azul"),
    L_flecha([[480, 700], [480, 780]], p=3, color="tinta", w=4),
    L_texto("la conecta a los aparatos de respiración asistida", 520, 830, p=3, dt=6),
    L_archivo(1380, 420, w=680, c=0, p=1, dt=10),
    L_pildora("La patentaron", 1220, 800, p=4, color="tinta", tam=46),
    L_pildora("y la dejaron gratis", 1560, 900, p=5, color="rojo", tam=46)],
   clips=[DIBUJO], fuente="Paris Match, 26-03-2020")

LZ(30, [(30, 0), (30, "dejó de venderla"), (30, "y Decatlón Italia"), (30, "Eso sí"), (30, "no es un producto")], [
    L_rotulo("Lo que hizo Decathlon", 200, 160, a="i", tam=54),
    tick(230, 280, dt=8), L_rotulo("Facilitó los planos de la máscara", 290, 280, a="i", dt=10, tam=42),
    tick(230, 390, p=1), L_rotulo("Dejó de venderla: para los hospitales", 290, 390, a="i", p=1, dt=2, tam=42),
    tick(230, 500, p=2), L_rotulo("Decathlon Italia donó", 290, 500, a="i", p=2, dt=2, tam=42),
    L_cifra("10.000", 1150, 500, p=2, dt=8, tam=110, color="azul"), L_texto("unidades", 1150, 580, p=2, dt=16),
    L_texto("la empresa avisó", 640, 680, p=3),
    L_pildora("No es un producto sanitario certificado", 640, 760, p=4, color="rojo", tam=42),
    L_nota("y que nadie la modifique por su cuenta", 640, 870, p=4, dt=16, tam=50),
    L_archivo(1580, 760, w=480, c=0, p=1, dt=8)],
   clips=[DOCTOR], fuente="Decathlon Francia · Euro Weekly News")

LZ(31, [(31, 0), (31, "Cuando los planos")], [
    L_titulo("Ese es el poder de *diseñar tú el producto*", 960, 260, tam=76, marca=0, dtMarca=30),
    L_foto("g_portatil", 600, 900, 620, p=1),
    L_nota("los planos son tuyos:", 1340, 600, p=1, dt=6, tam=54),
    L_rotulo("los compartes en días", 1340, 700, p=1, dt=20, tam=60, color="azul")])

LZ(32, [(32, 0), (32, "Decatlón recompra"), (32, "lo repara"), (32, "y lo vuelve"), (32, "En dos mil veinticinco"), (32, "en cuarenta y tres"),
        (32, "y tiene mil")], [
    L_titulo("Una *segunda vida*", 560, 150, tam=76, marca=0, dtMarca=20),
    L_archivo(560, 600, w=330, c=0, dt=10),
    L_rotulo("Recompra", 560, 330, p=1, tam=48, color="azul"),
    L_flecha(circ(560, 600, 300, 12, math.radians(70), math.radians(-20)), p=2, color="tinta", w=5),
    L_rotulo("Repara", 860, 800, p=2, dt=10, tam=48, color="azul"),
    L_flecha(circ(560, 600, 300, 12, math.radians(-60), math.radians(-120)), p=3, color="tinta", w=5),
    L_rotulo("Revende", 260, 800, p=3, dt=10, tam=48, color="azul"),
    L_flecha(circ(560, 600, 300, 12, math.radians(200), math.radians(110)), p=3, dt=16, color="tinta", w=5),
    L_cifra("1,58 millones", 1450, 320, p=4, tam=96, color="azul"), L_texto("productos de segunda mano · 2025", 1450, 400, p=4, dt=10),
    L_cifra("43", 1450, 560, p=5, tam=96, color="azul"), L_texto("mercados", 1450, 640, p=5, dt=6),
    L_cifra("1.746", 1450, 790, p=6, tam=96, color="azul"), L_texto("talleres de reparación", 1450, 870, p=6, dt=6)],
   clips=[MONTA], fuente="Decathlon, nota de prensa, 02-04-2026")

# =============================================================== LAS CUENTAS (sin capítulo: van seguidas)
K = 1300 / 20700
LZ(33, [(33, 0), (33, "los clientes gastaron"), (33, "contando lo que"), (33, "Sus ventas netas"), (33, "un cuatro"), (33, "El resultado antes"),
        (33, "un veintiuno")], [
    L_rotulo("Vamos a las cuentas · 2025", 960, 150, tam=62),
    L_texto("lo que gastaron los clientes", 200, 270, a="i", p=1),
    L_barra(200, 330, round(20700 * K), p=1, dt=4, color="tinta", h=70), L_rotulo("20.700 M€", 1530, 330, a="i", p=1, dt=20, tam=52),
    L_nota("incluye lo que venden otros comerciantes en su web", 760, 410, p=2, tam=46),
    L_texto("ventas netas", 200, 500, a="i", p=3),
    L_barra(200, 560, round(16800 * K), p=3, dt=4, color="azul", h=70), L_rotulo("16.800 M€", 1285, 560, a="i", p=3, dt=20, tam=52),
    L_pildora("+4 %", 1730, 560, p=4, color="azul", tam=40),
    L_texto("resultado antes de intereses, impuestos y amortizaciones", 200, 680, a="i", p=5),
    L_barra(200, 740, round(1800 * K), p=5, dt=4, color="azul", h=70), L_rotulo("1.800 M€", 343, 740, a="i", p=5, dt=14, tam=52),
    L_pildora("+21 %", 760, 740, p=6, color="rojo", tam=40),
    L_archivo(1500, 860, w=520, c=0, p=1, dt=10)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=3, x=960, y=580, z=1.0, dur=30)],
   clips=[BILLETES], fuente="Decathlon, nota de prensa, 02-04-2026")

LZ((33, "Y el beneficio neto"), [(33, "Y el beneficio neto"), (33, "frente a")], [
    L_rotulo("Beneficio neto", 960, 200, tam=60),
    L_cifra("910 M€", 1350, 500, tam=170, color="azul"), L_texto("2025", 1350, 670, dt=10),
    L_circulo(1350, 502, 320, 140, dt=24, color="azul", w=4),
    L_flecha([[930, 500], [1020, 500]], p=1, color="tinta", w=5),
    L_cifra("787 M€", 560, 500, p=1, tam=120, color="tinta", fija=True), L_texto("2024", 560, 600, p=1, dt=6),
    L_foto("g_monedas", 960, 1000, 160, dt=6)],
   fuente="Decathlon, nota de prensa, 02-04-2026")

LZ(34, [(34, 0), (34, "A finales"), (34, "un dividendo de mil"), (34, "en su mayor parte"), (34, "Justo cuando"), (34, "preparaba un plan")], [
    L_titulo("No todo es *deporte barato* para todos", 960, 170, tam=72, marca=0, dtMarca=30),
    L_foto("g_balanza", 960, 920, 520, p=1),
    L_texto("Decathlon · finales de 2024", 400, 330, p=1, dt=6),
    L_cifra("1.000 M€", 400, 440, p=2, tam=110, color="azul"), L_texto("de dividendo", 400, 530, p=2, dt=10),
    L_nota("la mayor parte, para la familia Mulliez", 400, 620, p=3, tam=46),
    L_texto("Auchan · la misma familia", 1520, 330, p=4),
    L_cifra("≈ 2.400", 1520, 440, p=5, tam=110, color="rojo"), L_texto("empleos que planeaba recortar", 1520, 530, p=5, dt=10)],
   fuente="Fashion United, 04-12-2024 · Journal du Net")

LZ(35, [(35, 0), (35, "El presidente"), (35, "Y en dos mil"), (35, "dio a cada")], [
    L_traza([[960, 180], [960, 520]], color="tinta", w=3, dur=16),
    L_pildora("Los sindicatos", 480, 230, color="azul", tam=44), L_titulo("*Protestaron*", 480, 370, dt=8, tam=76, marca=0, dtMarca=14),
    L_pildora("El presidente", 1440, 230, p=1, color="tinta", tam=44),
    L_titulo("Eran *reservas acumuladas* durante años", 1440, 390, p=1, dt=6, tam=58, ancho=760, marca=1, dtMarca=30),
    L_cifra("2.000 €", 600, 720, p=3, tam=140, color="azul"),
    L_texto("2026 · a cada empleado, en acciones gratuitas", 600, 820, p=3, dt=10),
    L_nota("según la prensa francesa", 600, 900, p=2, dt=20, tam=48),
    L_foto("g_empleados", 1450, 1000, 500, p=2, dt=6)],
   fuente="DH Net, 17-06-2026 · Boursorama")

# =============================================================== PARTE 5 · ESPAÑA
capitulo(36, 5, "*España*", "Badalona · 28 de octubre de 1992", CAMPO)

BADA = geo(2.25, 41.45)
TX = 2000
LZ((36, "Hoy España"), [(36, "Hoy España"), (37, 0), (37, "el once coma"), (37, "Ganó ochenta"), (37, "Y cerró el año"), (37, "y once mil")], [
    L_mapa_espana(),
    L_punto(*BADA, dt=10), L_rotulo("Badalona · 1992", BADA[0] - 30, BADA[1] - 60, a="d", dt=14, tam=48),
    L_pildora("2.º mercado del grupo en el mundo", 760, 560, dt=10, color="rojo", tam=44),
    L_rotulo("Decathlon España · 2025", TX + 560, 200, p=1, tam=56),
    L_tabla(TX, 260, 2, 4, 560, 130, p=1, dt=4, color="tinta", w=3),
    L_texto("ventas", TX + 280, 325, p=1, dt=8), L_cifra("1.990 M€", TX + 840, 325, p=1, dt=10, tam=72, color="azul", fija=True),
    L_texto("peso en las ventas del grupo", TX + 280, 455, p=2), L_cifra("11,2 %", TX + 840, 455, p=2, dt=4, tam=72, color="azul", fija=True),
    L_texto("beneficio", TX + 280, 585, p=3), L_cifra("84 M€", TX + 760, 585, p=3, dt=4, tam=72, color="azul", fija=True),
    L_pildora("+17,3 %", TX + 990, 585, p=3, dt=12, color="rojo", tam=34),
    L_texto("tiendas · empleados", TX + 280, 715, p=4), L_cifra("176", TX + 680, 715, p=4, dt=4, tam=72, color="azul", fija=True),
    L_cifra("11.298", TX + 950, 715, p=5, tam=72, color="azul", fija=True),
    L_foto("g_clientes", TX + 560, 1130, 380, p=4, dt=8)],
   cam=[dict(x=800, y=560, z=0.95), dict(p=1, x=TX + 560, y=580, z=0.95, dur=36)],
   fuente="Decathlon España, 30-06-2026 · Decathlon España, 24-10-2022")

LZ(38, [(38, 0), (38, "En marzo"), (38, "Pero no era"), (38, "renovó tiendas"), (38, "simplificó"), (38, "y empezó")], [
    L_titulo("Un *mal año* antes del rebote", 960, 160, tam=76, marca=0, dtMarca=24),
    L_cifra("Marzo de 2024", 520, 330, p=1, tam=90, color="azul", fija=True),
    L_texto("logo nuevo y colores nuevos", 520, 410, p=1, dt=10),
    L_nota("pero no era solo un logo", 520, 520, p=2, tam=54),
    tick(240, 650, p=3), L_rotulo("Renovó tiendas", 290, 650, a="i", p=3, dt=2, tam=46),
    tick(240, 760, p=4), L_rotulo("Simplificó marcas", 290, 760, a="i", p=4, dt=2, tam=46),
    tick(240, 870, p=5), L_rotulo("Se presenta como marca, no como tienda", 290, 870, a="i", p=5, dt=2, tam=46),
    L_foto("g_grande", 1450, 640, 700, p=1, dt=8)],
   fuente="The Drum, 19-03-2024 · Decathlon España")

LZ((38, "En España invirtió"), [(38, "En España invirtió"), (38, "y otros cuarenta"), (39, 0), (39, "hasta setenta"), (39, "Al año siguiente")], [
    L_rotulo("Decathlon España", 300, 150, a="i", tam=56),
    L_texto("invirtió", 300, 250, a="i", dt=6),
    L_texto("2024", 300, 320, a="i", dt=8), L_barra(400, 320, 500, dt=10, color="tinta", h=56), L_rotulo("> 50 M€", 920, 320, a="i", dt=24, tam=46),
    L_texto("2025", 300, 400, a="i", p=1), L_barra(400, 400, 400, p=1, dt=2, color="tinta", h=56), L_rotulo("40 M€", 820, 400, a="i", p=1, dt=16, tam=46),
    L_texto("beneficio", 300, 560, a="i", p=2),
    L_texto("2024", 300, 630, a="i", p=2, dt=4), L_barra(400, 630, 710, p=3, color="rojo", h=56), L_rotulo("71 M€", 1130, 630, a="i", p=3, dt=14, tam=46, color="rojo"),
    L_pildora("−42,2 %", 1400, 630, p=3, dt=20, color="rojo", tam=36),
    L_texto("2025", 300, 710, a="i", p=4), L_barra(400, 710, 840, p=4, dt=2, color="azul", h=56), L_rotulo("84 M€", 1260, 710, a="i", p=4, dt=8, tam=46, color="azul"),
    L_nota("se recuperó", 1520, 720, p=4, dt=24, tam=54),
    L_archivo(1500, 300, w=520, c=0, dt=8)],
   clips=[COLA], fuente="Decathlon España, 24-07-2025 y 30-06-2026 · Modaes · Alimarket")

Q = [(780 + 66 * (j % 10), 290 + 66 * (j // 10)) for j in range(60)]
LZ(40, [(40, 0), (40, "Solo en dos mil"), (40, "veintidós de ciclismo"), (40, "veintidós para correr"), (40, "y dieciséis")], [
    L_titulo("También *el deportista serio*", 960, 150, tam=76, marca=0, dtMarca=20),
    L_cifra("60", 380, 400, p=1, tam=200, color="azul"),
    L_texto("espacios especializados en sus tiendas", 380, 520, p=1, dt=8), L_texto("España · 2025", 380, 560, p=1, dt=12),
    [L_traza(rect(x, y, x + 56, y + 56) + [[x, y]], p=1, dt=j // 3, color="tinta", w=2, dur=6) for j, (x, y) in enumerate(Q)],
    [L_mancha(rect(x + 4, y + 4, x + 52, y + 52), p=2, dt=j, color="azul") for j, (x, y) in enumerate(Q[:22])],
    [L_mancha(rect(x + 4, y + 4, x + 52, y + 52), p=3, dt=j - 22, color="rojo") for j, (x, y) in enumerate(Q[22:44], 22)],
    [L_mancha(rect(x + 4, y + 4, x + 52, y + 52), p=4, dt=j - 44, color="tinta") for j, (x, y) in enumerate(Q[44:], 44)],
    L_rotulo("22 ciclismo", 1500, 320, a="i", p=2, dt=14, tam=44, color="azul"),
    L_rotulo("22 correr", 1500, 420, a="i", p=3, dt=14, tam=44, color="rojo"),
    L_rotulo("16 fútbol", 1500, 520, a="i", p=4, dt=14, tam=44),
    L_archivo(840, 880, w=420, c=0, p=2),
    L_archivo(1320, 880, w=420, c=1, p=3),
    L_foto("g_balon", 1720, 1000, 230, p=4)],
   clips=[BICI, (CINTA, 3)], fuente="Decathlon España, 24-07-2025")

LZ((40, "Tiene su propio"), [(40, "Tiene su propio"), (40, "Y ha fichado"), (40, "que, según"), (40, "dejó a Náik")], [
    L_pildora("Equipo ciclista profesional propio", 960, 190, color="azul", tam=46),
    L_archivo(520, 560, w=640, c=0, p=1),
    L_rotulo("Jimmy Gressier", 1350, 420, p=1, tam=66), L_texto("atleta francés", 1350, 490, p=1, dt=8),
    L_rotulo("Nike", 1060, 680, p=3, tam=56),
    L_flecha([[1160, 680], [1400, 680]], p=3, dt=8, color="tinta", w=5),
    L_rotulo("Decathlon", 1600, 680, p=3, dt=16, tam=56, color="azul"),
    L_nota("a principios de 2025 · según la prensa", 1350, 820, p=2, dt=10, tam=48)],
   clips=[CINTA], fuente="CB News · Decathlon, nota de prensa, 02-04-2026")

LZ(41, [(41, 0), (41, "En España tiene"), (41, "a precio muy"), (41, "pensados para")], [
    L_titulo("Y tampoco olvida *al que empieza*", 960, 160, tam=72, marca=0, dtMarca=24),
    L_cifra("+200", 500, 440, p=1, tam=200, color="azul"),
    L_texto("productos de entrada en España", 500, 570, p=1, dt=10),
    L_pildora("A precio muy ajustado", 500, 690, p=2, color="tinta", tam=44),
    L_archivo(1350, 520, w=760, c=0, p=1, dt=6),
    L_nota("para quien aún no sabe si le gustará el deporte", 1350, 860, p=3, tam=50)],
   clips=[CLASE], fuente="Decathlon España, 24-07-2025")

# =============================================================== PARTE 6 · POR OTRA PUERTA
capitulo(42, 6, "Por *otra puerta*", "La última paradoja", ONLINE)

LZ(43, [(43, 0), (43, "En España, esas"), (43, "un cuarenta y cinco")], [
    L_rotulo("En la tienda", 560, 190, tam=56),
    L_traza([[330, 880], [330, 250], [790, 250], [790, 880]], dt=6, color="tinta", w=6, dur=20),
    L_foto("g_grande", 560, 640, 400, dt=14),
    L_texto("marcas propias", 560, 730, dt=20),
    L_rotulo("En su web", 1360, 190, dt=10, tam=56, color="azul"),
    L_traza([[1130, 880], [1130, 250], [1590, 250], [1590, 880]], dt=14, color="azul", w=6, dur=20),
    L_foto("g_portatil", 1360, 560, 380, dt=22),
    L_texto("otros comerciantes", 1360, 620, dt=28),
    L_cifra("+45 %", 1360, 760, p=2, tam=110, color="rojo"),
    L_texto("ventas de otros comerciantes en su web · España 2025", 1360, 950, p=1, dt=6)],
   fuente="Decathlon España, 30-06-2026")

LZ((43, "Su director"), [(43, "Su director"), (43, "pero Decatlón ya")], [
    L_recorte("«El foco son las marcas propias, pero Decathlon ya es *una plataforma abierta*»", 760, 440, w=1040, tam=56, marca=1, dtMarca=10,
              rot=1, cabecera="Problemas Millonarios · Hemeroteca", fecha="Su director en Alemania", fuente="Tour Magazin", lineas=2),
    L_foto("g_paquete", 1550, 820, 440, dt=10),
    L_nota("su director en Alemania", 760, 760, dt=20, tam=50)],
   fuente="Tour Magazin")

PUIG = geo(1.93, 42.43)
LZ(44, [(44, 0), (44, "En julio"), (44, "abrió en Puigcerdá"), (44, "la primera tienda")], [
    L_mapa_espana(),
    L_punto(*PUIG, p=2), L_rotulo("Puigcerdà", PUIG[0] - 30, PUIG[1] + 60, a="d", p=2, dt=6, tam=46),
    L_rotulo("Julio de 2026", 1820, 700, a="d", p=1, tam=64, fijo=True),
    L_pildora("Primera tienda comprada a Intersport España", 1820, 800, a="d", p=3, color="rojo", tam=38, fijo=True),
    L_foto("g_grande", 420, 1000, 420, p=3, dt=10, fijo=True)],
   cam=[dict(x=1000, y=560, z=0.8), dict(p=1, x=1160, y=380, z=1.5, dur=40)],
   fuente="Alimarket, 03-07-2026")

LZ((44, "Y en agosto"), [(44, "Y en agosto"), (44, "para quedarse"), (44, "una red de tiendas"), (44, "La operación")], [
    L_foto("g_escritura", 520, 620, 640),
    L_texto("agosto de 2026 · carta de intenciones", 520, 690, dt=10),
    L_rotulo("Sport 2000 · Francia", 1350, 190, p=1, tam=56),
    L_circulo(1350, 460, 200, 200, p=1, dt=6, color="tinta", w=4, dur=16),
    L_mancha(circ(1350, 460, 194, 24, math.pi / 2, 3 * math.pi / 2), p=1, dt=18, color="azul"),
    L_cifra("50 %", 1350, 760, p=1, dt=24, tam=90, color="azul", fija=True),
    L_texto("de la central de una red de tiendas independientes", 1350, 840, p=2),
    L_pildora("Pendiente de la autoridad de competencia", 960, 960, p=3, color="rojo", tam=40)],
   fuente="Fashion United, 31-08-2026")

# =============================================================== CIERRE
LZ(45, [(45, 0), (46, 0), (46, "Diseña en casa"), (46, "fabrica con"), (46, "y vende en"), (46, "sin pagar"), (46, "Así controla"), (46, "Y esa decisión")], [
    L_titulo("¿Por qué casi no vende *marcas conocidas*?", 960, 150, tam=70, marca=0, dtMarca=20, sale=7),
    L_rotulo("Porque decidió ser la marca", 960, 260, p=1, tam=60, color="azul"),
    L_archivo(380, 470, w=440, c=0, p=2),
    L_rotulo("Diseña en casa", 380, 650, p=2, dt=6, tam=40), L_texto("laboratorio propio", 380, 710, p=2, dt=10),
    L_foto("g_barco", 960, 560, 480, p=3),
    L_rotulo("Fabrica con proveedores", 960, 650, p=3, dt=6, tam=38), L_texto("1.240 proveedores", 960, 710, p=3, dt=10),
    L_foto("g_grande", 1580, 560, 480, p=4),
    L_rotulo("Vende en sus tiendas", 1580, 650, p=4, dt=6, tam=38), L_texto("1.902 tiendas", 1580, 710, p=4, dt=10),
    L_barra(380, 860, 1200, p=5, color="azul", h=60),
    L_texto("sin pagar el margen de nadie ni fichajes millonarios", 980, 940, p=5, dt=10),
    L_pildora("Así controla el precio", 980, 1030, p=6, color="tinta", tam=44),
    L_nota("y le costó el puesto al hijo del fundador · 2018", 980, 1140, p=7, tam=52)],
   cam=[dict(x=980, y=540, z=0.95), dict(p=7, x=980, y=700, z=0.95, dur=30)],
   clips=[DIBUJO], fuente="Decathlon, nota de prensa, 02-04-2026 · Decathlon, sostenibilidad · Fashion Network, 2018")

abre(47, [(47, 0), (47, "Pero en la tienda"), (48, 0), (48, "Necesitabas esa"), (48, "O solo")], CINTA, extra=[
    L_rotulo("En la web, también otras marcas", 120, 640, a="i", tam=60, color="blanco", fijo=True, sombra=True, dt=6, sale=2),
    L_rotulo("En la tienda, manda ella", 120, 730, a="i", p=1, tam=60, color="ama", fijo=True, sombra=True, sale=2),
    L_titulo("¿Necesitabas *esa marca*?", 116, 790, a="i", p=3, tam=100, color="blanco", sombra=True, fijo=True, marca=3, dtMarca=20),
    L_rotulo("¿O solo necesitabas correr?", 120, 930, a="i", p=4, tam=84, color="ama", fijo=True, sombra=True)])

if __name__ == "__main__":
    G.escribe("DECATHLON")
