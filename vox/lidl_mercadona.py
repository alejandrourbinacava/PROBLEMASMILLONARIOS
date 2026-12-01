"""Guion tecnico de «Por que Lidl puede ser mas barato que Mercadona» — planos libres, estilo «versus».

    python lidl_mercadona.py            -> vox/lidl_mercadona.spec.json

Los numeros de fragmento son los de la locucion (56). Fuentes: config/guion_lidl_mercadona.md.
Estilo propio (ver vox/estilos.md): Anton en mayusculas, marcador amarillo, barrido de color en
las cartelas, golpe en cada corte, cartela de franja y tique de caja comparado.
"""
import os
from planos import *
AQUI = os.path.dirname(os.path.abspath(__file__))

MARCA = {"nombre": "LIDL", "color": "#0050AA", "claro": "#E6EEF9", "oscuro": "#06244F", "acento": "#FFE000"}
ESTILO = {"nombre": "versus", "fuentes": {"M Serif": "Anton-Regular.ttf", "M Black": "ArchivoBlack-Regular.ttf"},
          "trans": "barrido", "colores": ["#0050AA", "#FFE000", "#0A8F4E"], "golpe": True, "resalta": "marcador",
          "mayus": True, "cartela": "franja", "tinta": "#FFE000", "grano": 0.12, "filtro": "contrast(1.05) saturate(1.08)"}
G = Guion("lidl_mercadona", MARCA, medios=["parallax2/proyecto/stock_mercadona", "vox/media/mercadona_fuera", "vox/media/banco"], estilo=ESTILO)

LI, LI2 = "f_lidl_malaga", "f_lidl."
PAS, CAR, CAJA, CAM, NAVE = "supermarket_aisle_shelves", "shopping_carts_supermarket", "hands_checkout_scanner", "trucks_highway_aerial", "warehouse_racks"
ME, ME2, MESA = "mercadona_store_facade_street", "mercadona_sign_pylon", "calculator_papers"
VERDE, AZUL = "#2BE38A", "#5B84FF"
LIDL_PAISES = {c: "azul" for c in "AUT BEL BGR CHE CYP CZE DEU DNK EST FIN FRA GBR GRC HRV HUN IRL ITA LTU LUX LVA MLT NLD POL PRT ROU SRB SVK SVN SWE".split()}
LIDL_PAISES["ESP"] = "ambar"

# ---- el guion se escribe por PARRAFOS de la locucion; aqui se pasa a los fragmentos de la voz
import io, re, sys
from tecnico import trocea
_TXT = io.open(os.path.join(AQUI, "..", "..", "LIDL_MERCADONA", "locucion.txt"), encoding="utf-8").read()
_PARS = [x.strip() for x in _TXT.splitlines() if x.strip()]
_FR = trocea(_TXT)
_DE, _k = [], 0
for _pa in _PARS:
    ids, largo = [], 0
    while _k < len(_FR) and largo < len(_pa) - 5:
        ids.append(_k); largo += len(_FR[_k]) + 1; _k += 1
    _DE.append(ids)
assert _k == len(_FR), (_k, len(_FR))


def _frases(par):
    return [x for x in re.split(r"(?<=[.!?…])\s+", par) if x.strip()]


def R(ref):
    """(parrafo, frase | texto | fraccion) o parrafo -> (fragmento, texto literal)."""
    if isinstance(ref, int):
        return (_DE[ref][0], 0)
    q, k = ref
    if isinstance(k, float):
        return (_DE[q][0], 0) if k < 0.05 else _busca(q, _PARS[q][int(len(_PARS[q]) * k):][:18])
    if isinstance(k, int):
        fs = _frases(_PARS[q])
        if k >= len(fs):
            print("AVISO parrafo %d: frase %d de %d" % (q, k, len(fs)), file=sys.stderr)
            k = len(fs) - 1
        if k == 0:
            return (_DE[q][0], 0)
        return _busca(q, fs[k][:22])
    return _busca(q, k)


def _busca(q, trozo):
    for f in _DE[q]:
        if trozo.lower() in _FR[f].lower():
            return (f, 0) if _FR[f].lower().startswith(trozo.lower()) else (f, trozo)
    raise AssertionError("parrafo %d: no encuentro %r" % (q, trozo))


def P(de, pasos, items, **k):
    G.plano(R(de), [R(x) for x in pasos], items, **k)


_cap = G.cap
G.cap = lambda de, *a, **k: _cap(R(de), *a, **k)

# =============================================================== GANCHO
P(0, [(0, 0), (0, 1), (0, 2), (0, 3)], [
    tit("Dos *tiques*", y=105, tam=110),
    ticket(170, 220, [dict(t="Leche 1 l", v=["?"]), dict(t="Huevos x12", v=["?"]), dict(t="Aceite 1 l", v=["?"])], titulo="MERCADONA", w=700, p=2, rot=-3),
    ticket(1050, 240, [dict(t="Leche 1 l", v=["?"]), dict(t="Huevos x12", v=["?"]), dict(t="Aceite 1 l", v=["?"])], titulo="LIDL", w=700, p=3, rot=2.5),
    im("g_leche", 1720, 1080, 220, p=1, dt=4), im("g_huevos", 300, 1090, 380, p=1)], clips=[CAJA], luz=0.55)
P(1, [(1, 0), (1, 1), (1, 2)], [
    tit("Cuota del súper en *España*", y=105, tam=96),
    rejilla(100, 20, 540, 250, s=44, marcados=27, pm=0, color="humo", color2="verde"),
    chip("Mercadona · 27 de cada 100", 1500, 380, color="verde", tam=48),
    chip("Lidl · 7 de cada 100", 1500, 520, p=1, color="azul", tam=48),
    sello("½ tiendas · ⅕ plantilla", 1500, 720, p=2, tam=52, color="#FFE000")], fuente="Worldpanel 2026 · memorias de 2025", clips=[ME], luz=0.4)
P(2, [(2, 0), (2, 1), (2, 2)], [
    im("g_super_l", 480, 1000, 820), dato("60", 1380, 330, "ciudades donde Lidl es el más barato", tam=300, color="ambar", maxPie=820),
    chip("2025: 18", 1240, 690, p=1, color="humo", tam=52), sello("× 3", 1560, 690, p=2, tam=110, color="#FFE000")], fuente="OCU, 25-9-2026", clips=[LI], luz=0.5)
P(3, [(3, 0), (3, 1), (3, 2)], [
    im("g_super_l", 420, 1020, 520), im("g_super_m", 1340, 1060, 980, dt=5),
    tit("¿El pequeño, *más barato*?", y=110, tam=100), nota("tiene truco…", 960, 300, p=1, tam=100, color="#FFE000"),
    chip("Mirado desde Europa…", 960, 440, p=2, color="azul", tam=50)], clips=[PAS], luz=0.45, trans=True)
P(4, [(4, 0), (4, 1), (4, 2)], [
    detras("PUEDE", 960, 470, tam=420, color="#FFE000"), circulo(960, 470, 1250, 420, p=0, dt=10, color="#FFE000"),
    tit("No dice *«es»*", y=860, p=1, tam=110), eti("Enseguida verás por qué", 960, 960, p=2, tam=32)], clips=[CAR], luz=0.35)

# =============================================================== 1
G.cap(5, 1, "El *empate*", "Lo que dice la OCU", clips=[PAS], el="g_cesta", ew=760, ex=1500, ey=1030, nx=1380)
P((5, 1), [(5, 1), (5, 2), (5, 3)], [
    tit("Cada año, la *OCU* sale a apuntar", y=105, tam=90),
    dato("101.520", 400, 380, "precios", tam=170, color="blanco", desde=0), dato("690", 960, 380, "tiendas", p=1, tam=170, color="blanco", desde=0),
    dato("189", 1520, 380, "ciudades", p=1, dt=8, tam=170, color="blanco", desde=0),
    im("g_cesta", 960, 1060, 560, p=2), chip("244 productos", 1500, 860, p=2, color="ambar", tam=52)], fuente="OCU, 25-9-2026", clips=[CAJA], luz=0.4)
P(6, [(6, 0), (6, 1), (6, 2), (6, 3)], [
    tit("El súper más barato de España", y=105, tam=90),
    chip("Ni Lidl", 640, 280, p=1, color="azul", tam=60), chip("ni Mercadona", 1260, 280, p=1, dt=6, color="verde", tam=60),
    col("100", 420, 960, 300, "Dani", p=2, color="ambar", w=230, tam=80), col("102", 760, 960, 285, "Family Cash", p=2, dt=4, color="blanco", w=230, tam=80),
    col("102", 1100, 960, 285, "Tifer", p=2, dt=8, color="blanco", w=230, tam=80), col("103", 1440, 960, 270, "Alcampo · Supeco", p=3, color="blanco", w=230, tam=80)],
    fuente="OCU 2026 · índice de precios (100 = el más barato)", clips=[MESA], luz=0.35)
P(7, [(7, 0), (7, 1), (7, 2)], [
    im("g_super_m", 470, 1000, 760), im("g_super_l", 1450, 1000, 760, dt=4),
    tit("Prácticamente *empatados*", y=110, tam=110),
    dato("≈ 105", 470, 420, "Mercadona", p=1, tam=170, color="blanco"), dato("≈ 105", 1450, 420, "Lidl", p=1, dt=6, tam=170, color="blanco"),
    sello("A 5 puntos del más barato", 960, 640, p=2, tam=54, color="#FFE000")], fuente="OCU 2026, según la prensa", clips=[PAS], luz=0.45)
P(8, [(8, 0), (8, 1), (8, 2)], [
    tit("No en la foto: *en la dirección*", y=110, tam=96),
    eti("Cesta OCU, 2026 frente a 2025", 960, 230, p=2, tam=30),
    dato("−1,9 %", 500, 520, "Lidl", p=2, tam=200, color="cian"), dato("−1,8 %", 1420, 520, "Mercadona", p=2, dt=8, tam=200, color="verde"),
    nota("casi igual", 960, 840, p=2, dt=40, tam=90)], fuente="OCU, 25-9-2026", clips=[CAR], luz=0.4)
P(9, [(9, 0), (9, 1), (9, 2), (9, 3)], [
    tit("Envasados, enero-septiembre de 2026", y=105, tam=84),
    barra(560, 330, 380, t="Lidl −0,6 %", color="cian", p=1), barra(560, 470, 140, t="+0,2 %", color="verde", p=2),
    eti("Mercadona", 520, 508, p=2, a="d", tam=40), eti("Lidl", 520, 368, p=1, a="d", tam=40),
    sello("Lidl y Aldi: las únicas que bajan", 960, 760, p=3, tam=58, color="#FFE000")], fuente="Worldpanel, vía Merca2, 23-10-2026", clips=[NAVE], luz=0.35)
P(10, [(10, 0), (10, 1), (10, 2), (10, 3)], [
    hoja(2025), tit("Ojo: *esto se mueve*", 330, 160, a="i", tam=100),
    dato("+6,8 %", 960, 520, "Lidl en el estudio de la OCU de 2025", p=1, tam=260, color="rojo", maxPie=900),
    chip("Un año sube", 640, 860, p=2, color="rojo", tam=52), chip("al siguiente baja", 1280, 860, p=2, dt=8, color="cian", tam=52)],
    fuente="OCU, 24-9-2025", clips=[LI2], luz=0.4)
P(11, [(11, 0)], [detras("¿DE DÓNDE?", 960, 400, tam=300, color="#FFE000"), im("g_monedas", 1680, 1090, 220), tit("Sale el margen *para bajar*", y=880, tam=100)], clips=[MESA], luz=0.35, trans=True)

# =============================================================== 2
G.cap(12, 2, "El *tamaño*", "Primera pieza", clips=[CAM], el="g_camion_l", ew=980, ex=1380, ey=1010, nx=1450)
P((12, 1), [(12, 1), (12, 2), (12, 3)], [
    tit("Ventas *en España*", y=105, tam=96),
    col("≈ 40.000 M€", 640, 950, 600, "Mercadona", color="verde", w=360, tam=84), col("7.641 M€", 1280, 950, 115, "Lidl", p=1, color="cian", w=360, tam=84),
    sello("× 5", 1640, 420, p=2, tam=130, color="#2BE38A")], fuente="Mercadona y Lidl, ejercicio 2025", clips=[ME], luz=0.4)
P(13, [(13, 0), (13, 1), (13, 2), (13, 3)], [
    tit("Pero Lidl es *alemana*", y=105, tam=100), hoja(1973, x=260, y=320),
    chip("Grupo Schwarz", 960, 300, p=1, color="azul", tam=60), linea("Neckarsulm, Alemania", 560, 450, p=1, dt=10, tam=52),
    linea("1.ª tienda: Ludwigshafen", 560, 560, p=2, tam=52),
    dato("140.200 M€", 960, 820, "Lidl en todo el mundo", p=3, tam=200, color="ambar")], fuente="Schwarz Gruppe, ejercicio 2025", clips=[LI2], luz=0.4)
P(14, [(14, 0), (14, 1)], [
    mapa(paises=LIDL_PAISES, cx=560, cy=520, z=0.95), tit("Más de *3 veces* Mercadona", 1180, 140, a="i", tam=84),
    dato("12.900", 1500, 450, "tiendas Lidl", p=1, tam=170, color="cian"), dato("+30", 1500, 760, "países", p=1, dt=8, tam=170, color="ambar")],
    fuente="Lidl, junio de 2026")
P(15, [(15, 0), (15, 1), (15, 2)], [
    hoja(1994), tit("Llega a *España*", 330, 160, a="i", tam=100), linea("Primera tienda: Lérida", 330, 300, tam=54),
    dato("≈ 730", 600, 600, "tiendas", p=1, tam=200, color="blanco"), dato("14", 1300, 600, "grandes almacenes logísticos", p=1, dt=8, tam=200, color="cian", maxPie=700),
    nota("una pieza de una máquina continental", 960, 900, p=2, tam=74)], fuente="Lidl, informe de sostenibilidad 2025", clips=[NAVE], luz=0.4)
P(16, [(16, 0), (16, 1)], [
    tit("Un dato que *casi nadie conoce*", y=110, tam=96), im("g_camion_l", 960, 960, 1100, de="izq"),
    sello("Lidl compra en España más de lo que vende en España", 960, 380, p=1, tam=50, color="#FFE000")], clips=[CAM], luz=0.4)
P(17, [(17, 0), (17, 1), (17, 2)], [
    tit("Lidl en España, 2025", y=105, tam=96),
    col("8.400 M€", 560, 930, 560, "Compra a proveedores españoles", color="cian", w=330, tam=84),
    col("7.641 M€", 1060, 930, 510, "Vende aquí", p=1, color="blanco", w=330, tam=84),
    dato("≈ 4.255 M€", 1560, 420, "se van a otros Lidl de Europa", p=2, tam=120, color="ambar", maxPie=520),
    flecha(1260, 560, 1460, 560, p=2)], fuente="Lidl España, 2026", clips=["greenhouse_tomatoes"], luz=0.4)
P(18, [(18, 0), (18, 1), (18, 2), (18, 3)], [
    im("g_fabrica", 960, 1060, 780), tit("Piénsalo como *el fabricante*", y=105, tam=96),
    chip("Mercadona: el rey de España", 520, 330, p=1, color="verde", tam=50), chip("Lidl: media Europa", 1400, 330, p=2, color="azul", tam=50),
    sello("Pedido para 30 países = otro precio", 960, 520, p=3, tam=56, color="#FFE000")], clips=["bottling_line"], luz=0.4)

# =============================================================== 3
G.cap(19, 3, "Lo que *no hay*", "Segunda pieza", clips=[PAS], el="g_tomate1", ew=320, ex=1520, ey=1050, nx=1400)
P(20, [(20, 0), (20, 1), (20, 2)], [
    tit("Productos distintos en la tienda", y=105, tam=90),
    col("2.500", 520, 960, 100, "Lidl", color="cian", w=300, tam=90), col("8.000", 960, 960, 320, "Mercadona", p=1, color="verde", w=300, tam=90),
    col("+20.000", 1400, 960, 640, "Un híper grande", p=2, color="blanco", w=300, tam=90)], fuente="Lidl e informes de las empresas · Xataka", clips=[PAS], luz=0.35)
P(21, [(21, 0), (21, 1), (21, 2)], [
    dato("83 %", 960, 250, "de marca propia en Lidl", tam=210, color="ambar"),
    im("g_tomates6", 960, 930, 820, p=1, sale=2), im("g_tomate1", 960, 930, 220, p=2, de="pop"),
    tit("No hay seis tomates fritos. *Hay uno*", y=990, p=1, tam=72, max=1300)], fuente="Lidl, informe de sostenibilidad 2025", clips=["hacendado_sauces"], luz=0.35)
P(22, [(22, 0), (22, "comprar"), (22, "guardar"), (22, "colocar"), (22, "ni tirar"), (22, 2)], [
    tit("Cada producto que *no tienes*", y=105, tam=96),
    chip("No lo compras", 420, 300, p=1, color="humo", tam=50), chip("No lo guardas", 960, 300, p=2, color="humo", tam=50),
    chip("No lo colocas", 1500, 300, p=3, color="humo", tam=50), chip("No lo tiras", 960, 440, p=4, color="rojo", tam=56),
    par("IESE: menos gastos de administración, previsiones más fáciles, reposición más rápida, menos mermas", 360, 620, 1200, p=5, tam=48)],
    fuente="IESE Insight, «Hard discount retailers»", clips=[NAVE], luz=0.35)
P(23, [(23, 0), (23, 1)], [im("g_bandejas", 620, 1060, 760), tit("Una sola versión…", 1100, 300, a="i", tam=96), dato("+ volumen", 1450, 560, p=1, tam=160, color="cian"), dato("− precio", 1450, 780, p=1, dt=10, tam=160, color="ambar")], clips=["packaging_conveyor"], luz=0.4)
P(24, [(24, 0), (24, 1), (24, 2)], [
    tit("Mercadona *conoce el truco*", y=105, tam=96),
    lineal(960, 160, [[dict(src="g_tomates6", w=330, quita=1), dict(src="g_leche", w=150), dict(src="g_aceite", w=110, quita=1, dt=6), dict(src="g_huevos", w=260)]], w=1500, alto=420, hueco="FUERA", tamHueco=36),
    dato("−45 %", 960, 800, "de surtido en cinco años, según Kantar", p=1, dt=10, tam=180, color="verde"),
    nota("el mismo juego", 1540, 330, p=2, tam=80)], fuente="Kantar, vía Interempresas y Xataka, 2025", clips=[PAS], luz=0.35)

# =============================================================== 4
G.cap(25, 4, "Ofertas *contra* precio fijo", "Tercera pieza", clips=[CAR], el="g_taladro", ew=520, ex=1520, ey=1000, nx=1380)
P(26, [(26, 0), (26, 1), (26, 2), (26, 3)], [
    im("g_roig", 400, 1100, 520), hoja(1993, x=900, y=170), tit("Juan Roig", 980, 300, a="i", tam=100),
    chip("Adiós a las ofertas", 1250, 460, p=1, color="rojo", tam=56), linea("Ni 2×1, ni folletos", 980, 580, p=2, tam=52),
    sello("«Siempre Precios Bajos»", 1290, 780, p=3, tam=64, color="#2BE38A")], fuente="Distribución y Consumo, Ministerio de Agricultura", clips=[ME2], luz=0.35)
P(27, [(27, 0), (27, 1), (27, 2), (27, 3), (27, 4)], [
    tit("Lidl vive *de lo contrario*", y=105, tam=100),
    im("g_catalogo", 360, 760, 460, p=1, rot=-6), im("g_taladro", 960, 760, 380, p=3), im("g_freidora", 1520, 780, 380, p=3, dt=6),
    chip("Folleto cada semana", 360, 900, p=1, color="azul", tam=40), chip("El bazar", 1240, 900, p=3, color="ambar", tam=44),
    dato("10 millones", 960, 330, "usan Lidl Plus en España", p=4, tam=120, color="cian")], fuente="Lidl, septiembre de 2026", clips=[LI], luz=0.4)
P(28, [(28, 0), (28, 1)], [
    im("g_movil", 520, 1060, 420), dato("54 %", 1320, 380, "de las compras grandes, con la app", tam=230, color="ambar", maxPie=760),
    par("Bajar el precio a quien duda, *sin bajárselo a todo el mundo*", 960, 680, 880, p=1, tam=54)], fuente="Kantar, vía El Español", clips=[CAJA], luz=0.4)
P(29, [(29, 0), (29, 1), (29, 2), (29, 3)], [
    tit("El precio…", y=105, tam=100),
    chip("Mercadona: es el precio", 560, 320, p=1, color="verde", tam=54), chip("Lidl: depende del día y del móvil", 1300, 460, p=2, color="azul", tam=54),
    ticket(560, 560, [dict(t="Carro de la semana", v=["?"])], titulo="LIDL", w=800, p=3, rot=-2), nota("¿más barato? o no", 1520, 820, p=3, dt=12, tam=80)], clips=[CAJA], luz=0.4)
P(30, [(30, 0), (30, 1)], [
    hoja(2021, x=200, y=380), im("g_valla", 1180, 1130, 1100), tit("Un cartel en *Parla*", 90, 600, a="i", tam=80, max=520),
    ticket(720, 330, [dict(t="El mismo carro", v=["86,77 €", "101,98 €"], gana=0, p=1)], cols=["LIDL", "«EL OTRO»"], w=860, p=1, rot=0, tam=38)], fuente="Merca2, 13-4-2021", clips=["aerial_town_street"], luz=0.45)
P(31, [(31, 0), (31, 1), (31, 2)], [
    hoja(2023), tit("Otra vez", 330, 160, a="i", tam=100),
    ticket(560, 260, [dict(t="El mismo carro", v=["68,53 €", "77,16 €"], gana=0)], cols=["LIDL", "«EL OTRO»"], w=800, rot=1.5, tam=38),
    sello("Estudios encargados y pagados por Lidl", 960, 680, p=1, tam=50, color="#FF6A5C"), chip("Una sola ciudad: Alcalá de Henares", 960, 840, p=2, color="humo", tam=46)],
    fuente="Directo al Paladar, 5-7-2023", clips=[CAR], luz=0.4)
P(32, [(32, 0), (32, 1), (32, 2)], [
    hoja(2026), chip("Agosto", 470, 160, color="ambar", tam=44), dato("800", 760, 430, "productos rebajados «para siempre»", tam=260, color="cian", maxPie=760),
    dato("−8 %", 1460, 430, "la cesta, según Lidl", p=1, tam=230, color="ambar"), sello("Cifra de la empresa", 1100, 800, p=2, tam=56, color="#FF6A5C")],
    fuente="Alimarket, agosto de 2026", clips=[LI2], luz=0.4, trans=True)

# =============================================================== 5
G.cap(33, 5, "La *burrada*", "Cuarta pieza", clips=[ME], el="g_aceite", ew=260, ex=1560, ey=1050, nx=1380)
P(34, [(34, 0), (34, 1), (34, 2)], [
    hoja(2022), tit("Llega *la inflación*", 330, 160, a="i", tam=100),
    chip("Energía", 560, 380, tam=50, color="rojo"), chip("Transporte", 960, 380, dt=6, tam=50, color="rojo"), chip("Aceite", 1360, 380, dt=12, tam=50, color="rojo"),
    dato("+16,1 %", 960, 700, "la cesta de Mercadona, según la OCU", p=2, tam=230, color="rojo")], fuente="OCU vía elDiario.es, 27-9-2022", clips=[ME], luz=0.35)
P(35, [(35, 0), (35, "Hemos subido")], [
    im("g_roig", 420, 1100, 560), hoja(2023, x=900, y=170),
    cita("«Hemos subido una burrada los precios»", 900, 360, 900, p=1, tam=88), eti("Juan Roig, presidente de Mercadona", 900, 760, p=1, a="i", tam=30)],
    fuente="El Independiente, 14-3-2023", clips=[ME2], luz=0.3)
P(36, [(36, 0), (36, 1)], [
    tit("Su explicación", y=105, tam=100),
    col("+12 %", 640, 900, 520, "Sus costes", color="rojo", w=320, tam=96), col("≈ +10 %", 1180, 900, 430, "Sus precios", color="blanco", w=320, tam=96),
    nota("«nos comimos la diferencia»", 1480, 230, p=1, tam=58)], fuente="Juan Roig, 14-3-2023", clips=[MESA], luz=0.35)
P(37, [(37, 0), (37, 1), (37, 2)], [
    hoja(2022), dato("718 M€", 960, 360, "de beneficio", tam=230, color="blanco"),
    im("g_moneda", 760, 820, 200, p=1), dato("2 cts.", 1150, 740, "por cada euro", p=1, tam=150, color="ambar"),
    chip("De las más bajas de su historia", 960, 960, p=2, color="humo", tam=46)], fuente="Mercadona, resultados de 2022", clips=[MESA], luz=0.35)
P(38, [(38, 0), (38, 1), (38, 2), (38, 3)], [
    tit("Beneficio de *Mercadona*", y=105, tam=96),
    col("718", 380, 950, 240, "2022", color="blanco", w=260, tam=90), col("1.009", 780, 950, 340, "2023", p=1, color="verde", w=260, tam=90),
    col("1.384", 1180, 950, 460, "2024", p=2, color="verde", w=260, tam=90), col("1.729", 1580, 950, 580, "2025", p=3, color="ambar", w=260, tam=90),
    eti("Millones de euros", 1600, 230, a="c", tam=28), sello("4,5 cts. por euro", 760, 330, p=3, dt=12, tam=56, color="#FFE000")],
    fuente="Mercadona, resultados anuales", clips=[MESA], luz=0.3)
P(39, [(39, 0), (39, 1)], [
    tit("Margen neto, céntimos por euro", y=105, tam=90),
    col("1-2", 640, 920, 220, "Grandes cadenas europeas", color="humo", w=330, tam=100), col("4,5", 1180, 920, 600, "Mercadona 2025", dt=14, color="verde", w=330, tam=100),
    sello("Superar los 4 es raro", 1640, 520, p=1, tam=52, color="#FFE000")], fuente="Xataka, 11-3-2026", clips=[NAVE], luz=0.3)
P(40, [(40, 0), (40, 1), (40, 2)], [
    tit("Ganar dinero *no es malo*", y=105, tam=100), chip("780 M€ repartidos con la plantilla en 2025", 960, 270, color="verde", tam=44),
    im("g_empleados", 540, 1080, 700, p=1), dato("+ margen", 1360, 560, p=2, tam=170, color="ambar"),
    nota("= más donde elegir", 1360, 780, p=2, dt=14, tam=80)], fuente="Mercadona, resultados de 2025", clips=[ME], luz=0.35)
P(41, [(41, 0), (41, 1), (41, 2)], [
    im("g_super_l", 480, 1000, 780), dato("274 M€", 1360, 320, "Lidl España, 2025", tam=200, color="cian"),
    dato("≈ 3,6 cts.", 1360, 620, "por euro", p=1, tam=150, color="ambar"), chip("Sin dividendos, dice", 1360, 860, p=2, color="humo", tam=46)],
    fuente="Alimarket, 2026", clips=[LI], luz=0.4)
P(42, [(42, 0), (42, 1), (42, 2)], [
    tit("Ventas al año *por tienda*", y=105, tam=96),
    im("g_super_m", 560, 900, 720, p=1), im("g_super_l", 1380, 900, 430, p=1, dt=6),
    dato("≈ 25 M€", 560, 330, "un Mercadona", p=1, tam=150, color="verde"), dato("≈ 10,5 M€", 1380, 330, "un Lidl", p=1, dt=6, tam=150, color="cian"),
    nota("eficiencia: gana Mercadona", 1320, 1000, p=2, tam=66)], fuente="cálculo propio con las cuentas de 2025", clips=[CAR], luz=0.35, trans=True)

# =============================================================== 6
G.cap(43, 6, "No es *el sueldo*", "Un mito", clips=[CAJA], el="g_empleados", ew=860, ex=1420, ey=1080, nx=1360)
P(44, [(44, 0), (44, 1), (44, 2), (44, 3)], [
    tit("Ventas *por empleado*", y=105, tam=100),
    col("366.000 €", 680, 920, 520, "Lidl", p=1, color="cian", w=340, tam=80), col("370.000 €", 1240, 920, 525, "Mercadona", p=2, color="verde", w=340, tam=80),
    sello("Casi lo mismo", 1660, 420, p=3, tam=56, color="#FFE000")], fuente="cálculo propio y aproximado · cuentas de 2025", clips=[CAJA], luz=0.35)
P(45, [(45, 0), (45, 1), (45, 2)], [
    tit("Y en sueldos, *tampoco*", y=105, tam=100),
    dato("1.734 €", 560, 470, "brutos al mes al entrar en Mercadona", p=1, tam=170, color="verde", maxPie=760),
    dato("+15 %", 1400, 470, "Lidl, convenio hasta 2030", p=2, tam=200, color="cian")], fuente="Mercadona · Lidl, junio de 2026", clips=[ME2], luz=0.35)
P(46, [(46, 0), (46, 1)], [
    tit("El ahorro *sale de aquí*", y=105, tam=100),
    linea("Menos productos distintos", 420, 330, p=1, tam=60), linea("Compras para 30 países", 420, 470, p=1, dt=14, tam=60),
    linea("Más de 80 de cada 100 €, marca propia", 420, 610, p=1, dt=28, tam=60), im("g_bandejas", 1600, 1070, 420, p=1)], clips=[NAVE], luz=0.35)
P(47, [(47, 0), (47, 1), (47, 2), (47, 3)], [
    tit("Cuota de *Lidl* en España", y=105, tam=96),
    serie(300, 900, 1200, 600, [dict(v=[2.3, 4.8, 6.9, 7.3], color="cian", t="7,3 %")], ejes=["Hace 20 años", "2020", "2025", "2026"], maximo=8, p=1, dur=80),
    sello("Récord", 1660, 540, p=3, tam=64, color="#FFE000")], fuente="Worldpanel, vía El Español y Alimarket", clips=[LI2], luz=0.3)
P(48, [(48, 0), (48, 1)], [im("g_super_m", 1240, 1040, 1000), dato("27 %", 440, 380, "Mercadona", tam=260, color="verde"), sello("Todo el año sin crecer", 470, 720, p=1, tam=52, color="#FF6A5C")], fuente="Worldpanel, 2026", clips=[ME], luz=0.4)
P(49, [(49, 0), (49, 1), (49, 2)], [
    tit("La tendencia juega *a favor de los dos*", y=105, tam=90),
    reparto(260, 360, 1400, [dict(v=38.9, t="Surtido corto 38,9 %", color="cian"), dict(v=61.1, t="El resto", color="humo")], p=1),
    im("g_blancos", 960, 1000, 860, p=2), chip("Casi la mitad: marca blanca", 960, 560, p=2, color="ambar", tam=52)], fuente="Worldpanel, vía Alimarket y Merca2, 2026", clips=[PAS], luz=0.35)
P(50, [(50, 0), (50, 1), (50, 2)], [
    tit("Juana Roig", 120, 150, a="i", tam=100), eti("Mercadona, entrevista en Itnig", 124, 230, tam=28),
    cita("«Lidl es muy potente. Lo hace muy bien»", 120, 380, 1100, p=1, tam=84), nota("un competidor del que aprender", 1300, 860, p=2, tam=80)],
    fuente="Vozpópuli, 13-2-2023", clips=[ME2], luz=0.3, trans=True)

# =============================================================== CIERRE
G.cap(51, 7, "*Depende*", "Entonces, ¿es más barato?", clips=[CAR], el="g_cesta", ew=700, ex=1500, ey=1040, nx=1380)
P(52, [(52, 0), (52, 1), (52, 2), (52, 3)], [
    tit("Depende…", y=105, tam=110),
    chip("De tu ciudad: en 60, sí", 520, 330, color="azul", tam=50),
    chip("De tu cesta: en la económica, Mercadona bajó más", 960, 500, p=2, color="verde", tam=46),
    chip("Del año: en 2025, Lidl subía", 1380, 670, p=3, color="rojo", tam=50),
    eti("−5,6 % frente a −4,7 %", 960, 570, p=2, dt=10, tam=28)], fuente="OCU 2025 y 2026", clips=[CAR], luz=0.35)
P(53, [(53, 0), (53, 1), (53, 2), (53, 3)], [
    tit("Por qué *puede* serlo", y=105, tam=100),
    mapa(paises=LIDL_PAISES, cx=560, cy=520, z=0.95, op=0.5),
    linea("Compra para media Europa", 820, 330, p=1, tam=58), linea("Menos productos, más de cada uno", 820, 470, p=2, tam=58),
    linea("Ofertas frente a precio fijo", 820, 610, p=3, tam=58)])
P(54, [(54, 0), (54, 1)], [
    dato("1.310 €", 960, 420, "al año, entre el súper más caro y el más barato de tu ciudad", tam=300, color="ambar", maxPie=1300),
    chip("1 de cada 5 € de la compra", 960, 780, p=1, color="humo", tam=52)], fuente="OCU, 25-9-2026", clips=[CAJA], luz=0.3)
P(55, [(55, 0), (55, "en qué ciudad"), (55, "Con qué cesta"), (55, "Y en qué año")], [
    tit("Antes de decir cuál es más barato…", y=150, tam=90),
    nota("¿en qué ciudad?", 520, 420, p=1, tam=100), nota("¿con qué cesta?", 1300, 560, p=2, tam=100, color="#2BE38A"), nota("¿y en qué año?", 760, 760, p=3, tam=110, color="#5B84FF")],
    clips=[PAS], luz=0.3)

if __name__ == "__main__":
    G.escribe("LIDL_MERCADONA")
