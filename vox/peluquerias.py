"""Peluquerias · «Por que hay una peluqueria en cada calle (y por que siempre abre otra)» — edicion «lienzo»
(Vox x Johnny Harris, remotion/src/vox/video/lienzo.tsx). Referencia: vox/ryanair.py.

Papel crema con la serif antigua (C Old) y una camara que viaja. Pieza propia: LA CALLE dibujada a trazo (bajos
a los dos lados, cada peluqueria un punto, fotos reales clavadas encima como en un mapa de Johnny Harris) que
vuelve tres veces: «mira tu calle», «dos empresas, un local» y la persiana que baja mientras otra sube.
Ademas: la BANERA (abren mas de las que cierran), la cuenta en cadena (facturacion / empresas / dias / clientes)
y la pareja de barras empresas +26 % frente a personas +2,8 %. Metraje real de fachadas espanolas del stock.
Cifras: PELUQUERIAS_CALLE/notas.md. La version anterior («agenda») esta en vox/flujo/viejos/peluquerias_libre.py.

    python peluquerias.py      -> vox/peluquerias.spec.json
"""
import re
from planos import *

MARCA = {"nombre": "PELUQUERÍAS", "color": "#264653", "claro": "#EEE6DC", "oscuro": "#1E1A17", "acento": "#F4D35E"}
PX = "parallax2/proyecto/"
G = Guion("peluquerias", MARCA, medios=[PX + "stock_peluqueria", PX + "stock_farmacia"],
          estilo=dict(nombre="vox_jh_peluquerias", cortes=["corte"], grano=0.06, vineta=0.2))
G.relevo = False
G.paleta = dict(papel="#EEE6DC", rojo="#C2464E", azul="#264653", ama="#F4D35E", serif="C Old", texto="#665A50")
P = por_parrafos(G, "PELUQUERIAS_CALLE")
LZ = G.lienzo
_ROT = L_rotulo


def L_rotulo(t, x, y, tam=64, **k):
    """El rotulo condensado (mayusculas, mascara de linea) recorta tildes y la virgulilla de la Ñ: si el texto las
    lleva, sale como titulo en la serif del video, que no las corta."""
    if re.search("[áéíóúÁÉÍÓÚñÑ]", t):
        return L_titulo(t, x, y, tam=round(tam * 0.82), **k)
    return _ROT(t, x, y, tam=tam, **k)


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


def tacha(x, y, ancho, p=0, dt=0, color="rojo", w=7, sale=None):
    return L_traza([[x - ancho / 2, y + 4], [x + ancho / 2, y - 4]], p=p, dt=dt, w=w, color=color, dur=10, sale=sale)


def ancho_pildora(t, tam):
    return 0.55 * tam * len(t) + 1.4 * tam


# ------------------------------------------------------------ la calle (pieza propia)
CW, NC, X0 = 250, 7, 85   # ancho de cada bajo, bajos por acera, arranque
YA, YB, HB = 300, 670, 170   # acera de arriba (bajos de 300 a 470), acera de abajo (670 a 840)


def loc(i, fila=0):
    """Centro del bajo i (fila 0 = acera de arriba, 1 = acera de abajo)."""
    return [X0 + CW * (i + 0.5), YA + HB / 2 if fila == 0 else YB + HB / 2]


def bajo(i, fila, p=0, dt=0):
    """Un local a trazo: fachada con su puerta hacia la acera."""
    x0, x1 = X0 + CW * i + 12, X0 + CW * (i + 1) - 12
    y0 = YA if fila == 0 else YB
    y1 = y0 + HB
    xd = (x0 + x1) / 2
    puerta = [[xd - 30, y1], [xd - 30, y1 - 60], [xd + 30, y1 - 60], [xd + 30, y1]] if fila == 0 else              [[xd - 30, y0], [xd - 30, y0 + 60], [xd + 30, y0 + 60], [xd + 30, y0]]
    return [L_traza([[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]], p=p, dt=dt, w=3, color="tinta", dur=14),
            L_traza(puerta, p=p, dt=dt + 8, w=2, color="gris", dur=8)]


def calle(dt=0, p=0, rapido=False):
    k = 1 if rapido else 3
    it = [x for i in range(NC) for x in bajo(i, 0, p=p, dt=dt + k * i) + bajo(i, 1, p=p, dt=dt + 4 + k * i)]
    return it + [
            L_traza([[X0 - 40, 500], [X0 + NC * CW + 40, 500]], p=p, dt=dt, w=4, color="tinta", dur=20),
            L_traza([[X0 - 40, 640], [X0 + NC * CW + 40, 640]], p=p, dt=dt + 4, w=4, color="tinta", dur=20),
            ] + [L_traza([[X0 + 30 + 180 * j, 570], [X0 + 120 + 180 * j, 570]], p=p, dt=dt + 10 + j, w=3, color="gris", dur=6) for j in range(10)]


def pelu(i, fila=0, p=0, dt=0, color="rojo", texto="peluquería", pulso=False, sale=None):
    x, y = loc(i, fila)
    dy = -30 if fila == 0 else 10
    return [L_punto(x, y + dy, p=p, dt=dt, r=20, color=color, pulso=pulso, sale=sale),
            L_texto(texto, x, y + dy + (-40 if fila == 0 else 38), p=p, dt=dt + 4, tam=20, color=color, sale=sale)]


# ============================================================ 0-4 · gancho
abre(0, [(0, 0)], "peluqueros_5014219243_9019", "España · 2020", "Las peluquerías, cerradas por ley")

LZ(1, [(1, 0), (1, "Y aun así"), (1, "Casi cuatro mil")], [
    L_archivo(560, 470, w=860, c=0),
    L_texto("Ese año, el sector", 1450, 230, dt=4),
    L_flecha([[1220, 330], [1220, 560]], w=8, dur=14, dt=6),
    L_rotulo("Facturó", 1300, 400, a="i", tam=56, dt=8),
    L_cifra("−25,8 %", 1300, 500, a="i", tam=120, color="rojo", dt=14, fija=True),
    L_flecha([[1220, 900], [1220, 680]], p=1, w=8, dur=14, color="azul"),
    L_rotulo("Empresas", 1300, 700, a="i", p=1, dt=4, tam=56, color="azul"),
    L_cifra("+4.394", 1300, 800, a="i", p=2, tam=120, color="azul"),
    L_texto("más que el año anterior", 1305, 880, a="i", p=2, dt=12)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=1, x=1000, y=580, z=1.0, dur=26)],
   clips=["salon_mirror_chairs_2"], fuente="INE, Estadística Estructural de Empresas (CNAE 9602)")

LZ(2, [(2, 0), (2, "Seguramente"), (2, "O una barbería"), (2, "Y es fácil")], [
    calle(),
    L_rotulo("Tu calle", X0, 200, a="i", tam=64, dt=10),
    pelu(2, p=1), pelu(5, p=1, dt=14),
    L_archivo(loc(2)[0], 175, w=300, c=0, p=1, dt=6),
    pelu(4, 1, p=2, color="azul", texto="barbería nueva"),
    L_archivo(loc(4)[0], 955, w=300, c=1, p=2, dt=6),
    L_nota("«las peluquerías nunca cierran»", 560, 965, p=3, tam=52)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=1, x=960, y=560, z=1.03, dur=40), dict(p=3, x=980, y=580, z=1.0, dur=30)],
   clips=["peluquer_a_granada_6851985914_9025", ("peluquer_a_urbano_col_n_10_9026", 2)])

LZ(3, [(3, 0), (3, "Según el ine"), (3, "Y algunas")], [
    calle(rapido=True),
    pelu(2), pelu(5), pelu(4, 1, color="azul", texto="barbería nueva"),
    L_foto("g_persiana", loc(6)[0], 466, 170, dt=8),
    L_archivo(loc(6)[0], 175, w=300, c=0, dt=4),
    L_pildora("INE: cierran como cualquier otro negocio", 700, 960, p=1, color="tinta", tam=40),
    L_nota("y algunas, más", 1550, 965, p=2, tam=60)],
   cam=[dict(x=1000, y=540, z=1.02), dict(p=1, x=960, y=560, z=1.0, dur=24)],
   clips=["dania_peluquer_a_establecimiento_cerrado_en_9004"], fuente="INE, Coyuntura Demográfica de Empresas")

LZ(4, [(4, 0), (4, "¿Y por qué"), (4, "Para entenderlo")], [
    L_titulo("¿Por qué hay una peluquería *en cada calle*?", 160, 180, a="i", tam=72, marca=0, dtMarca=30),
    L_texto("¿Y por qué, cada vez que una cierra, parece que abre otra?", 165, 270, a="i", p=1),
    L_archivo(1560, 720, w=520, c=0, dt=6),
    L_traza([[200, 900], [1000, 900]], p=2, w=3, color="tinta", dur=14),
    L_flecha([[220, 880], [940, 480]], p=2, dt=6, w=7, color="rojo", dur=22),
    L_rotulo("Peluquerías", 960, 440, a="i", p=2, dt=24, tam=56, color="rojo"),
    L_flecha([[220, 880], [940, 830]], p=2, dt=14, w=7, color="azul", dur=22),
    L_rotulo("Peluqueros", 960, 820, a="i", p=2, dt=32, tam=56, color="azul"),
    L_nota("un dato muy raro", 600, 1000, p=2, dt=40, tam=56)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=960, y=580, z=1.0, dur=26)],
   clips=["barber_shop_interior_1"])

# ============================================================ 5-9 · parte 1: el mito
capitulo(5, 1, "El mito *de que no cierran*", "Lo que dice el INE", "fachada_antiguo_sal_n_de_peluqueria_9039")

LZ((5, "Y mira el sector"), [(5, "Y mira el sector"), (5, "También entran")], [
    L_texto("Servicios personales (esquema)", 680, 230, dt=2),
    L_traza([[160, 290], [1200, 290], [1200, 930], [160, 930], [160, 290]], w=4, color="tinta", dur=30),
    L_mancha([[176, 306], [900, 306], [900, 914], [176, 914]], dt=14, color="rojo", op=0.85),
    L_rotulo("Peluquería", 538, 560, dt=22, tam=64, color="blanco"), L_rotulo("y estética", 538, 640, dt=26, tam=64, color="blanco"),
    L_texto("la mayor parte", 538, 720, dt=30, color="blanco"),
    L_traza([[916, 306], [916, 914]], p=1, w=3, color="tinta"),
    L_traza([[916, 500], [1184, 500]], p=1, dt=4, w=3, color="tinta"), L_traza([[916, 700], [1184, 700]], p=1, dt=8, w=3, color="tinta"),
    L_texto("Lavanderías", 1050, 400, p=1, dt=6, tam=22), L_texto("Funerarias", 1050, 600, p=1, dt=12, tam=22),
    L_texto("Tatuajes", 1050, 810, p=1, dt=18, tam=22),
    L_archivo(1560, 600, w=560, c=0, dt=8)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=1, x=980, y=580, z=1.02, dur=24)],
   clips=["hairdresser_smiling_client_17"], fuente="INE, Coyuntura Demográfica de Empresas (CNAE 96)")

LZ(6, [(6, 0), (6, "Nueve meses"), (6, "Prácticamente")], [
    L_texto("Autónomos de servicios personales · enero de 2026", 160, 220, a="i", dt=2),
    L_cifra("187.502", 160, 340, a="i", tam=150, color="azul", dt=4),
    [L_punto(220 + 110 * j, 560, p=1, dt=3 * j, r=34, color="gris" if j == 9 else "azul", pulso=False) for j in range(10)],
    L_texto("nueve meses después, 1 de cada 10 ya no seguía activo", 715, 640, p=1, dt=34),
    L_barra(460, 790, 627, p=2, color="azul", h=54, etiqueta="Peluquería y cía.", valor="89,6 % siguen", tamE=32, tamV=40),
    L_barra(460, 880, 629, p=2, dt=10, color="gris", h=54, etiqueta="Toda la economía", valor="89,9 %", tamE=32, tamV=40),
    L_archivo(1560, 420, w=560, c=0, dt=6)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=960, y=580, z=1.0, dur=24)],
   clips=["scissors_hair_close_up_8"], fuente="INE, Coyuntura Demográfica de Empresas (cohorte 1-1-2026)")

LZ(7, [(7, 0), (7, "Eran cincuenta"), (7, "En solo nueve"), (7, "En el conjunto")], [
    L_titulo("Con empleados, *es peor*", 160, 180, a="i", tam=80, marca=0, dtMarca=20),
    L_cifra("50.212", 160, 340, a="i", p=1, tam=140, color="azul"), L_texto("negocios con asalariados", 165, 430, a="i", p=1, dt=10),
    L_rotulo("Peluquería y cía.", 160, 560, a="i", p=2, tam=44),
    [L_punto(620 + 100 * j, 560, p=2, dt=3 * j, r=32, color="rojo" if j == 0 else "azul", pulso=False) for j in range(6)],
    L_rotulo("1 de cada 6", 1260, 560, a="i", p=2, dt=22, tam=56, color="rojo"),
    L_rotulo("Toda la economía", 160, 700, a="i", p=3, tam=44),
    [L_punto(620 + 75 * j, 700, p=3, dt=3 * j, r=24, color="rojo" if j == 0 else "gris", pulso=False) for j in range(8)],
    L_rotulo("1 de cada 8", 1260, 700, a="i", p=3, dt=26, tam=56, color="tinta"),
    L_texto("dejaron de tener asalariados en nueve meses", 620, 800, a="i", p=2, dt=30),
    L_archivo(1560, 280, w=480, c=0, dt=6)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=2, x=960, y=560, z=1.0, dur=24)],
   clips=["hair_washing_sink_12"], fuente="INE, Coyuntura Demográfica de Empresas (cohorte 1-1-2026)")

LZ(8, [(8, 0), (8, "El veintitrés"), (9, 0), (9, "Es un negocio")], [
    L_texto("Empresas con asalariados de 5 años o menos que dejaron de tenerlos", 960, 220, dt=2),
    L_barra(560, 380, 936, color="rojo", etiqueta="Peluquería y cía.", valor="23,4 %", dt=6),
    L_barra(560, 510, 752, p=1, color="gris", etiqueta="Toda la economía", valor="18,8 %"),
    L_nota("casi 1 de cada 4", 1200, 640, p=1, dt=16, tam=60),
    L_titulo("La peluquería *no es un refugio*", 960, 1180, p=2, dt=14, tam=96, marca=2, dtMarca=14),
    L_archivo(560, 1460, w=560, c=0, p=3),
    L_nota("mucha gente lo intenta", 1350, 1400, p=3, dt=6, tam=60), L_nota("y mucha gente lo deja", 1350, 1500, p=3, dt=24, tam=60)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=960, y=1300, z=1.0, dur=30)],
   clips=["keys_handover_36"], fuente="INE, Coyuntura Demográfica de Empresas (cohorte 1-1-2026)")

# ============================================================ 10-17 · parte 2: abren mas de las que cierran
capitulo(10, 2, "Abren *más de las que cierran*", "Empresas de peluquería y belleza, 2018-2024", "peluquer_a_chelo_campos_valencia_de_9024")

LZ(11, [(11, 0), (11, "En dos mil veinticuatro"), (11, "Casi veintinueve")], [
    L_traza([[520, 300], [520, 880], [1300, 880], [1300, 300]], w=6, color="tinta", dur=30),
    L_flecha([[260, 200], [600, 200], [600, 330]], w=10, color="azul", dur=20, dt=10),
    L_rotulo("Abren", 260, 150, a="i", tam=56, color="azul", dt=14),
    L_flecha([[1240, 880], [1240, 1000], [1500, 1000]], w=6, color="rojo", dur=16, dt=18),
    L_rotulo("Cierran", 1530, 1000, a="i", tam=56, color="rojo", dt=22),
    L_mancha([[526, 874], [1294, 874], [1294, 640], [526, 640]], dt=20, color="azul", op=0.35),
    L_texto("2018 · 111.588 empresas", 910, 760, dt=26),
    L_mancha([[526, 640], [1294, 640], [1294, 480], [526, 480]], p=1, color="azul", op=0.55),
    L_texto("2024 · 140.439 empresas", 910, 560, p=1, dt=8, color="blanco"),
    L_cifra("+26 %", 1370, 520, a="i", p=2, tam=160, color="rojo"),
    L_texto("casi 29.000 más en seis años", 1375, 630, a="i", p=2, dt=10),
    L_archivo(1650, 260, w=380, c=0, dt=8)],
   cam=[dict(x=960, y=560, z=0.95), dict(p=2, x=1000, y=570, z=0.95, dur=24)],
   clips=["hair_tools_table_25"], fuente="INE, Estadística Estructural de Empresas (CNAE 9602), 2018-2024")

LZ(12, [(12, 0), (12, "uñas"), (12, "No las separa"), (12, "Pero el patrón")], [
    L_texto("Lo que cuenta el INE en esa cifra", 760, 200, dt=2),
    L_tabla(160, 280, 3, 1, 400, 220, color="tinta", w=3, dt=4),
    L_pildora("Peluquerías", 360, 390, color="rojo", tam=40, dt=10),
    L_pildora("Barberías", 760, 390, color="rojo", tam=40, dt=16),
    L_pildora("Estética", 1160, 390, color="rojo", tam=40, dt=22),
    L_texto("uñas · cejas · depilación", 1160, 560, p=1),
    L_nota("no las separa", 760, 640, p=2, tam=60),
    L_titulo("El patrón *vale para todas*", 760, 820, p=3, tam=72, marca=3, dtMarca=14),
    L_archivo(1600, 760, w=460, c=0, p=1, dt=4)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=3, x=960, y=580, z=1.0, dur=24)],
   clips=["beauty_salon_entrance_6"], fuente="INE, Estadística Estructural de Empresas (CNAE 9602)")


def ye(v):
    return 900 - (v - 100000) * 0.012   # eje de empresas


AN = {2018: 260, 2019: 480, 2020: 700, 2021: 920, 2022: 1140, 2023: 1360, 2024: 1580}
LZ(13, [(13, 0), (13, "El número subió"), (13, "Subió en dos mil"), (14, 0), (14, "Ni un solo")], [
    L_traza([[180, 930], [1680, 930]], w=3, color="tinta", dur=20),
    [L_texto(str(a), x, 970, dt=8) for a, x in AN.items()],
    L_punto(AN[2018], ye(111588), dt=12, pulso=False, color="azul"), L_texto("111.588", AN[2018], ye(111588) - 50, dt=14),
    L_punto(AN[2019], ye(116558), p=1, pulso=False, color="azul"), L_texto("116.558", AN[2019], ye(116558) - 50, p=1, dt=4),
    L_traza([[AN[2018], ye(111588)], [AN[2019], ye(116558)]], p=1, w=5, color="azul", dur=12),
    L_punto(AN[2020], ye(120952), p=2, pulso=False, color="rojo"), L_texto("120.952", AN[2020], ye(120952) - 50, p=2, dt=4),
    L_traza([[AN[2019], ye(116558)], [AN[2020], ye(120952)]], p=2, w=5, color="rojo", dur=12),
    L_nota("con los salones cerrados", AN[2020] + 40, ye(120952) + 110, p=2, dt=10, tam=50),
    L_archivo(1650, 720, w=320, c=0, p=2, dt=6),
    [L_pildora("subió", AN[a], 380 + 0 * j, p=3, dt=6 * j, color="azul", tam=32) for j, a in enumerate((2021, 2022, 2023))],
    L_traza([[AN[2020], ye(120952)], [AN[2024], ye(140439)]], p=3, dt=10, w=3, color="azul", dur=30),
    L_punto(AN[2024], ye(140439), p=3, dt=30, pulso=False, color="azul"), L_texto("140.439", AN[2024], ye(140439) - 50, p=3, dt=32),
    L_rotulo("Ni un solo año a la baja", 960, 140, p=4, tam=64, color="rojo")],
   cam=[dict(x=960, y=600, z=1.0), dict(p=3, x=960, y=560, z=1.0, dur=24)],
   clips=["mural_peluqueria_9014"], fuente="INE, Estadística Estructural de Empresas (CNAE 9602). Sin dato propio de 2021-2023 en pantalla")

LZ(15, [(15, 0), (15, "De cuatro mil"), (15, "Y el número")], [
    L_texto("2020, el año del cierre", 700, 190, dt=2),
    L_traza([[260, 880], [1140, 880]], w=3, color="tinta", dur=16),
    L_mancha([[340, 880], [580, 880], [580, 880 - 4347 * 0.12], [340, 880 - 4347 * 0.12]], dt=8, color="gris"),
    L_texto("2019 · 4.347 M€", 460, 920, dt=10),
    L_mancha([[760, 880], [1000, 880], [1000, 880 - 3226 * 0.12], [760, 880 - 3226 * 0.12]], p=1, color="rojo"),
    L_texto("2020 · 3.226 M€", 880, 920, p=1, dt=4),
    L_cifra("−25,8 %", 880, 400, p=1, dt=10, tam=90, color="rojo", fija=True),
    L_texto("facturación", 700, 270, dt=4),
    L_pildora("Empresas: 3,8 % más", 1560, 760, p=2, color="azul", tam=48),
    L_flecha([[1560, 700], [1560, 560]], p=2, dt=8, w=7, color="azul"),
    L_archivo(1560, 380, w=520, c=0, dt=6)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=2, x=980, y=560, z=1.0, dur=24)],
   clips=["peluquer_a_castillo_9022"], fuente="INE, Estadística Estructural de Empresas (cálculo sobre CNAE 9602)")


def yp(v):
    return 700 - (v - 200000) * 0.025   # eje de personas ocupadas


LZ(16, [(16, 0), (16, "Ese año bajó"), (16, "Y en dos mil veintidós"), (17, 0)], [
    L_titulo("El empleo *aguantó*", 160, 170, a="i", tam=80, marca=0, dtMarca=16),
    L_traza([[200, 820], [1300, 820]], w=3, color="tinta", dur=16),
    [L_texto(str(a), x, 860, dt=6) for a, x in ((2018, 300), (2020, 750), (2022, 1200))],
    L_punto(300, yp(216227), dt=8, pulso=False, color="azul"), L_texto("216.227", 300, yp(216227) - 50, dt=10),
    L_traza([[300, yp(216227)], [750, yp(205337)]], p=1, w=5, color="rojo", dur=14),
    L_punto(750, yp(205337), p=1, dt=10, pulso=False), L_texto("205.337 personas", 750, yp(205337) + 50, p=1, dt=12),
    L_traza([[300, yp(216227)], [1300, yp(216227)]], p=2, w=2, color="gris", dur=20),
    L_traza([[750, yp(205337)], [1200, yp(218085)]], p=2, dt=6, w=5, color="azul", dur=14),
    L_punto(1200, yp(218085), p=2, dt=18, pulso=False, color="azul"), L_texto("218.085", 1200, yp(218085) - 50, p=2, dt=20),
    L_nota("ya por encima de antes de la pandemia", 1000, 730, p=2, dt=26, tam=48),
    L_archivo(1650, 560, w=440, c=0, dt=8),
    L_titulo("¿Qué negocio *crece* justo el año en que lo cierran?", 960, 1420, p=3, tam=80, ancho=1500, marca=3, dtMarca=20),
    L_archivo(960, 1720, w=420, c=0, p=3, dt=10)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=3, x=960, y=1450, z=1.0, dur=26)],
   clips=["stylist_talking_client_21"], fuente="INE, Estadística Estructural de Empresas (CNAE 9602)")

# ============================================================ 18-28 · parte 3: mas jefes que peluqueros
capitulo(18, 3, "Más jefes *que peluqueros*", "El dato clave", "barber_trimmer_beard_16")

LZ(19, [(19, 0), (19, "En dos mil veinticuatro"), (19, "Solo un dos")], [
    L_texto("2018 → 2024", 960, 220, dt=2),
    L_barra(560, 380, 1040, color="rojo", etiqueta="Empresas", valor="+26 %", dt=6),
    L_texto("de 111.588 a 140.439", 1080, 450, dt=20),
    L_barra(560, 580, 112, p=1, color="azul", etiqueta="Personas que trabajan", valor="+2,8 %"),
    L_texto("de 216.227 a 222.248", 760, 650, p=1, dt=10),
    L_circulo(765, 580, 160, 50, p=2, dt=4, color="azul"),
    L_archivo(1500, 840, w=480, c=0, p=1, dt=6)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=2, x=960, y=560, z=1.0, dur=24)],
   clips=["hair_coloring_13"], fuente="INE, Estadística Estructural de Empresas (CNAE 9602)")


def xp(v):
    return 300 + (v - 1.0) * 1300   # personas por empresa: 1,0 -> x=300 ; 2,0 -> x=1600


LZ(20, [(20, 0), (20, "En dos mil dieciocho"), (20, "En dos mil veinticuatro"), (20, "Cada vez más")], [
    L_cifra("× 9", 300, 260, tam=170, color="rojo", fija=True),
    L_texto("las empresas crecieron más de nueve veces más deprisa", 520, 230, a="i", dt=10),
    L_texto("que la gente que trabaja en ellas", 520, 280, a="i", dt=14),
    L_texto("Personas por empresa, de media", 950, 480, p=1),
    L_traza([[xp(0.95), 640], [xp(2.05), 640]], p=1, w=3, color="tinta", dur=16),
    [L_texto(t, xp(v), 690, p=1, dt=8) for v, t in ((1.0, "1"), (1.5, "1,5"), (2.0, "2"))],
    L_punto(xp(1.94), 640, p=1, dt=10, r=20, color="azul", pulso=False), L_rotulo("1,94", xp(1.94), 580, p=1, dt=12, tam=56, color="azul"),
    L_texto("2018", xp(1.94), 740, p=1, dt=14),
    L_flecha([[xp(1.92), 610], [xp(1.6), 610]], p=2, w=5, dur=16),
    L_punto(xp(1.58), 640, p=2, dt=14, r=20, color="rojo", pulso=False), L_rotulo("1,58", xp(1.58), 580, p=2, dt=16, tam=56, color="rojo"),
    L_texto("2024", xp(1.58), 740, p=2, dt=18),
    L_traza([[xp(1.0), 560], [xp(1.0), 720]], p=3, w=6, color="tinta", dur=10),
    L_nota("una persona por negocio", xp(1.0) + 40, 820, p=3, dt=8, tam=56),
    L_archivo(1650, 920, w=400, c=0, p=3, dt=4)],
   cam=[dict(x=960, y=440, z=1.0), dict(p=1, x=960, y=600, z=1.0, dur=24)],
   clips=["hair_dye_mixing_24"], fuente="INE (cálculo sobre la Estadística Estructural de Empresas)")

abre(21, [(21, 0), (21, "Hay muchos")], "barber_shop_interior_1", extra=[
    L_rotulo("No hay muchos más peluqueros", 120, 760, a="i", tam=84, color="blanco", fijo=True, sombra=True, dt=6),
    L_rotulo("Hay muchos más jefes", 120, 880, a="i", tam=96, color="ama", fijo=True, sombra=True, p=1)])

K = 1400 / 222248
LZ(22, [(22, 0), (22, "En dos mil veinticuatro"), (22, "Las demás")], [
    L_texto("Personas que trabajan en el sector · 2024", 260, 300, a="i", dt=2),
    L_cifra("222.248", 260, 420, a="i", tam=130, color="tinta", dt=4),
    L_barra(260, 600, 1400, p=1, color="gris", h=110, dur=14),
    L_barra(260, 600, round(104899 * K), p=1, dt=10, color="azul", h=110, dur=22),
    L_rotulo("104.899 con nómina", 290, 600, a="i", p=1, dt=30, tam=48, color="blanco"),
    L_mancha([[260 + round(104899 * K), 545], [1660, 545], [1660, 655], [260 + round(104899 * K), 655]], p=2, color="rojo", op=0.85),
    L_rotulo("≈ 117.000 sin nómina", 1630, 600, a="d", p=2, dt=8, tam=48, color="blanco"),
    L_texto("titulares que trabajan por su cuenta", 1660, 700, a="d", p=2, dt=14),
    L_texto("o familiares que echan una mano", 1660, 745, a="d", p=2, dt=18),
    L_archivo(1450, 330, w=440, c=0, dt=8)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=980, y=560, z=1.0, dur=24)],
   clips=["hairdresser_smiling_client_17"], fuente="INE, Estadística Estructural de Empresas 2024 (resta sobre el total)")

LZ(23, [(23, 0), (23, "se quedan"), (23, "Mucha gente")], [
    L_barra(560, 380, 1000, color="azul", etiqueta="Nóminas", valor="104.899", dt=4),
    L_barra(560, 520, round(1000 * 82296 / 104899), p=1, color="tinta", etiqueta="En jornadas completas", valor="82.296"),
    L_nota("a tiempo parcial", 1180, 640, p=2, tam=64),
    L_archivo(600, 810, w=420, c=0, dt=6)],
   cam=[dict(x=960, y=520, z=1.02), dict(p=1, x=960, y=560, z=1.0, dur=24)],
   clips=["paying_card_terminal_26"], fuente="INE, Estadística Estructural de Empresas 2024")

LZ(24, [(24, 0), (24, "el sesenta"), (24, "Ojo"), (25, 0)], [
    L_texto("Servicios personales: de cada 10 empresas", 960, 220, dt=2),
    L_tabla(360, 300, 10, 1, 120, 120, color="tinta", w=3, dt=4),
    [L_mancha([[360 + 120 * j, 300], [480 + 120 * j, 300], [480 + 120 * j, 420], [360 + 120 * j, 420]], p=1, dt=3 * j, color="rojo") for j in range(6)],
    L_rotulo("6 sin un solo asalariado", 720, 500, p=1, dt=22, tam=56, color="rojo"),
    L_pildora("Negocios pequeños, de una persona. No nada ilegal", 960, 640, p=2, color="tinta", tam=36),
    L_archivo(960, 860, w=420, c=0, p=1, dt=10),
    L_texto("De quienes cobran nómina en peluquería", 2750, 300, p=3),
    L_barra(2050, 440, 1170, p=3, dt=4, color="rojo", h=100),
    L_barra(2050 + 1170, 440, 230, p=3, dt=24, color="gris", h=100),
    L_rotulo("83,6 % mujeres", 2080, 440, a="i", p=3, dt=30, tam=56, color="blanco"),
    L_archivo(2750, 760, w=440, c=0, p=3, dt=12)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=3, x=2750, y=520, z=1.0, dur=30)],
   clips=["hair_brush_combing_14"], fuente="INE, DIRCE (CNAE 960) · INE, Estadística Estructural de Empresas 2024")

LZ(26, [(26, 0), (26, "Hay una explicación"), (26, "Un peluquero autónomo")], [
    L_titulo("¿Por qué se multiplican los negocios *de una persona*?", 160, 170, a="i", tam=64, ancho=1600, marca=0, dtMarca=40),
    L_pildora("Hipótesis: no hay datos que la prueben", 160, 300, a="i", p=1, color="rojo", tam=38),
    L_rotulo("El alquiler de sillón", 160, 400, a="i", p=1, dt=14, tam=60),
    L_traza([[200, 500], [1100, 500], [1100, 900], [200, 900], [200, 500]], p=2, w=4, color="tinta", dur=24),
    L_texto("un salón", 650, 940, p=2, dt=10),
    L_punto(430, 700, p=2, dt=10, r=40, color="azul", pulso=False), L_texto("el dueño", 430, 780, p=2, dt=14),
    L_punto(870, 700, p=2, dt=16, r=40, color="rojo", pulso=False), L_texto("autónomo", 870, 780, p=2, dt=20),
    L_flecha([[820, 640], [650, 580], [480, 640]], p=2, dt=24, w=5),
    L_nota("paga por el puesto", 650, 545, p=2, dt=34, tam=48),
    L_archivo(1550, 680, w=560, c=0, dt=6)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=2, x=960, y=580, z=1.0, dur=24)],
   clips=["salon_mirror_chairs_2"], fuente="Hipótesis, sin cifra")

LZ(27, [(27, 0), (27, "En la calle")], [
    calle(rapido=True),
    pelu(5), pelu(4, 1, color="azul", texto="barbería"),
    L_punto(loc(2)[0] - 55, loc(2)[1] - 20, dt=8, r=22, color="azul", pulso=False),
    L_punto(loc(2)[0] + 55, loc(2)[1] - 20, dt=14, r=22, color="rojo", pulso=False),
    L_rotulo("Sobre el papel: 2 empresas", loc(2)[0], 250, dt=10, tam=40, sale=1),
    L_traza([[loc(2)[0] - 125, YA - 6], [loc(2)[0] + 125, YA - 6], [loc(2)[0] + 125, YA + HB + 6], [loc(2)[0] - 125, YA + HB + 6],
             [loc(2)[0] - 125, YA - 6]], p=1, w=8, color="ama", dur=16),
    L_rotulo("En la calle: 1 local", loc(2)[0], 250, p=1, dt=8, tam=40),
    L_archivo(1180, 190, w=280, c=0, dt=20)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=0, dt=10, x=loc(2)[0] + 60, y=420, z=1.6, dur=30)],
   clips=["salon_mirror_chairs_2"])

LZ(28, [(28, 0), (28, "que la clientela"), (28, "Si eso es así"), (28, "Es montar")], [
    L_archivo(480, 330, w=640, c=0),
    L_nota("«la clientela es de quien te corta el pelo»", 520, 610, p=1, tam=50),
    L_pildora("Un buen oficial", 1000, 700, p=2, color="azul", tam=44),
    L_flecha([[1000, 650], [1000, 470]], p=2, dt=8, w=6, color="gris"),
    L_rotulo("Ascender", 1000, 420, p=2, dt=14, tam=56, color="gris"), tacha(1000, 420, 300, p=3),
    L_flecha([[1240, 700], [1380, 700]], p=3, w=6),
    L_rotulo("Montar lo suyo", 1400, 700, a="i", p=3, dt=6, tam=64, color="rojo")],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=980, y=560, z=1.0, dur=24)],
   clips=["stylist_talking_client_21"])

# ============================================================ 29-35 · parte 4: hagamos numeros
capitulo(29, 4, "Hagamos *números*", "Con los datos del INE", "euro_banknotes_43")


def tarta(x, y, r, cortes, p=0, dt=0, color="azul"):
    """Circulo a trazo con `cortes` porciones (esquema: el numero de porciones es ilustrativo)."""
    import math
    pts = [[x + r * math.cos(a / 40 * 2 * math.pi), y + r * math.sin(a / 40 * 2 * math.pi)] for a in range(41)]
    it = [L_mancha(pts, p=p, dt=dt, color=color, op=0.25), L_traza(pts, p=p, dt=dt, w=4, color="tinta", dur=24)]
    for j in range(cortes):
        a = j / cortes * 2 * math.pi - math.pi / 2
        it.append(L_traza([[x, y], [x + r * math.cos(a), y + r * math.sin(a)]], p=p, dt=dt + 20 + 2 * j, w=3, color="tinta", dur=6))
    return it


LZ(30, [(30, 0), (30, "En dos mil dieciocho"), (30, "En dos mil veinticuatro"), (30, "El pastel")], [
    L_texto("Facturación del sector", 960, 180, dt=2),
    tarta(560, 560, round(230 * (3981 / 5351) ** 0.5), 8, p=1),
    L_rotulo("2018 · 3.981 M€", 560, 860, p=1, dt=10, tam=52),
    tarta(1300, 560, 230, 10, p=2, color="rojo"),
    L_rotulo("2024 · 5.351 M€", 1300, 860, p=2, dt=10, tam=52, color="rojo"),
    L_nota("el pastel crece…", 900, 300, p=3, tam=52),
    L_nota("…pero hay más platos", 1300, 970, p=3, dt=20, tam=52),
    L_texto("111.588 empresas", 560, 920, p=3, dt=10), L_texto("140.439 empresas", 1300, 920, p=3, dt=14),
    L_foto("g_moneda", 1760, 700, 200, dt=8)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=3, x=960, y=580, z=1.0, dur=24)],
   clips=["euro_coins_44"], fuente="INE, Estadística Estructural de Empresas (CNAE 9602)")

LZ(31, [(31, 0), (31, "Repartido"), (31, "Unos tres mil")], [
    L_cifra("5.351 M€", 300, 420, tam=110, color="azul", fija=True, dt=4), L_texto("facturó el sector en 2024", 300, 510, dt=10),
    L_rotulo("÷", 640, 420, p=1, tam=100),
    L_cifra("140.439", 940, 420, p=1, dt=6, tam=110, color="tinta", fija=True), L_texto("empresas", 940, 510, p=1, dt=12),
    L_rotulo("=", 1230, 420, p=1, dt=14, tam=100),
    L_cifra("38.100 €", 1520, 420, p=1, dt=20, tam=110, color="rojo", fija=True), L_texto("al año por empresa", 1520, 540, p=1, dt=26),
    L_circulo(1520, 420, 240, 80, p=1, dt=34),
    L_flecha([[1520, 560], [1520, 700]], p=2, w=5),
    L_cifra("≈ 3.175 €", 1520, 790, p=2, dt=10, tam=100, color="rojo", fija=True), L_texto("al mes", 1520, 870, p=2, dt=16),
    L_archivo(700, 800, w=520, c=0, dt=8)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=2, x=960, y=570, z=1.0, dur=24)],
   clips=["cash_register_28"], fuente="INE (cálculo sobre la Estadística Estructural de Empresas 2024)")

LZ(32, [(32, 0), (32, "Son unos"), (32, "Con un servicio"), (32, "Es un ejemplo")], [
    L_cifra("38.100 €", 260, 300, a="i", tam=90, color="rojo", fija=True), L_rotulo("÷ 250 días de trabajo", 760, 300, a="i", tam=56, dt=8),
    L_rotulo("=", 260, 450, a="i", p=1, tam=80),
    L_cifra("≈ 152 €", 360, 450, a="i", p=1, dt=4, tam=110, color="azul", fija=True), L_texto("al día", 790, 470, a="i", p=1, dt=10),
    L_rotulo("÷ 30 € por servicio", 260, 610, a="i", p=2, tam=56), L_pildora("supuesto nuestro", 900, 610, a="i", p=2, dt=8, color="rojo", tam=34),
    L_rotulo("=", 260, 760, a="i", p=2, dt=14, tam=80),
    L_cifra("≈ 5", 360, 760, a="i", p=2, dt=18, tam=130, color="rojo", fija=True), L_texto("clientes al día", 620, 780, a="i", p=2, dt=24),
    L_nota("es un ejemplo, no una media oficial", 760, 930, p=3, tam=54),
    L_archivo(1560, 520, w=560, c=0, dt=6)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=960, y=580, z=1.0, dur=24)],
   clips=["paying_card_terminal_26"], fuente="cálculo nuestro sobre INE 2024 (servicio de 30 €: supuesto)")

LZ(33, [(33, 0), (33, "El excedente"), (33, "ronda los")], [
    L_titulo("¿Y cuánto *queda*?", 160, 170, a="i", tam=90, marca=0, dtMarca=12),
    L_barra(260, 380, 1400, color="azul", h=90, dt=6, valor=None),
    L_rotulo("38.100 € de facturación media", 290, 380, a="i", tam=46, color="blanco", dt=20),
    L_barra(260, 530, 1112, p=1, color="gris", h=90),
    L_texto("compras · alquiler · suministros · sueldos", 816, 530, p=1, dt=14, color="blanco"),
    L_barra(260 + 1112, 680, 288, p=2, color="rojo", h=90, dur=16),
    L_rotulo("≈ 7.850 €", 1350, 780, a="d", p=2, dt=10, tam=60, color="rojo"),
    L_texto("excedente bruto medio, al año", 1350, 840, a="d", p=2, dt=14),
    L_archivo(560, 790, w=420, c=0, p=1, dt=6)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=2, x=1000, y=580, z=1.0, dur=24)],
   clips=["rental_contract_signing_32"], fuente="INE, Estadística Estructural de Empresas 2024 (cálculo)")

LZ(34, [(34, 0), (34, "Es una media"), (34, "Pero da una")], [
    L_texto("En un negocio de una sola persona", 960, 200, dt=2),
    L_cifra("≈ 7.850 €", 560, 380, tam=130, color="rojo", fija=True, dt=4), L_texto("al año", 560, 470, dt=10),
    L_texto("antes de su cuota de autónomo y sus impuestos", 960, 560, dt=16),
    L_pildora("Media de empresas muy distintas: una aproximación", 960, 680, p=1, color="tinta", tam=36),
    L_rotulo("÷ 12", 1000, 380, p=2, tam=70),
    L_cifra("≈ 650 €", 1450, 380, p=2, dt=6, tam=150, color="rojo", fija=True), L_texto("al mes", 1450, 520, p=2, dt=12),
    L_circulo(1450, 380, 260, 100, p=2, dt=20),
    L_foto("g_monedas", 1620, 930, 140, p=2, dt=8)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=2, x=1000, y=540, z=1.02, dur=24)],
   fuente="INE 2024 (cálculo; lectura «lo que le queda al titular»: estimación)")

LZ(35, [(35, 0), (35, "Los gastos de personal"), (35, "Y cada asalariado")], [
    L_texto("Valor añadido que genera cada persona al año", 260, 250, a="i", dt=2),
    L_barra(260, 380, 1300, color="azul", h=100, dt=6, dur=18, valor="14.098 €", tamV=64),
    L_barra(260, 380, 842, p=1, color="rojo", h=100, dur=20),
    L_texto("64,8 % se va en gastos de personal", 260, 480, a="i", p=1, dt=12, color="rojo"),
    L_cifra("19.352 €", 560, 680, p=2, tam=130, color="tinta", fija=True),
    L_texto("cuesta de media cada asalariado al año", 560, 770, p=2, dt=8),
    L_archivo(1450, 720, w=520, c=0, dt=24)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=960, y=560, z=1.0, dur=24)],
   clips=["hair_washing_sink_12"], fuente="INE, Estadística Estructural de Empresas 2024")

# ============================================================ 36-46 · parte 5: como aguanta
capitulo(36, 5, "¿Cómo *aguanta*?", "No es un negocio para hacerse rico", "scissors_hair_close_up_8")

LZ((37, "Según el ipc"), [(37, "Según el ipc"), (37, "La inflación")], [
    L_texto("Subida de precios en 2025 · IPC del INE", 960, 220, dt=2),
    L_barra(620, 400, 1000, color="rojo", etiqueta="Peluquerías", valor="4,0 %", dt=6),
    L_barra(620, 560, 675, p=1, color="gris", etiqueta="Inflación general", valor="2,7 %"),
    L_archivo(960, 840, w=460, c=0, dt=10)],
   cam=[dict(x=960, y=500, z=1.02), dict(p=1, x=960, y=540, z=1.0, dur=24)],
   clips=["hair_dye_mixing_24"], fuente="INE, IPC (tablas 76147 y 76128)")


def yi(v):
    return 820 - v * 110   # eje del IPC: 0 % en y=820


MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct"]
LZ(38, [(38, 0), (38, "En octubre"), (38, "aunque ese mes")], [
    L_texto("2026 · subida de precios de las peluquerías, mes a mes", 860, 170, dt=2),
    L_traza([[200, 820], [1500, 820]], w=3, color="tinta", dur=16),
    [L_texto(m, 280 + 125 * j, 860, dt=4 + j, tam=22) for j, m in enumerate(MESES)],
    L_mancha([[240, yi(4.5)], [1440, yi(4.5)], [1440, yi(4.1)], [240, yi(4.1)]], dt=10, color="rojo", op=0.4, dur=20),
    L_texto("entre 4,1 % y 4,5 % cada mes", 840, yi(4.5) - 40, dt=20, color="rojo"),
    L_punto(280 + 125 * 9, yi(4.2), p=1, r=18, pulso=False), L_rotulo("4,2 %", 280 + 125 * 9 - 30, yi(4.2) + 60, a="d", p=1, dt=4, tam=48, color="rojo"),
    L_punto(280 + 125 * 9, yi(4.9), p=2, r=18, color="tinta", pulso=False),
    L_rotulo("4,9 % general", 280 + 125 * 9 + 40, yi(4.9) - 40, a="i", p=2, dt=4, tam=48),
    L_archivo(1640, 620, w=320, c=0, dt=8)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=1, x=980, y=520, z=1.02, dur=24)],
   clips=["calendar_appointment_29"], fuente="INE, IPC (tablas 76147 y 76128)")

LZ(39, [(39, 0), (39, "Porque un corte"), (40, 0), (40, "No llega"), (40, "El pelo crece")], [
    L_titulo("Sube el precio y *los clientes no desaparecen*", 960, 160, tam=70, marca=0, dtMarca=30),
    L_pildora("Comprar por internet", 400, 400, p=1, color="tinta", tam=44), tacha(400, 400, ancho_pildora("Comprar por internet", 44) + 30, p=1, dt=12),
    L_foto("g_globo", 960, 560, 200, p=2), tacha(960, 420, 260, p=2, dt=10),
    L_texto("No se importa de China", 960, 610, p=2, dt=6),
    L_foto("g_paquete", 1560, 520, 320, p=3), tacha(1560, 440, 340, p=3, dt=10),
    L_texto("No llega en una caja", 1560, 610, p=3, dt=6),
    L_traza([[260, 860], [1660, 860]], p=4, w=3, color="tinta", dur=16),
    [L_punto(360 + 260 * j, 860, p=4, dt=8 + 6 * j, r=18, color="rojo", pulso=False) for j in range(6)],
    L_nota("hay que volver cada pocas semanas", 960, 960, p=4, dt=30, tam=54)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=4, x=960, y=560, z=1.0, dur=24)])

LZ(41, [(41, 0), (41, "Según Stanpa"), (41, "Más que el mercado")], [
    L_archivo(560, 430, w=760, c=0),
    L_texto("Crecimiento en 2025, según Stanpa", 1000, 260, a="i", p=1),
    L_barra(1000, 360, 560, p=1, dt=6, color="rojo", etiqueta=None, valor="+6,1 %", h=70),
    L_texto("canal de peluquería profesional", 1000, 420, a="i", p=1, dt=14),
    L_barra(1000, 540, 532, p=2, color="gris", valor="+5,8 %", h=70),
    L_texto("mercado cosmético en su conjunto", 1000, 600, a="i", p=2, dt=8),
    L_nota("alrededor del sillón también se vende", 560, 860, dt=20, tam=54)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=2, x=1000, y=520, z=1.0, dur=24)],
   clips=["hair_products_shelf_22"], fuente="Stanpa, «El sector cosmético en España» (2025)")

abre(42, [(42, 0)], "law_books_35", "La historia del IVA", "La mejor prueba de lo resistente que es")

LZ(43, [(43, 0), (43, "al general")], [
    L_recorte("El IVA de la peluquería pasa del reducido al general: *del 8 % al 21 %*", 760, 420, w=1080, tam=58, marca=1, dtMarca=10, rot=-1,
              cabecera="Problemas Millonarios · Hemeroteca", fecha="1 sep. 2012", fuente="Real Decreto-ley 20/2012 (BOE)", lineas=2),
    L_cifra("8 %", 1500, 360, tam=150, color="azul", fija=True, dt=8),
    L_flecha([[1500, 460], [1500, 620]], p=1, w=7),
    L_cifra("21 %", 1500, 740, p=1, dt=10, tam=170, color="rojo", fija=True),
    L_texto("ese mismo día subía el tipo general", 760, 820, p=1, dt=16)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=1, x=1000, y=560, z=1.0, dur=24)],
   fuente="Real Decreto-ley 20/2012 (BOE-A-2012-9364)")


def tique(x, y, iva, imp, p=0, dt=0, color="azul"):
    return [L_mancha([[x - 220, y - 40], [x + 220, y - 40], [x + 220, y + 330], [x - 220, y + 330]], p=p, dt=dt, color="#FAF6EF"),
            L_traza([[x - 220, y - 40], [x + 220, y - 40], [x + 220, y + 330], [x - 220, y + 330], [x - 220, y - 40]], p=p, dt=dt, w=2, color="gris", dur=20),
            L_texto("Servicio", x - 190, y + 20, a="i", p=p, dt=dt + 6), L_texto("30,00 €", x + 190, y + 20, a="d", p=p, dt=dt + 6),
            L_texto("IVA %s" % iva, x - 190, y + 90, a="i", p=p, dt=dt + 10),
            L_traza([[x - 190, y + 150], [x + 190, y + 150]], p=p, dt=dt + 12, w=2, color="gris"),
            L_texto("Impuesto", x - 190, y + 220, a="i", p=p, dt=dt + 16), L_cifra(imp, x + 190, y + 220, a="d", p=p, dt=dt + 18, tam=70, color=color, fija=True)]


LZ(44, [(44, 0), (44, "Más del doble"), (44, "Y ese dinero")], [
    tique(500, 300, "8 %", "2,22 €", dt=4),
    tique(1100, 300, "21 %", "5,21 €", dt=16, color="rojo"),
    L_nota("más del doble", 1100, 760, p=1, tam=64),
    L_traza([[1095, 562], [1295, 556]], p=1, dt=10, w=6, color="rojo", dur=12),
    L_flecha([[1420, 520], [1600, 400]], p=2, w=5), L_pildora("Lo paga el cliente", 1640, 360, a="i", p=2, dt=10, color="azul", tam=34),
    L_flecha([[1420, 560], [1600, 680]], p=2, dt=6, w=5), L_pildora("O el peluquero", 1640, 720, a="i", p=2, dt=16, color="rojo", tam=34),
    L_archivo(560, 870, w=420, c=0, p=2, dt=6)],
   cam=[dict(x=900, y=520, z=1.0), dict(p=2, x=1150, y=560, z=1.0, dur=24)],
   clips=["paying_card_terminal_26"], fuente="cálculo aritmético")

LZ(45, [(45, 0), (45, "Y sin embargo"), (45, "en dos mil doce abrieron"), (45, "Y en dos mil trece")], [
    L_titulo("Parecía un *golpe muy duro*", 960, 170, tam=84, marca=0, dtMarca=14),
    L_texto("Peluquerías que abrieron de más, frente a las que cerraron", 960, 300, p=1),
    L_traza([[300, 880], [1300, 880]], p=1, w=3, color="tinta", dur=16),
    L_mancha([[420, 880], [700, 880], [700, 880 - 485 * 0.30], [420, 880 - 485 * 0.30]], p=2, color="azul"),
    L_rotulo("+485", 560, 880 - 485 * 0.30 - 50, p=2, dt=8, tam=64, color="azul"), L_texto("2012", 560, 920, p=2),
    L_mancha([[900, 880], [1180, 880], [1180, 880 - 1349 * 0.30], [900, 880 - 1349 * 0.30]], p=3, color="rojo"),
    L_rotulo("+1.349", 1040, 880 - 1349 * 0.30 - 50, p=3, dt=8, tam=64, color="rojo"), L_texto("2013", 1040, 920, p=3),
    L_texto("Directorio de empresas · respuesta parlamentaria · Vozpópuli, 2014", 960, 990, p=2, dt=14, tam=20),
    L_archivo(1600, 620, w=460, c=0, p=1, dt=6)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=1, x=960, y=580, z=1.0, dur=24)],
   clips=["peluquer_a_anuncia_414048432_9021"], fuente="Respuesta parlamentaria con datos del DIRCE, vía Vozpópuli, 26-7-2014")

abre(46, [(46, 0), (46, "Y sigue")], "peluquer_a_tradicional_9040", extra=[
    L_rotulo("2026: sigue el IVA del 21 %", 120, 780, a="i", tam=84, color="blanco", fijo=True, sombra=True, dt=6),
    L_rotulo("Y sigue habiendo una en cada calle", 120, 890, a="i", tam=84, color="ama", fijo=True, sombra=True, p=1)])

# ============================================================ 47-52 · parte 6: las cadenas
capitulo(47, 6, "¿Y las *grandes cadenas*?", "Por qué no dominan, como en la ropa o las hamburguesas", "fachada_peluquer_a_lavapies_9038")

LZ(48, [(48, 0), (48, "Lluís Llongueras"), (48, "En mil novecientos setenta"), (48, "Según la Wikipedia")], [
    L_rotulo("Las hay, y con mucha historia", 960, 170, tam=64),
    L_traza([[200, 560], [1720, 560]], p=1, w=4, color="tinta", dur=24),
    L_punto(400, 560, p=1, dt=8, pulso=False, color="azul"), L_rotulo("1958", 400, 640, p=1, dt=8, tam=56),
    L_pildora("Llongueras", 400, 460, p=1, dt=12, color="azul", tam=44), L_texto("primera peluquería, en Barcelona", 400, 700, p=1, dt=16),
    L_punto(1000, 560, p=2, pulso=False, color="azul"), L_rotulo("1972", 1000, 640, p=2, tam=56),
    L_texto("el que se considera", 1000, 700, p=2, dt=6), L_texto("el primer salón unisex de España", 1000, 740, p=2, dt=8),
    L_punto(1600, 560, p=3, pulso=False, color="rojo"),
    L_cifra("120", 1560, 420, p=3, dt=4, tam=130, color="rojo"), L_texto("salones en el mundo,", 1560, 640, p=3, dt=12),
    L_texto("según la Wikipedia", 1560, 680, p=3, dt=14),
    L_archivo(960, 900, w=380, c=0, p=1, dt=20)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=1, x=960, y=560, z=1.0, dur=24)],
   clips=["scissors_hair_close_up_8"], fuente="Wikipedia (es)")

LZ(49, [(49, 0), (49, "Según la propia"), (49, "Aunque no")], [
    L_pildora("Provalliance · grupo francés", 960, 200, color="tinta", tam=48),
    L_traza([[960, 240], [960, 300]], dt=10, w=4, color="tinta"),
    L_traza([[400, 300], [1520, 300]], dt=14, w=4, color="tinta"),
    [L_traza([[x, 300], [x, 360]], dt=18, w=4, color="tinta") for x in (400, 960, 1520)],
    L_pildora("Franck Provost", 400, 400, dt=22, color="azul", tam=40),
    L_pildora("Jean Louis David", 960, 400, dt=26, color="azul", tam=40),
    L_pildora("Llongueras", 1520, 400, dt=30, color="rojo", tam=40),
    L_cifra("≈ 4.000", 560, 640, p=1, tam=150, color="azul"), L_texto("salones en el mundo, según la empresa", 560, 740, p=1, dt=10),
    L_foto("g_globo", 1080, 920, 190, p=1, dt=6),
    L_nota("«el que más peluquerías tiene en España»", 1480, 560, p=1, dt=24, tam=44),
    L_pildora("Sin dar la cifra", 1500, 680, p=2, color="rojo", tam=40)],
   cam=[dict(x=960, y=440, z=1.0), dict(p=1, x=1000, y=580, z=1.0, dur=24)],
   fuente="llongueras.com · franquicias.provalliance.com")

LZ(50, [(50, 0), (50, "peluquería sin cita"), (50, "Según la propia")], [
    L_pildora("Marco Aldany", 160, 200, a="i", color="azul", tam=56),
    L_rotulo("1997", 640, 200, a="i", tam=64, dt=8),
    L_titulo("Sin cita", 260, 420, a="i", p=1, tam=56), L_titulo("Sin cerrar a mediodía", 260, 540, a="i", p=1, dt=10, tam=56),
    L_titulo("Precios ajustados", 260, 660, a="i", p=1, dt=20, tam=56),
    [L_punto(210, y, p=1, dt=10 * j, r=12, pulso=False) for j, y in enumerate((420, 540, 660))],
    L_cifra("+150", 1450, 440, p=2, tam=170, color="rojo"), L_texto("salones, según la propia marca", 1450, 560, p=2, dt=10),
    L_archivo(1450, 820, w=460, c=0, dt=6)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=1000, y=540, z=1.0, dur=24)],
   clips=["calendar_appointment_29"], fuente="marcoaldany.com («Nuestra historia»)")

LZ(51, [(51, 0), (51, "Sumando"), (51, "Este es un sector")], [
    L_texto("140.439 empresas · cada punto, unas 1.400", 700, 170, dt=2),
    [L_punto(260 + 90 * (j % 10), 280 + 62 * (j // 10), dt=j // 4, r=21, color="azul", pulso=False) for j in range(100)],
    L_punto(260, 280, p=1, r=10, color="rojo", pulso=False),
    L_circulo(260, 280, 60, 50, p=1, dt=6),
    L_nota("las grandes cadenas: ni un punto entero", 700, 930, p=1, dt=14, tam=50),
    L_texto("menos del 1 % · estimación nuestra", 700, 1000, p=1, dt=20),
    L_titulo("Un sector *de pequeños*", 1170, 420, a="i", p=2, tam=60, marca=2, dtMarca=12),
    L_archivo(1520, 680, w=440, c=0, p=2, dt=6)],
   cam=[dict(x=900, y=560, z=1.0), dict(p=2, x=1050, y=600, z=1.0, dur=24)],
   clips=["maruchi_peluqueria_villadiego_marzo_2022_9013"], fuente="INE · estimación nuestra")

abre(52, [(52, 0), (52, "Lo que no puede")], "hairdresser_smiling_client_17", extra=[
    L_rotulo("Ubicación y marca se compran", 120, 780, a="i", tam=80, color="blanco", fijo=True, sombra=True, dt=6),
    L_rotulo("La confianza, no", 120, 890, a="i", tam=96, color="ama", fijo=True, sombra=True, p=1)])

# ============================================================ 53-57 · cierre
LZ(53, [(53, 0), (54, 0), (54, "Tampoco porque")], [
    L_titulo("¿Por qué hay una peluquería *en cada calle*?", 960, 170, tam=76, marca=0, dtMarca=20),
    L_rotulo("Casi ninguna cierra", 500, 380, p=1, tam=64, color="gris"), tacha(500, 380, 560, p=1, dt=10),
    [L_punto(260 + 100 * j, 500, p=1, dt=14 + 3 * j, r=30, color="rojo" if j == 0 else "azul", pulso=False) for j in range(6)],
    L_texto("las jóvenes con empleados: 1 de cada 4 lo deja", 500, 580, p=1, dt=30),
    L_rotulo("Hace rico", 1400, 380, p=2, tam=64, color="gris"), tacha(1400, 380, 300, p=2, dt=10),
    L_cifra("≈ 7.850 €", 1400, 520, p=2, dt=14, tam=110, color="rojo", fija=True), L_texto("de excedente medio al año", 1400, 600, p=2, dt=20),
    L_archivo(960, 840, w=440, c=0, dt=6)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=1, x=960, y=540, z=1.0, dur=24)],
   clips=["peluquer_a_castillo_9022"])

LZ(55, [(55, 0), (55, "Porque es un servicio"), (55, "Y porque en este"), (55, "Significa que")], [
    L_rotulo("1", 160, 260, tam=90, color="rojo"), L_titulo("Fácil de abrir para quien sabe cortar", 260, 260, a="i", tam=56),
    L_archivo(1500, 260, w=360, c=0, dt=8),
    L_rotulo("2", 160, 480, p=1, tam=90, color="rojo"), L_titulo("No te llega en una caja", 260, 480, a="i", p=1, tam=56),
    L_foto("g_paquete", 1500, 560, 260, p=1, dt=6), tacha(1500, 480, 300, p=1, dt=16),
    L_rotulo("3", 160, 700, p=2, tam=90, color="rojo"), L_titulo("Crecer no significa *contratar*", 260, 700, a="i", p=2, tam=56, marca=2, dtMarca=16),
    L_texto("de 1,94 a 1,58 personas por empresa", 265, 770, a="i", p=2, dt=12),
    L_nota("alguien con unas tijeras monta lo suyo", 960, 930, p=3, tam=58)],
   cam=[dict(x=960, y=460, z=1.0), dict(p=2, x=960, y=580, z=1.0, dur=24)],
   clips=["scissors_hair_close_up_8"], fuente="INE, Estadística Estructural de Empresas")

LZ(56, [(56, 0), (56, "Esa es")], [
    L_barra(560, 380, 1040, color="rojo", etiqueta="Empresas", valor="+26 %", dt=2, dur=14),
    L_barra(560, 520, 112, color="azul", etiqueta="Trabajadores", valor="+2,8 %", dt=6, dur=14),
    L_titulo("La *paradoja* de la peluquería", 960, 760, p=1, tam=100, marca=1, dtMarca=10),
    L_archivo(1650, 560, w=320, c=0, dt=6)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=1, x=960, y=600, z=1.0, dur=20)],
   clips=["hair_tools_table_25"], fuente="INE, Estadística Estructural de Empresas, 2018-2024")

LZ(57, [(57, 0), (57, "en algún lugar")], [
    calle(rapido=True),
    pelu(4, 1, color="azul", texto="barbería"), pelu(2, sale=1),
    L_foto("g_persiana", loc(2)[0], 466, 170, dt=6),
    pelu(5, p=1, dt=10, pulso=True, texto="abre"),
    L_archivo(loc(5)[0], 175, w=300, c=0, p=1),
    L_titulo("Otra *la está subiendo*", 960, 1000, p=1, dt=20, tam=96, fijo=True, marca=1, dtMarca=40)],
   cam=[dict(x=960, y=560, z=0.97), dict(p=1, x=980, y=560, z=0.95, dur=30)],
   clips=["peluquer_a_granada_6851985914_9025"])

if __name__ == "__main__":
    G.escribe("PELUQUERIAS_CALLE")
