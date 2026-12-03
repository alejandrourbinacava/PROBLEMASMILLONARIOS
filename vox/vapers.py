"""Vapeadores · «Como ganan dinero las tiendas de vapeadores que abren en cada esquina» — edicion «lienzo»
(Vox x Johnny Harris, remotion/src/vox/video/lienzo.tsx). Referencia: vox/ryanair.py.

Papel gris verdoso, camara que viaja por un lienzo grande; cada dato es una prueba (recorte, barra, tabla,
linea de tiempo, mapa). Pieza propia: el FRASCO DE 10 ML dibujado a trazo (la cuenta del impuesto, el deposito
que se vacia) y la LINEA DE LOS PLAZOS del decreto, que vuelve con el «segundo reloj».
Tema de salud: tono sobrio, ningun producto en primer plano, nada que lo haga atractivo. Cifras: VAPEADORES/notas.md.
La version anterior («neon», rechazada) esta en vox/flujo/viejos/vapers_libre.py.

    python vapers.py      -> vox/vapers.spec.json
"""
import re
from planos import *

MARCA = {"nombre": "VAPEO", "color": "#2C5F5D", "claro": "#E2E4DE", "oscuro": "#12201F", "acento": "#F4E04D"}
PX = "parallax2/proyecto/"
G = Guion("vapers", MARCA, medios=[PX + "stock_estanco", PX + "stock_farmacia", PX + "stock_aeropuerto", PX + "stock_aerolinea",
                                   PX + "stock_gimnasio", PX + "stock_gasolinera", PX + "stock_loteria", PX + "stock_mercadona"],
          estilo=dict(nombre="vox_jh_vapers", cortes=["corte"], grano=0.06, vineta=0.2))
G.relevo = False
G.paleta = dict(papel="#E2E4DE", rojo="#C0392B", azul="#2C5F5D", ama="#F4E04D", texto="#55605A")
P = por_parrafos(G, "VAPEADORES")
LZ = G.lienzo
_ROT = L_rotulo


def L_rotulo(t, x, y, tam=64, **k):
    """El rotulo condensado (mayusculas, mascara de linea) recorta tildes y la virgulilla de la Ñ: si el texto las
    lleva, sale como titulo en la serif del video (minusculas), que no las corta."""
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


def tacha(x, y, ancho, p=0, dt=0, color="tinta", w=7):
    """Raya que tacha una pildora o un rotulo de lado a lado."""
    return L_traza([[x - ancho / 2, y + 4], [x + ancho / 2, y - 4]], p=p, dt=dt, w=w, color=color, dur=10)


def frasco(x, yb, w, h, p=0, dt=0, color="tinta", lleno=None, sale_liq=None):
    """Frasco de recarga a trazo: cuerpo, hombros, cuello y tapon. `lleno` = fraccion de liquido (mancha)."""
    top, hom, cue = yb - h, yb - h - 0.13 * h, yb - h - 0.24 * h
    it = [L_traza([[x - 0.1 * w, cue], [x - 0.1 * w, hom], [x - w / 2, top], [x - w / 2, yb], [x + w / 2, yb], [x + w / 2, top],
                   [x + 0.1 * w, hom], [x + 0.1 * w, cue]], p=p, dt=dt, w=5, color=color, dur=30),
          L_traza([[x - 0.17 * w, cue], [x - 0.17 * w, cue - 0.16 * h], [x + 0.17 * w, cue - 0.16 * h], [x + 0.17 * w, cue], [x - 0.17 * w, cue]],
                  p=p, dt=dt + 18, w=5, color=color, dur=14)]
    if lleno:
        it.append(L_mancha([[x - w / 2 + 10, yb - 8], [x + w / 2 - 10, yb - 8], [x + w / 2 - 10, yb - 8 - (h - 16) * lleno],
                            [x - w / 2 + 10, yb - 8 - (h - 16) * lleno]], p=p, dt=dt + 26, color="azul", op=0.35, sale=sale_liq))
    return it


# ============================================================ 0-4 · gancho
abre(0, [(0, 0)], "empty_street_night_shop_lights_34", "España · 1 de diciembre de 2026", "Entra en vigor una norma nueva")

SAB = [("Mango", 300), ("Fresa", 440), ("Sandía", 580)]
LZ((0, "que prohíbe"), [(0, "que prohíbe"), (0, "Y a fresa"), (0, "Y a sandía"), (0, "Y a cualquier")], [
    L_archivo(600, 520, w=860, c=0),
    L_texto("Prohibido desde hoy", 1450, 190, dt=4),
    [L_pildora(t, 1450, y, p=k, color="rojo", tam=60) for k, (t, y) in enumerate(SAB)],
    [tacha(1450, y, 330, p=k, dt=12) for k, (t, y) in enumerate(SAB)],
    L_pildora("Solo sabor a tabaco", 1450, 760, p=3, color="azul", tam=56),
    L_traza([[1170, 830], [1730, 830]], p=3, dt=14, w=5, color="ama", dur=14)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=3, x=1000, y=550, z=1.02, dur=40)],
   clips=["pear_lemon_still_life_fruit_88"], fuente="Real Decreto 1044/2026 (BOE, 30-11-2026)")

LZ(1, [(1, 0), (1, "Según la patronal"), (1, "Dos de cada")], [
    L_archivo(580, 400, w=900, c=0),
    L_texto("En tu barrio", 580, 720, dt=10),
    L_cifra("+65 %", 1460, 330, p=1, tam=200, color="rojo"),
    L_texto("de lo que factura el vapeo", 1460, 460, p=1, dt=8),
    L_texto("son líquidos con sabores", 1460, 505, p=1, dt=12),
    L_barra(260, 860, 1400, p=1, dt=10, color="gris", h=70, dur=16),
    L_barra(260, 860, 910, p=1, dt=20, color="rojo", h=70, dur=24),
    L_texto("Sabores", 715, 860, p=1, dt=40, color="blanco"), L_texto("Resto", 1415, 860, p=1, dt=40, color="blanco"),
    L_nota("dos de cada tres euros", 1460, 660, p=1, dt=50, tam=64)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=1, x=960, y=580, z=1.0, dur=28)],
   clips=["busy_shopping_street_90"], fuente="UPEV, vía Infobae, 30-11-2026")

LZ(2, [(2, 0), (2, "Lo que empieza"), (2, "Es una cuenta")], [
    L_titulo("Esa tienda no cierra *mañana*", 160, 330, a="i", tam=86, marca=0, dtMarca=26),
    L_rotulo("No es un final", 160, 540, a="i", p=1, tam=72, color="gris"),
    L_rotulo("Es una cuenta atrás", 160, 680, a="i", p=2, tam=96, color="rojo"),
    L_traza([[160, 750], [960, 750]], p=2, dt=10, w=6, dur=14),
    L_foto("g_reloj", 1450, 920, 320, dt=6)],
   cam=[dict(x=960, y=560, z=1.04), dict(p=2, x=900, y=580, z=1.0, dur=26)])

LZ(3, [(3, 0), (3, "Nadie sabe"), (3, "No existe"), (3, "Hoy, cualquier")], [
    L_mapa_espana(),
    L_rotulo("¿Cuántas tiendas de vapeo hay en España?", 960, 110, tam=64, fijo=True, p=1, sale=3),
    L_rotulo("?", 760, 640, p=1, dt=8, tam=420, color="rojo"),
    L_pildora("No existe un censo oficial", 960, 990, p=2, color="tinta", tam=44, fijo=True, sale=3),
    L_foto("g_estanco", 2500, 880, 380, p=3, dt=6),
    L_pildora("Cualquier comercio puede venderlos", 2500, 330, p=3, dt=10, color="azul", tam=44),
    L_texto("sin necesidad de ser un estanco", 2500, 950, p=3, dt=20)],
   cam=[dict(x=720, y=560, z=0.7), dict(p=3, x=2500, y=620, z=1.0, dur=34)],
   fuente="Sin registro oficial (Sanidad / Hacienda)")

LZ(4, [(4, 0), (4, "que paga"), (4, "y al que hoy"), (4, "Para entenderlo")], [
    L_rotulo("1", 200, 320, tam=90, color="rojo"), L_titulo("Un negocio que nadie ha contado", 300, 320, a="i", tam=62, dt=4),
    L_rotulo("2", 200, 500, p=1, tam=90, color="rojo"), L_titulo("Un impuesto que apenas recauda", 300, 500, a="i", p=1, dt=4, tam=62),
    L_rotulo("3", 200, 680, p=2, tam=90, color="rojo"), L_titulo("Le prohíben lo que *más vende*", 300, 680, a="i", p=2, dt=4, tam=62, marca=2, dtMarca=20),
    L_archivo(2350, 520, w=760, c=0, p=3),
    frasco(3150, 800, 230, 400, p=3, dt=8),
    L_rotulo("10 ml", 3150, 870, p=3, dt=30, tam=70)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=3, x=2700, y=560, z=1.0, dur=34)],
   clips=["paying_cash_counter_34"])

# ============================================================ 5-13 · parte 1: una tienda en cada esquina
capitulo(5, 1, "Una tienda *en cada esquina*", "Cuántas son y cuánto cuesta abrir", "spanish_town_street_old_buildings_36")

LZ((5, "Un portal"), [(5, "Un portal"), (6, 0), (6, "Ninguna")], [
    L_traza([[960, 200], [960, 780]], w=3, color="tinta", dur=20, sale=2),
    L_pildora("Un portal de franquicias", 500, 240, color="azul", tam=42, sale=2),
    L_cifra("≈ 600", 500, 450, tam=200, color="azul", dt=6),
    L_texto("tiendas especializadas", 500, 590, dt=14, sale=2),
    L_pildora("La patronal, UPEV", 1420, 240, p=1, color="rojo", tam=42, sale=2),
    L_cifra("+450", 1420, 450, p=1, dt=6, tam=200, color="rojo"),
    L_texto("pequeñas empresas", 1420, 590, p=1, dt=14, sale=2),
    L_archivo(960, 1180, w=900, c=0, p=2),
    L_nota("ninguna de las dos es oficial", 960, 1480, p=2, dt=10, tam=64)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=960, y=1150, z=0.92, dur=30)],
   clips=["residential_neighbourhood_street_day_39"], fuente="L'Express Franchise · UPEV, vía Infobae / OKDiario, 30-11-2026")

LZ(7, [(7, 0), (7, "toda la cadena"), (7, "Y cuatro mil")], [
    L_archivo(1520, 330, w=560, c=0, sale=2),
    L_recorte("Estudio de Afi para el sector: la cadena del vapeo generó *317 millones* de valor añadido en 2023", 700, 560, w=1060, tam=56,
              marca=1, dtMarca=40, rot=-1, dt=6, cabecera="Problemas Millonarios · Documentos", fecha="abril de 2025",
              fuente="Contribución de UPEV a TRIS (Afi)", lineas=2, sale=2),
    L_cifra("4.630", 2300, 430, p=2, tam=200, color="azul"),
    L_texto("empleos", 2300, 560, p=2, dt=10),
    L_archivo(2950, 420, w=440, c=0, p=2, dt=8),
    L_pildora("Directos", 2160, 700, p=2, dt=14, color="tinta", tam=38),
    L_pildora("Indirectos", 2500, 700, p=2, dt=20, color="tinta", tam=38),
    L_pildora("Inducidos", 2840, 700, p=2, dt=26, color="tinta", tam=38)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=2, x=2400, y=540, z=1.0, dur=30)],
   clips=["man_working_laptop_desk_58"], fuente="Contribución de UPEV a TRIS 2025/0044/ES (Afi), abril de 2025")

LZ(8, [(8, 0), (8, "Según un portal"), (8, "entre cinco mil"), (8, "y unos seis mil")], [
    L_titulo("¿Por qué *en cada esquina*?", 960, 170, tam=84, marca=0, dtMarca=20),
    L_archivo(560, 560, w=640, c=0, dt=6),
    L_tabla(1000, 380, 2, 3, 420, 120, p=1, color="tinta", w=3),
    L_texto("Inversión media", 1210, 680, p=1, dt=10), L_rotulo("≈ 20.000 €", 1630, 680, p=1, dt=14, tam=58, color="rojo"),
    L_texto("Reforma y mobiliario", 1210, 440, p=2), L_rotulo("5.000–20.000 €", 1630, 440, p=2, dt=6, tam=50),
    L_texto("Mercancía inicial", 1210, 560, p=3), L_rotulo("≈ 6.000 €", 1630, 560, p=3, dt=6, tam=50),
    L_circulo(1630, 680, 190, 62, p=3, dt=16),
    L_texto("Abrir una tienda, según un portal de franquicias", 1420, 860, p=1, dt=20)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=1, x=1100, y=560, z=1.02, dur=30)],
   clips=["keys_handover_86"], fuente="L'Express Franchise (estimación)")

LZ((8, "Algunas franquicias"), [(8, "Algunas franquicias"), (8, "sin canon")], [
    L_texto("Lo que cuesta entrar", 960, 260, dt=2),
    L_barra(560, 400, 850, color="tinta", etiqueta="Inversión media", valor="≈ 20.000 €", dt=4),
    L_barra(560, 540, 298, color="rojo", etiqueta="Algunas franquicias", valor="desde 7.000 €", dt=16),
    L_pildora("Sin canon", 640, 740, p=1, color="rojo", tam=50),
    L_texto("según un directorio del sector", 640, 820, p=1, dt=10),
    L_archivo(1450, 800, w=560, c=0, dt=10)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=1, x=1000, y=560, z=1.02, dur=26)],
   clips=["signing_documents_desk_53"], fuente="L'Express Franchise · franquiciasaldia.es")

LZ(9, [(9, 0), (9, "Y aquí está"), (9, "Lo que ves"), (9, "Pero el aparato")], [
    L_archivo(560, 480, w=860, c=0),
    L_texto("Un local pequeño", 1450, 250, dt=4), L_texto("un mostrador", 1450, 300, dt=12), L_texto("unas estanterías", 1450, 350, dt=20),
    L_titulo("La *clave* del negocio", 1450, 500, p=1, tam=72, marca=1, dtMarca=16),
    L_pildora("El aparato", 1450, 680, p=2, color="azul", tam=50),
    L_texto("lo que ves en el escaparate", 1450, 760, p=2, dt=8),
    L_nota("no es lo que da dinero", 1450, 900, p=3, tam=66)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=2, x=1000, y=580, z=1.0, dur=26)],
   clips=["woman_behind_counter_73"])

LZ(10, [(10, 0), (10, "Te venden"), (10, "y luego"), (10, "En el vapeo")], [
    L_titulo("El truco de *las maquinillas*", 960, 150, tam=80, marca=0, dtMarca=24),
    L_rotulo("Maquinilla", 120, 420, a="i", tam=56, p=1),
    L_traza([[480, 420], [1800, 420]], p=1, w=3, color="tinta", dur=24),
    L_punto(560, 420, p=1, dt=6, r=26, color="azul", pulso=False), L_pildora("El mango · una vez", 560, 330, p=1, dt=10, color="azul", tam=36),
    [L_punto(820 + 220 * j, 420, p=2, dt=6 * j, r=14, color="rojo", pulso=False) for j in range(5)],
    L_texto("Las cuchillas · una y otra vez", 1260, 490, p=2, dt=20, color="rojo"),
    L_rotulo("Vapeo", 120, 740, a="i", tam=56, p=3),
    L_traza([[480, 740], [1340, 740]], p=3, w=3, color="tinta", dur=20),
    L_punto(560, 740, p=3, dt=6, r=26, color="azul", pulso=False), L_pildora("El aparato · una vez", 560, 650, p=3, dt=10, color="azul", tam=36),
    [L_punto(760 + 140 * j, 740, p=3, dt=16 + 5 * j, r=14, color="rojo", pulso=False) for j in range(5)],
    L_texto("El líquido · una y otra vez", 1040, 810, p=3, dt=36, color="rojo"),
    L_archivo(1640, 760, w=460, c=0, p=3, dt=10)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=3, x=960, y=580, z=1.0, dur=24)],
   clips=["cash_register_small_shop_payment_9"])

LZ(11, [(11, 0), (11, "Y el depósito"), (11, "Se acaba"), (11, "Y hay que volver")], [
    frasco(520, 820, 260, 440, lleno=0.85),
    L_rotulo("10 ml", 520, 890, tam=80, dt=20), L_texto("máximo por frasco de recarga", 520, 960, dt=26),
    L_traza([[1000, 732], [1000, 820], [1260, 820], [1260, 732], [1000, 732]], p=1, w=5, color="tinta", dur=20),
    L_mancha([[1010, 742], [1250, 742], [1250, 812], [1010, 812]], p=1, dt=14, color="azul", op=0.35, sale=2),
    L_rotulo("2 ml", 1130, 890, p=1, dt=8, tam=80), L_texto("máximo por depósito", 1130, 960, p=1, dt=12),
    L_nota("se acaba", 1420, 790, p=2, tam=70),
    L_flecha([[1010, 700], [860, 560], [690, 520]], p=2, dt=10, w=5, dur=16),
    L_nota("y hay que volver", 900, 430, p=2, dt=18, tam=60),
    L_archivo(1620, 520, w=520, c=0, p=3, dt=6)],
   cam=[dict(x=900, y=560, z=1.05), dict(p=3, x=1000, y=560, z=1.0, dur=26)],
   clips=["paying_cash_counter_34"], fuente="BOE, RD 1044/2026 (art. 28)")

LZ(12, [(12, 0), (12, "Aquí no hay"), (12, "Las cifras"), (12, "Así que")], [
    L_titulo("¿Y cuánto *deja*?", 160, 200, a="i", tam=96, marca=0, dtMarca=20),
    L_archivo(1420, 480, w=780, c=0, dt=4),
    L_pildora("Sin datos oficiales", 160, 420, a="i", p=1, color="rojo", tam=46),
    L_pildora("Fuente: blogs de planes de negocio", 160, 560, a="i", p=2, color="azul", tam=38),
    L_texto("sin metodología pública", 165, 640, a="i", p=2, dt=10),
    L_nota("tómalo como una estimación", 640, 830, p=3, tam=66)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=3, x=960, y=580, z=1.0, dur=24)],
   clips=["hands_using_calculator_invoices_58"])

X0, PCT = 560, 12   # eje de margenes: 0 % en X0, 12 px por punto
LZ(13, [(13, 0), (13, "Los líquidos"), (13, "Y en conjunto")], [
    L_texto("Margen bruto estimado, según blogs de planes de negocio", 1020, 240, dt=2),
    L_traza([[X0, 700], [X0 + 100 * PCT, 700]], w=3, color="tinta", dur=20),
    [L_traza([[X0 + v * PCT, 685], [X0 + v * PCT, 715]], w=3, color="tinta", dt=10) for v in (0, 50, 100)],
    [L_texto("%d %%" % v, X0 + v * PCT, 750, dt=12) for v in (0, 50, 100)],
    L_rotulo("Desechable", X0 - 30, 420, a="d", tam=50),
    L_mancha([[X0 + 45 * PCT, 385], [X0 + 55 * PCT, 385], [X0 + 55 * PCT, 455], [X0 + 45 * PCT, 455]], dt=10, color="rojo"),
    L_rotulo("45–55 %", X0 + 55 * PCT + 30, 420, a="i", tam=56, color="rojo", dt=16),
    L_rotulo("Líquidos de gama alta", X0 - 30, 570, a="d", p=1, tam=50),
    L_mancha([[X0 + 55 * PCT, 535], [X0 + 60 * PCT, 535], [X0 + 60 * PCT, 605], [X0 + 55 * PCT, 605]], p=1, dt=6, color="azul"),
    L_rotulo("55–60 %", X0 + 60 * PCT + 30, 570, a="i", p=1, dt=10, tam=56, color="azul"),
    L_texto("De cada 100 € que vende la tienda", 960, 1260, p=2),
    L_tabla(360, 1320, 10, 1, 120, 120, p=2, dt=4, color="tinta", w=3, sobra=12),
    L_mancha([[360, 1320], [480, 1320], [480, 1440], [360, 1440]], p=2, dt=30, color="rojo"),
    L_mancha([[480, 1320], [720, 1320], [720, 1440], [480, 1440]], p=2, dt=40, color="rojo", op=0.35),
    L_nota("le quedan limpios entre 10 y 30 €", 760, 1550, p=2, dt=46, tam=60),
    L_foto("g_monedas", 1720, 1450, 150, p=2, dt=10)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=2, x=1000, y=1360, z=1.0, dur=30)],
   fuente="modelosdeplandenegocios.com (estimación, sin metodología pública)")

# ============================================================ 14-16 · parte 2: el aparato y el sabor
capitulo(14, 2, "El aparato *y el sabor*", "De dónde viene lo que se vende", "shipping_containers_logistics_70")

LZ(15, [(15, 0), (15, "fabrica más"), (15, "En dos mil")], [
    L_circulo(640, 560, 430, 300, color="tinta", w=4, dur=24),
    L_rotulo("China", 640, 220, tam=80, dt=10),
    L_punto(840, 640, dt=20, r=20),
    L_rotulo("Bao'an", 800, 640, a="d", tam=56, dt=24), L_texto("un distrito de Shenzhen", 800, 700, a="d", dt=28),
    L_flecha([[900, 600], [1180, 420]], p=1, w=5),
    L_cifra("+95 %", 1500, 380, p=1, dt=10, tam=180, color="rojo"),
    L_texto("de los cigarrillos electrónicos", 1500, 500, p=1, dt=18), L_texto("que se fabrican en China", 1500, 545, p=1, dt=22),
    L_foto("g_barco", 2800, 620, 900, p=2),
    L_cifra("≈ 10.100 M€", 2800, 790, p=2, dt=8, tam=140, color="azul"),
    L_texto("exportó China en vapeadores en 2024", 2800, 900, p=2, dt=16)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=2, x=2800, y=600, z=1.0, dur=32)],
   fuente="TMTPost, 28-4-2025")

CAT = geo(1.6, 41.75)
LZ(16, [(16, 0), (16, "Según el estudio"), (16, "El aparato cruza"), (16, "El sabor se mezcla")], [
    L_mapa_espana(),
    L_rotulo("Pero los líquidos, no", 960, 110, tam=70, fijo=True, sale=2),
    L_punto(*CAT, p=1, r=22),
    L_rotulo("Cataluña", CAT[0] - 40, CAT[1] - 60, a="d", p=1, dt=6, tam=54),
    L_cifra("80 %", 1580, 260, a="i", p=1, dt=10, tam=170, color="rojo"),
    L_texto("de la producción", 1585, 370, a="i", p=1, dt=18), L_texto("de líquidos de España", 1585, 410, a="i", p=1, dt=22),
    L_foto("g_barco", 2380, 1050, 420, p=2),
    L_pildora("Desde Shenzhen", 2380, 1120, p=2, dt=8, color="tinta", tam=40),
    L_flecha([[2100, 960], [1700, 700], [CAT[0] + 30, CAT[1] + 40]], p=2, dt=6, w=5, color="tinta", dur=40),
    L_nota("el aparato cruza medio mundo", 2180, 820, p=2, dt=30, tam=52),
    L_nota("el sabor, aquí al lado", CAT[0] - 120, CAT[1] + 140, p=3, tam=60)],
   cam=[dict(x=780, y=600, z=0.82), dict(p=1, x=1300, y=500, z=0.95, dur=30), dict(p=2, x=1500, y=640, z=0.7, dur=30)],
   fuente="Afi para UPEV (contribución a TRIS, 2025) · TMTPost, 28-4-2025")

# ============================================================ 17-24 · parte 3: quien compra
capitulo(17, 3, "Quién *compra*", "Los datos de Sanidad", "doctor_consultation_patient_office_27")

YB = 900   # base del grafico de pendiente: 0 % en y=900, 30 px por punto
LZ(18, [(18, 0), (18, "En dos mil veinte"), (18, "Casi el doble")], [
    L_texto("Ha usado alguna vez un cigarrillo electrónico · de 15 a 64 años", 880, 170, dt=2),
    L_traza([[380, YB], [1420, YB]], w=3, color="tinta", dur=20),
    L_punto(1300, YB - 19 * 30, dt=8, r=18, color="azul", pulso=False),
    L_cifra("19 %", 1300, YB - 19 * 30 - 90, dt=10, tam=110, color="azul"),
    L_rotulo("2024", 1300, YB + 60, tam=50, dt=8),
    L_punto(500, YB - 10.5 * 30, p=1, r=18, color="tinta", pulso=False),
    L_cifra("10,5 %", 500, YB - 10.5 * 30 - 90, p=1, dt=2, tam=110, color="tinta"),
    L_rotulo("2020", 500, YB + 60, p=1, tam=50),
    L_traza([[500, YB - 315], [1300, YB - 570]], p=1, dt=10, w=6, color="rojo", dur=24),
    L_nota("casi el doble en cuatro años", 1000, 640, p=2, tam=58),
    L_archivo(1660, 640, w=440, c=0, dt=6)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=2, x=980, y=560, z=1.03, dur=24)],
   clips=["crowd_plaza_aerial_bw_67"], fuente="EDADES 2024, Plan Nacional sobre Drogas")

LZ(19, [(19, 0), (19, "Y aquí hay"), (19, "Catorce coma"), (20, 0), (20, "Y el perfil")], [
    L_cifra("12 %", 420, 330, tam=180, color="azul"), L_texto("lo usó en el último año", 420, 460, dt=10),
    L_pildora("Más mujeres que hombres", 1330, 250, p=1, color="rojo", tam=44),
    L_barra(1060, 420, 588, p=2, color="rojo", etiqueta="Mujeres", valor="14,7 %", h=70),
    L_barra(1060, 540, 372, p=2, dt=10, color="azul", etiqueta="Hombres", valor="9,3 %", h=70),
    L_archivo(560, 800, w=620, c=0, dt=6),
    [L_punto(2500 + 56 * (j % 10), 300 + 56 * (j // 10), p=3, dt=j // 5, r=17, color="rojo" if j >= 95 else "gris", pulso=False) for j in range(100)],
    L_rotulo("5 de cada 100", 3140, 420, a="i", p=3, dt=20, tam=84, color="rojo"),
    L_texto("lo usaron en el último mes", 3145, 510, a="i", p=3, dt=26),
    L_pildora("Perfil más frecuente: 15–24 años", 3140, 660, a="i", p=4, color="azul", tam=38)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=3, x=3100, y=540, z=1.0, dur=32)],
   clips=["busy_shopping_street_90"], fuente="EDADES 2024, Plan Nacional sobre Drogas · OEDA, infografía EDADES 2024")

LZ(21, [(21, 0), (21, "Según la encuesta"), (21, "El cuarenta y nueve"), (21, "Las chicas")], [
    L_titulo("El dato que *más pesa*", 960, 150, tam=84, marca=0, dtMarca=20),
    L_texto("Encuesta ESTUDES 2025 · estudiantes de 14 a 18 años", 960, 250, p=1),
    L_barra(260, 540, 1400, p=1, dt=6, color="gris", h=110, dur=16),
    L_barra(260, 540, 693, p=2, color="rojo", h=110, dur=26),
    L_cifra("49,5 %", 606, 350, p=2, dt=6, tam=130, color="rojo"),
    L_texto("lo ha probado", 606, 445, p=2, dt=14),
    L_traza([[960, 460], [960, 620]], p=2, dt=20, w=4, color="tinta"), L_texto("la mitad", 960, 650, p=2, dt=24),
    L_pildora("Chicas 50,5 %", 420, 790, p=3, color="rojo", tam=42), L_pildora("Chicos 48,5 %", 840, 790, p=3, dt=10, color="azul", tam=42),
    L_archivo(1500, 820, w=480, c=0, p=1, dt=6)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=3, x=960, y=560, z=1.0, dur=24)],
   clips=["hands_table_notes_topdown_84"], fuente="ESTUDES 2025, Ministerio de Sanidad (5-11-2025)")

def ys(v):
    return 700 - (v - 45) * 40   # pendiente ESTUDES (eje recortado: solo dos puntos)
LZ(22, [(22, 0), (22, "Y la percepción"), (22, "Pero sigue"), (22, "Y venderles")], [
    L_rotulo("2023", 420, 800, tam=50), L_rotulo("2025", 1000, 800, tam=50),
    L_traza([[300, 750], [1120, 750]], w=3, color="tinta", dur=16),
    L_punto(420, ys(54.6), dt=4, r=18, color="tinta", pulso=False), L_cifra("54,6 %", 420, ys(54.6) - 90, dt=4, tam=100, color="tinta"),
    L_punto(1000, ys(49.5), dt=14, r=18, color="rojo", pulso=False), L_cifra("49,5 %", 1000, ys(49.5) + 100, dt=14, tam=100, color="rojo"),
    L_traza([[420, ys(54.6)], [1000, ys(49.5)]], dt=18, w=6, color="rojo", dur=20),
    L_pildora("Percepción de riesgo: en máximos", 1500, 280, p=1, color="azul", tam=36),
    L_rotulo("Pero sigue siendo la mitad", 1500, 460, p=2, tam=52, color="rojo"),
    L_archivo(1500, 720, w=520, c=0, p=1, dt=6),
    L_titulo("Venderles *está prohibido*", 960, 1010, p=3, tam=100, marca=3, dtMarca=14)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=3, x=960, y=640, z=1.0, dur=26)],
   clips=["doctor_writing_prescription_desk_26"], fuente="ESTUDES 2025, Ministerio de Sanidad")

ALI = geo(-0.48, 38.35)
LZ(23, [(23, 0), (23, "En julio"), (23, "Según publicó"), (23, "en nueve se constató")], [
    L_mapa_espana(),
    L_titulo("¿Cómo llega *a sus manos*?", 960, 120, tam=80, fijo=True, marca=0, dtMarca=20, sale=2),
    L_punto(*ALI, p=1, r=20),
    L_rotulo("Alicante", ALI[0] + 40, ALI[1] - 30, a="i", p=1, dt=6, tam=54),
    L_texto("Guardia Civil · julio de 2026", ALI[0] + 44, ALI[1] + 30, a="i", p=1, dt=12),
    L_recorte("Venta a menores constatada en *9 de 10* establecimientos inspeccionados", 2700, 430, w=1000, tam=58, marca=3, dtMarca=10,
              p=2, rot=1, cabecera="Problemas Millonarios · Hemeroteca", fecha="16 jul. 2026", fuente="El Periòdic, 16-7-2026", lineas=2),
    L_tabla(2200, 800, 10, 1, 100, 100, p=3, color="tinta", w=3, sobra=10),
    [L_mancha([[2200 + 100 * j, 800], [2300 + 100 * j, 800], [2300 + 100 * j, 900], [2200 + 100 * j, 900]], p=3, dt=16 + 3 * j, color="rojo") for j in range(9)],
    L_texto("9 de 10 establecimientos inspeccionados", 2700, 950, p=3, dt=40),
    L_foto("g_periodico", 3430, 900, 360, p=2, dt=14)],
   cam=[dict(x=780, y=600, z=0.8), dict(p=1, x=1100, y=780, z=1.4, dur=28), dict(p=2, x=2700, y=620, z=1.0, dur=32)],
   fuente="El Periòdic, 16-7-2026")

LZ(24, [(24, 0), (24, "Una, a unos"), (24, "Son infracciones")], [
    L_archivo(560, 430, w=820, c=0),
    L_cifra("12", 1350, 330, tam=220, color="rojo", dt=4),
    L_texto("máquinas expendedoras", 1350, 480, dt=12), L_texto("sin control de edad", 1350, 525, dt=16),
    L_traza([[1050, 780], [1650, 780]], p=1, w=4, color="tinta", dur=16),
    L_punto(1050, 780, p=1, r=18, pulso=False), L_punto(1650, 780, p=1, dt=14, r=18, color="azul", pulso=False),
    L_texto("una máquina", 1050, 840, p=1, dt=4), L_texto("un instituto", 1650, 840, p=1, dt=16),
    L_rotulo("≈ 50 metros", 1350, 720, p=1, dt=18, tam=60),
    L_pildora("Propuestas de sanción, no multas firmes", 560, 760, p=2, color="tinta", tam=36)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=2, x=960, y=580, z=1.0, dur=24)],
   clips=["vending_machine_drinks_73"], fuente="El Periòdic, 16-7-2026")

# ============================================================ 25-31 · parte 4: el dinero publico
capitulo(25, 4, "El dinero *público*", "Un impuesto nuevo desde 2024", "euro_coins_78")

LZ((25, "Cero coma quince"), [(25, "Cero coma quince"), (25, "Y cero coma veinte")], [
    L_texto("Impuesto por cada mililitro de líquido", 700, 250),
    L_tabla(200, 330, 2, 2, 500, 170, color="tinta", w=3),
    L_texto("Hasta 15 mg/ml de nicotina", 450, 390, dt=6), L_texto("o sin nicotina", 450, 440, dt=10),
    L_rotulo("0,15 €", 950, 415, dt=12, tam=90, color="azul"),
    L_texto("Más de 15 mg/ml", 450, 585, p=1), L_rotulo("0,20 €", 950, 585, p=1, dt=6, tam=90, color="rojo"),
    L_archivo(1550, 480, w=600, c=0, dt=6), L_texto("Ley 7/2024", 1550, 700, dt=14)],
   cam=[dict(x=960, y=500, z=1.02), dict(p=1, x=960, y=540, z=1.0, dur=24)],
   clips=["legal_text_book_pages_law_47"], fuente="Ley 7/2024 · Agencia Tributaria")

LZ(26, [(26, 0), (26, "En la práctica"), (26, "Y encima")], [
    L_pildora("Se cobra desde el 1 de abril de 2025", 960, 190, color="tinta", tam=40),
    frasco(330, 900, 230, 420, dt=8, lleno=0.85),
    L_rotulo("10 ml", 330, 960, dt=24, tam=56),
    L_cifra("10 ml", 760, 540, p=1, dt=10, tam=100, color="tinta", fija=True),
    L_rotulo("×", 965, 540, p=1, dt=16, tam=90),
    L_cifra("0,15 €", 1170, 540, p=1, dt=20, tam=100, color="azul", fija=True),
    L_rotulo("=", 1390, 540, p=1, dt=26, tam=90),
    L_cifra("1,50 €", 1610, 540, p=1, dt=32, tam=100, color="rojo", fija=True),
    L_texto("de impuesto por frasco", 1610, 640, p=1, dt=38),
    L_circulo(1610, 540, 190, 80, p=1, dt=44),
    L_pildora("Y encima, IVA del 21 %", 1610, 780, p=2, color="rojo", tam=44),
    L_archivo(1000, 860, w=440, c=0, p=1, dt=20)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=1000, y=580, z=1.0, dur=24)],
   clips=["cash_register_small_shop_payment_9"], fuente="Agencia Tributaria · cálculo sobre la tarifa oficial")

LZ(27, [(27, 0), (27, "Según la Agencia"), (27, "Desde julio"), (27, "La propia")], [
    L_titulo("¿Cuánto *recaudó*?", 160, 180, a="i", tam=96, marca=0, dtMarca=20),
    L_archivo(1400, 400, w=700, c=0, dt=4),
    L_cifra("30 M€", 160, 400, a="i", p=1, tam=200, color="azul"),
    L_texto("en su primer año · Agencia Tributaria", 165, 560, a="i", p=1, dt=10),
    [L_mancha([[200 + 120 * j, 900], [290 + 120 * j, 900], [290 + 120 * j, 740], [200 + 120 * j, 740]], p=2, dt=4 * j, color="azul", op=0.8) for j in range(6)],
    [L_texto(m, 245 + 120 * j, 940, p=2, dt=4 * j) for j, m in enumerate(("jul", "ago", "sep", "oct", "nov", "dic"))],
    L_texto("poco más de 4 M€ al mes", 560, 690, p=2, dt=24),
    L_nota("«impacto menor»", 1400, 800, p=3, tam=80),
    L_texto("dice la propia Hacienda", 1400, 900, p=3, dt=12)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=960, y=580, z=1.0, dur=24)],
   clips=["counting_coins_36"], fuente="AEAT, Informe anual de recaudación 2025")

LZ(28, [(28, 0), (28, "El vapeo declarado"), (28, "Y deja una")], [
    L_rotulo("Impuesto sobre el tabaco · 2025", 300, 330, a="i", tam=56),
    L_barra(300, 460, 3670, color="tinta", h=120, valor="7.340 M€", tamV=110, dur=110, dt=6),
    L_foto("g_cajetilla", 3870, 380, 170, dt=90),
    L_rotulo("Impuesto sobre el vapeo · 2025", 300, 660, a="i", tam=56, dt=10),
    L_barra(300, 780, 15, color="rojo", h=120, valor="30 M€", tamV=110, dt=14),
    L_nota("ni el 0,5 %", 980, 960, p=1, tam=150, sale=2),
    L_foto("g_cajetilla", 1130, 1470, 150, p=2, dt=4),
    L_pildora("¿Se vende poco?", 700, 1600, p=2, color="azul", tam=60),
    L_pildora("¿O una parte no se declara?", 1560, 1600, p=2, dt=14, color="rojo", tam=60)],
   cam=[dict(x=960, y=560, z=1.0), dict(p=0, dt=16, x=3300, y=560, z=1.0, dur=100), dict(p=1, x=2300, y=700, z=0.40, dur=30),
        dict(p=2, x=1130, y=1560, z=1.0, dur=30)],
   fuente="AEAT, Informe anual de recaudación 2025")

LZ(29, [(29, 0), (29, "Según ella"), (29, "Es la cifra"), (29, "Pero hay hechos")], [
    L_rotulo("La respuesta de la patronal", 960, 200, tam=70),
    L_texto("Producto vendido en España", 960, 320, p=1),
    L_barra(260, 430, 1400, p=1, dt=4, color="gris", h=100, dur=16),
    L_barra(1100, 430, 560, p=1, dt=18, color="rojo", h=100, dur=20),
    L_rotulo("40 % ilegal", 1380, 430, p=1, dt=34, tam=60, color="blanco"),
    L_texto("según la patronal", 1380, 520, p=1, dt=36),
    L_pildora("Parte interesada · sin metodología pública", 560, 690, p=2, color="tinta", tam=36),
    L_archivo(1400, 770, w=600, c=0, p=3),
    L_nota("pero hay hechos", 560, 860, p=3, dt=8, tam=66)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=2, x=960, y=560, z=1.0, dur=24)],
   clips=["warehouse_shelves_boxes_stacked_18"], fuente="UPEV, vía Vozpópuli, 12-6-2026")

abre(30, [(30, 0)], "stack_of_cigarette_cartons_22", "Peligros (Granada) · mayo de 2026", "Hacienda y la Guardia Civil desmantelan una nave",
     fuente="Ministerio de Hacienda / AEAT, 28-5-2026")

LZ((30, "Había ocho mil"), [(30, "Había ocho mil"), (30, "y material valorado")], [
    L_foto("g_nave", 560, 700, 900, dt=2),
    L_texto("Presuntamente preparaba líquidos de forma ilegal", 560, 790, dt=10),
    L_cifra("8.000", 1450, 330, tam=180, color="azul", dt=4),
    L_texto("envases listos para la venta", 1450, 450, dt=12),
    L_cifra("≈ 890.000 €", 1450, 640, p=1, tam=130, color="rojo"),
    L_texto("en material", 1450, 740, p=1, dt=10)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=1, x=980, y=560, z=1.02, dur=24)],
   fuente="Ministerio de Hacienda / AEAT, 28-5-2026")

LZ(31, [(31, 0), (31, "Hubo tres"), (31, "Nadie ha sido")], [
    L_tabla(160, 280, 4, 1, 400, 260, color="tinta", w=3),
    L_cifra("170", 360, 380, tam=130, color="azul", dt=6), L_texto("comercios", 360, 480, tam=22, dt=10), L_texto("inspeccionados", 360, 512, tam=22, dt=10),
    L_cifra("8", 760, 380, tam=130, color="azul", dt=12), L_texto("comunidades", 760, 490, tam=22, dt=16),
    L_cifra("3", 1160, 380, p=1, tam=130, color="rojo"), L_texto("detenidos", 1160, 490, p=1, tam=22, dt=4),
    L_cifra("4", 1560, 380, p=1, dt=8, tam=130, color="rojo"), L_texto("empresas", 1560, 480, p=1, tam=22, dt=12), L_texto("investigadas", 1560, 512, p=1, tam=22, dt=12),
    L_titulo("Nadie ha sido *condenado*", 160, 740, a="i", p=2, tam=74, marca=2, dtMarca=16),
    L_texto("presunto delito contra la Hacienda Pública", 165, 840, a="i", p=2, dt=10),
    L_archivo(1450, 820, w=560, c=0, p=1, dt=6)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=960, y=560, z=1.0, dur=24)],
   clips=["old_archive_folders_59"], fuente="Ministerio de Hacienda / AEAT, 28-5-2026")

# ============================================================ 32-42 · parte 5: el decreto
capitulo(32, 5, "Y así *llegamos a hoy*", "Real Decreto 1044/2026", "government_building_50")

D = {24: 300, 29: 1150, 30: 1320, 31: 1490}   # dias de noviembre (31 = 1 de diciembre), 170 px por dia
LZ((32, "cinco días"), [(32, "cinco días"), (32, "El texto no"), (33, 0), (33, "Y hoy ya")], [
    L_traza([[160, 600], [1760, 600]], w=4, color="tinta", dur=30),
    L_punto(D[24], 600, dt=6, pulso=False, color="azul"), L_rotulo("24 nov.", D[24], 680, tam=50, dt=6), L_texto("Aprobado en el Consejo de Ministros", 200, 520, a="i", dt=10),
    L_punto(D[29], 600, dt=16, pulso=False, color="tinta"), L_rotulo("29 nov.", D[29], 680, tam=50, dt=16), L_texto("Elecciones generales", D[29], 740, dt=20, sale=2),
    L_traza([[D[24], 440], [D[24], 420], [D[29], 420], [D[29], 440]], dt=24, w=5, color="rojo", dur=20),
    L_pildora("5 días antes", (D[24] + D[29]) / 2, 360, dt=34, color="rojo", tam=40),
    L_nota("el texto se conoció después", 700, 860, p=1, tam=58),
    L_punto(D[30], 600, p=2, pulso=False), L_rotulo("30 nov.", D[30], 680, p=2, tam=50), L_pildora("BOE", D[30], 500, p=2, dt=6, color="tinta", tam=40),
    L_archivo(1600, 250, w=440, c=0, p=2, dt=8),
    L_punto(D[31], 600, p=3, r=22), L_rotulo("1 dic.", D[31], 680, p=3, tam=50, color="rojo"), L_pildora("En vigor", D[31], 780, p=3, dt=6, color="rojo", tam=44)],
   cam=[dict(x=900, y=540, z=1.0), dict(p=2, x=1000, y=540, z=1.04, dur=28)],
   clips=["signing_official_form_pen_48"], fuente="El Español · Noticias de Álava, 25-11-2026 · BOE-A-2026-25082")

LZ(34, [(34, 0), (34, "Que los cigarrillos"), (34, "Con nicotina")], [
    L_titulo("¿Qué *dice*?", 160, 160, a="i", tam=96, marca=0, dtMarca=12),
    L_recorte("Los cigarrillos electrónicos y sus recargas solo podrán tener *sabor a tabaco*", 760, 560, w=1060, tam=60, marca=1, dtMarca=40,
              p=1, rot=-1, cabecera="Problemas Millonarios · Hemeroteca", fecha="30 nov. 2026", fuente="BOE, Real Decreto 1044/2026", lineas=2),
    L_pildora("Con nicotina", 1560, 480, p=2, color="azul", tam=44),
    L_pildora("Sin nicotina", 1560, 600, p=2, dt=10, color="azul", tam=44),
    L_texto("las dos, solo sabor a tabaco", 1560, 680, p=2, dt=20)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=2, x=1000, y=540, z=1.0, dur=24)],
   fuente="BOE, RD 1044/2026")

LZ(35, [(35, 0), (35, "Ojo"), (35, "Prohíbe sus")], [
    L_texto("Por primera vez, el decreto define el vapeador desechable", 960, 200),
    L_tabla(360, 330, 2, 1, 600, 360, color="tinta", w=3, dt=6),
    L_pildora("Los desechables", 660, 410, color="azul", tam=46, dt=12),
    L_pildora("Sus sabores", 1260, 410, color="rojo", tam=46, dt=18),
    L_rotulo("No se prohíben", 660, 580, p=1, tam=70, color="azul"),
    L_rotulo("Prohibidos", 1260, 580, p=2, tam=80, color="rojo"),
    L_circulo(1260, 580, 230, 70, p=2, dt=12),
    L_nota("les alcanza por el sabor", 960, 850, p=2, dt=8, tam=60)],
   cam=[dict(x=960, y=520, z=1.04), dict(p=1, x=960, y=560, z=1.0, dur=24)],
   fuente="BOE, RD 1044/2026 (arts. 3 y 52)")


def mes(m):
    """Linea de los plazos: meses desde el 1 de diciembre de 2026 -> x del lienzo (120 px por mes)."""
    return 300 + 120 * m


def plazos_base(dt=0, dur=36):
    return [L_traza([[180, 600], [mes(19), 600]], w=4, color="tinta", dur=dur, dt=dt),
            L_punto(mes(0), 600, dt=dt + 6, r=20, color="tinta", pulso=False),
            L_rotulo("1 dic. 2026", mes(0), 680, tam=46, dt=dt + 6), L_texto("en vigor", mes(0), 740, dt=dt + 10)]


LZ(36, [(36, 0), (36, "Fabricantes"), (36, "Y para seguir"), (36, "Es decir")], [
    L_titulo("Los *plazos*", 760, 220, tam=100, marca=0, dtMarca=14),
    plazos_base(dt=6),
    L_traza([[mes(0), 520], [mes(0), 500], [mes(10), 500], [mes(10), 520]], p=1, w=5, color="azul", dur=24),
    L_pildora("10 meses: fabricar e importar lo anterior", (mes(0) + mes(10)) / 2, 430, p=1, dt=16, color="azul", tam=38),
    L_punto(mes(10), 600, p=1, dt=20, pulso=False, color="azul"), L_rotulo("≈ oct. 2027", mes(10), 680, p=1, dt=20, tam=46, color="azul"),
    L_traza([[mes(0), 800], [mes(0), 820], [mes(18), 820], [mes(18), 800]], p=2, w=5, color="rojo", dur=30),
    L_pildora("18 meses: seguir vendiéndolo", mes(13), 890, p=2, dt=20, color="rojo", tam=38),
    L_punto(mes(18), 600, p=2, dt=24, r=20), L_rotulo("≈ jun. 2028", mes(18), 680, p=2, dt=24, tam=46, color="rojo"),
    L_nota("los sabores, en la estantería hasta entonces", mes(12), 1010, p=3, tam=54),
    L_foto("g_reloj", mes(18), 540, 150, p=3, dt=6)],
   cam=[dict(x=900, y=520, z=1.0), dict(p=1, x=1100, y=560, z=1.0, dur=26), dict(p=2, x=1400, y=640, z=0.7, dur=30),
        dict(p=3, x=1400, y=700, z=0.7, dur=26)],
   fuente="BOE, disposición transitoria única (fechas aproximadas: cálculo)")

LZ(37, [(37, 0), (37, "Según el Ministerio"), (37, "a partir del")], [
    plazos_base(dur=10),
    L_punto(mes(10), 600, pulso=False, color="azul", sale=1), L_rotulo("≈ oct. 2027", mes(10), 680, tam=46, color="azul", sale=1),
    L_punto(mes(18), 600, pulso=False, sale=1), L_rotulo("≈ jun. 2028", mes(18), 680, tam=46, color="rojo", sale=1),
    L_foto("g_reloj", mes(18), 540, 150, sale=1),
    L_titulo("Un *segundo reloj*", mes(2.6), 300, tam=96, marca=0, dtMarca=8, dt=4),
    L_texto("Reglamento europeo de pilas y baterías · según Sanidad", mes(2.6), 400, p=1),
    L_punto(mes(2.6), 600, p=2, r=26, color="rojo"),
    L_rotulo("18 feb. 2027", mes(2.6), 680, p=2, dt=4, tam=56, color="rojo"),
    L_pildora("Fuera del mercado", mes(2.6), 820, p=2, dt=12, color="rojo", tam=44),
    L_texto("aparatos con una batería que no se puede extraer", mes(2.6), 900, p=2, dt=20),
    L_foto("g_reloj", 1450, 920, 170, p=2, dt=24)],
   cam=[dict(x=1400, y=600, z=0.62), dict(p=0, dt=6, x=900, y=520, z=0.95, dur=36), dict(p=2, x=800, y=640, z=1.0, dur=24)],
   fuente="Reglamento (UE) 2023/1542 · Acta Sanidad–UPEV, 27-7-2026")

abre((37, "La prohibición"), [(37, "La prohibición"), (37, "Llega de Bruselas")], "brussels_european_commission_building_35", extra=[
    L_rotulo("No llega de Madrid", 120, 740, a="i", tam=84, color="blanco", fijo=True, sombra=True, dt=6),
    L_rotulo("Llega de la UE, por la batería", 120, 860, a="i", tam=84, color="ama", fijo=True, sombra=True, p=1)])

LZ(38, [(38, 0), (38, "La Comisión"), (38, "Y dijo que")], [
    L_titulo("No fue una norma *sin críticas*", 960, 150, tam=80, marca=0, dtMarca=16),
    L_archivo(1450, 540, w=700, c=0, dt=6),
    L_pildora("CNMC", 160, 360, a="i", p=1, color="azul", tam=48),
    L_texto("pidió pruebas de que prohibir sabores", 165, 450, a="i", p=1, dt=8),
    L_texto("reduce el consumo de los jóvenes", 165, 500, a="i", p=1, dt=12),
    L_pildora("Limita la libertad de empresa", 160, 660, a="i", p=2, color="rojo", tam=44),
    L_flecha([[400, 710], [400, 790]], p=2, dt=10, w=5),
    L_rotulo("Debería ir en una ley", 160, 860, a="i", p=2, dt=16, tam=70),
    L_traza([[160, 920], [860, 920]], p=2, dt=26, w=5, color="ama", dur=14)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=2, x=960, y=560, z=1.0, dur=24)],
   clips=["law_books_54"], fuente="CNMC, IPN/CNMC/040/24, 10-4-2025")

LZ(39, [(39, 0), (39, "La patronal"), (39, "Quería que"), (39, "Fuera bazares")], [
    L_titulo("La paradoja *más curiosa*", 960, 160, tam=84, marca=0, dtMarca=20),
    L_texto("La patronal de las tiendas pedía más regulación, no menos", 960, 270, p=1),
    L_pildora("Solo tiendas especializadas", 960, 400, p=2, color="azul", tam=52),
    L_pildora("Bazares", 400, 600, p=3, color="tinta", tam=46), tacha(400, 600, 260, p=3, dt=10, color="rojo"),
    L_pildora("Gasolineras", 960, 600, p=3, dt=6, color="tinta", tam=46), tacha(960, 600, 340, p=3, dt=16, color="rojo"),
    L_pildora("Máquinas", 1520, 600, p=3, dt=12, color="tinta", tam=46), tacha(1520, 600, 280, p=3, dt=22, color="rojo"),
    L_archivo(960, 840, w=420, c=0, p=3, dt=10), L_archivo(1520, 840, w=420, c=1, p=3, dt=16)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=3, x=960, y=580, z=1.0, dur=24)],
   clips=["aerial_view_gas_station_road_8", ("vending_machine_drinks_73", 3)],
   fuente="Acta Sanidad–UPEV, 27-7-2026 · contribución de UPEV a TRIS")

LZ(40, [(40, 0), (40, "Iba en una"), (40, "Pero con la")], [
    L_titulo("Esa medida *existía*", 960, 160, tam=88, marca=0, dtMarca=16),
    L_traza([[200, 560], [1700, 560]], w=4, color="tinta", dur=24),
    L_punto(400, 560, p=1, pulso=False, color="azul"), L_rotulo("Julio de 2026", 400, 640, p=1, tam=48),
    L_pildora("Proyecto de ley antitabaco", 400, 460, p=1, dt=6, color="azul", tam=40),
    L_texto("incluía: solo tiendas especializadas", 400, 710, p=1, dt=14),
    L_punto(1500, 560, p=2, pulso=False, color="tinta"), L_rotulo("Cortes disueltas", 1500, 640, p=2, tam=48),
    L_texto("por las elecciones · según El Español", 1500, 710, p=2, dt=8),
    L_nota("la ley, en el aire", 1500, 440, p=2, dt=14, tam=66),
    L_foto("g_escritura", 960, 1010, 460, p=2, dt=6, gris=0.8)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=2, x=960, y=560, z=1.0, dur=24)],
   fuente="eldiario.es, 21-7-2026 · El Español, 25-11-2026")

LZ(41, [(41, 0), (41, "La parte que temían"), (41, "Y ha salido")], [
    L_traza([[960, 160], [960, 960]], w=3, color="tinta", dur=20),
    L_pildora("Lo que querían", 480, 220, color="azul", tam=44),
    L_rotulo("Una ley", 480, 360, tam=96, dt=6),
    L_foto("g_escritura", 480, 690, 460, dt=10, gris=0.9, op=0.7),
    L_rotulo("Decaída", 480, 820, dt=20, tam=80, color="rojo"), tacha(480, 360, 380, dt=24, color="rojo"),
    L_pildora("Lo que temían", 1440, 220, p=1, color="rojo", tam=44),
    L_rotulo("Un decreto", 1440, 360, p=1, dt=6, tam=96),
    L_texto("no necesita al Congreso", 1440, 450, p=1, dt=12),
    L_archivo(1440, 640, w=440, c=0, p=1, dt=14),
    L_rotulo("Ha salido", 1440, 840, p=2, tam=90, color="azul"),
    L_circulo(1440, 840, 220, 80, p=2, dt=10, color="azul")],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=960, y=560, z=1.0, dur=24)],
   clips=["signing_official_form_pen_48"], fuente="El Español, 25-11-2026")

LZ(42, [(42, 0), (42, "Según la patronal"), (42, "Y avisa"), (42, "Son previsiones")], [
    L_titulo("¿Cuánto *les afecta*?", 960, 160, tam=88, marca=0, dtMarca=16),
    L_texto("Facturación de una tienda", 960, 300, p=1),
    L_barra(260, 400, 1400, p=1, dt=4, color="gris", h=90, dur=16),
    L_barra(260, 400, 933, p=1, dt=16, color="rojo", h=90, dur=24),
    L_mancha([[1193, 355], [1380, 355], [1380, 445], [1193, 445]], p=1, dt=40, color="rojo", op=0.4),
    L_rotulo("Podrían perder de 2/3 a 4/5", 820, 520, p=1, dt=30, tam=56, color="rojo"),
    L_cifra("+90 %", 520, 720, p=2, tam=160, color="rojo"),
    L_texto("de las ventas, fuera del circuito legal", 520, 830, p=2, dt=10),
    L_archivo(1450, 700, w=560, c=0, p=2, dt=6),
    L_pildora("Previsiones de una parte interesada que se opone a la norma", 960, 945, p=3, color="tinta", tam=32)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=960, y=560, z=1.0, dur=24)],
   clips=["closed_shutter_shop_empty_street_60"], fuente="UPEV (TRIS, 2025) · Moncloa.com, 22-11-2024 · El Español, 25-11-2026")

# ============================================================ 43-48 · parte 6: la salida de emergencia
capitulo(43, 6, "La salida *de emergencia*", "Otro producto que se vuelva a comprar", "shopfront_shutter_morning_5")

LZ((43, "Y el candidato"), [(43, "Y el candidato"), (44, 0), (44, "Según la asociación"), (44, "Y para dos mil"), (44, "Un sesenta")], [
    L_titulo("Bolsas *de nicotina*", 960, 170, tam=90, marca=0, dtMarca=16),
    L_texto("Pequeños sobres que se colocan entre la encía y el labio", 960, 270, p=1),
    L_traza([[400, 900], [1360, 900]], p=2, w=3, color="tinta", dur=16),
    L_mancha([[500, 900], [760, 900], [760, 600], [500, 600]], p=2, dt=6, color="azul"),
    L_rotulo("≈ 5 M", 630, 550, p=2, dt=12, tam=64, color="azul"), L_texto("latas vendidas en 2025", 630, 950, p=2, dt=14),
    L_mancha([[960, 900], [1220, 900], [1220, 420], [960, 420]], p=3, color="rojo", op=0.55),
    L_rotulo("8 M", 1090, 370, p=3, dt=8, tam=64, color="rojo"), L_texto("previsión para 2026", 1090, 950, p=3, dt=10),
    L_flecha([[680, 500], [960, 360]], p=4, w=4, dur=14),
    L_pildora("60 % más en un año", 1600, 420, p=4, dt=6, color="rojo", tam=46),
    L_archivo(1600, 760, w=480, c=0, p=1, dt=8)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=960, y=580, z=1.0, dur=24)],
   clips=["woman_behind_counter_73"], fuente="Asociación de bolsas de nicotina, vía 2Firsts, 19-3-2026")

LZ(45, [(45, 0), (45, "Y el impuesto"), (45, "Con el iva")], [
    L_cifra("≈ 5 €", 400, 330, tam=180, color="azul"),
    L_texto("una lata de unas 20 bolsas, de media", 400, 460, dt=10),
    L_foto("g_monedas", 1650, 500, 170, dt=6),
    L_texto("Impuesto especial (0,10 € por gramo): 28 % del precio", 260, 570, a="i", p=1),
    L_barra(260, 660, 1400, p=1, dt=4, color="gris", h=100, dur=16),
    L_barra(260, 660, 392, p=1, dt=16, color="rojo", h=100, dur=18),
    L_rotulo("28 %", 456, 660, p=1, dt=30, tam=56, color="blanco"),
    L_barra(652, 660, 294, p=2, color="ama", h=100, dur=18),
    L_traza([[260, 740], [260, 760], [946, 760], [946, 740]], p=2, dt=14, w=5, color="tinta", dur=16),
    L_rotulo("Con el IVA: 49 %", 603, 830, p=2, dt=22, tam=60, color="rojo")],
   cam=[dict(x=960, y=520, z=1.0), dict(p=1, x=960, y=580, z=1.0, dur=24)],
   fuente="Asociación de bolsas de nicotina, vía 2Firsts, 19-3-2026")


def mg(v):
    return 300 + 70 * v   # eje de nicotina: 0-20 mg


LZ(46, [(46, 0), (46, "Como máximo"), (46, "La primera"), (47, 0), (47, "Buena parte")], [
    L_titulo("El decreto *le pone techo*", 960, 160, tam=84, marca=0, dtMarca=16),
    L_traza([[mg(0), 680], [mg(20) + 40, 680]], w=3, color="tinta", dur=20, dt=6),
    [L_traza([[mg(v), 665], [mg(v), 695]], w=3, color="tinta", dt=12) for v in (0, 5, 10, 15, 20)],
    [L_texto("%d mg" % v, mg(v), 760, dt=14) for v in (0, 5, 10, 15, 20)],
    L_traza([[mg(4), 420], [mg(4), 700]], p=1, w=7, color="rojo", dur=14),
    L_rotulo("Máx. 4 mg por sobre", mg(4), 380, p=1, dt=8, tam=56, color="rojo"),
    L_traza([[mg(1), 600], [mg(1), 700]], p=2, w=4, color="tinta", dur=10),
    L_nota("primera propuesta: menos de 1 mg", mg(1) + 40, 860, p=2, dt=8, tam=50),
    L_mancha([[mg(5), 640], [mg(20), 640], [mg(20), 720], [mg(5), 720]], p=3, color="azul", op=0.45),
    L_texto("Lo que se vende hoy: de 5 a 20 mg", (mg(5) + mg(20)) / 2, 600, p=3, dt=8, color="azul"),
    L_archivo(1620, 400, w=420, c=0, p=3, dt=10),
    L_nota("buena parte tendrá que cambiar de fórmula", 1250, 960, p=4, tam=58)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=3, x=1000, y=560, z=1.0, dur=24)], clips=["woman_behind_counter_73"],
   fuente="BOE, RD 1044/2026 (art. 52) · El Español · 2Firsts, 19-3-2026")

PROH = [("Cafeína", 560, 330), ("Taurina", 1360, 330), ("CBD", 560, 470), ("Sabores que no sean tabaco", 1360, 470)]
LZ(48, [(48, 0), (48, "la taurina"), (48, "el ce be de"), (48, "y los sabores"), (48, "La salida")], [
    L_texto("El decreto también lo prohíbe en las bolsas", 960, 190),
    [L_pildora(t, x, y, p=k, dt=4 if k == 0 else 0, color="tinta", tam=48) for k, (t, x, y) in enumerate(PROH)],
    [tacha(x, y, 48 * 0.55 * len(t) + 80, p=k, dt=14, color="rojo") for k, (t, x, y) in enumerate(PROH)],
    L_nota("la salida de emergencia, a medio cerrar", 960, 640, p=4, tam=60),
    L_foto("g_persiana", 960, 1060, 380, p=4, dt=8)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=4, x=960, y=640, z=1.0, dur=26)],
   fuente="BOE, RD 1044/2026 (art. 52)")

# ============================================================ 49-52 · cierre
abre(49, [(49, 0)], "empty_street_night_shop_lights_34", extra=[
    L_titulo("¿Cómo ganan dinero las tiendas de *cada esquina*?", 116, 840, a="i", tam=84, ancho=1400, color="blanco", sombra=True, fijo=True,
             marca=0, dtMarca=30, dt=6)])

LZ(50, [(50, 0), (50, "Porque el aparato"), (50, "y lo que deja"), (50, "Y porque lo que"), (50, "Es el sabor")], [
    L_rotulo("1", 160, 260, tam=90, color="rojo"), L_texto("Abrir una cuesta poco", 260, 230, a="i", dt=4),
    L_barra(260, 290, 600, dt=8, color="tinta", h=40, valor="≈ 20.000 €", tamV=40),
    L_rotulo("2", 160, 480, p=1, tam=90, color="rojo"), L_texto("El aparato llega desde Shenzhen", 260, 450, a="i", p=1, dt=4),
    L_foto("g_barco", 1200, 520, 420, p=1, dt=8),
    L_rotulo("3", 160, 700, p=2, tam=90, color="rojo"), L_texto("Deja margen la recarga que vuelves a comprar", 260, 670, a="i", p=2, dt=4),
    L_traza([[260, 740], [1100, 740]], p=2, dt=6, w=3, color="tinta", dur=14),
    L_punto(320, 740, p=2, dt=10, r=20, color="azul", pulso=False),
    [L_punto(460 + 130 * j, 740, p=2, dt=14 + 4 * j, r=12, color="rojo", pulso=False) for j in range(5)],
    frasco(1500, 760, 220, 380, p=2, dt=10),
    L_rotulo("No venden el vapor", 2900, 380, p=3, tam=90, color="gris"),
    L_traza([[2490, 384], [3310, 376]], p=3, dt=16, w=7, color="tinta", dur=12),
    L_titulo("Venden *el sabor*", 2900, 620, p=3, dt=34, tam=150, marca=4, dtMarca=6),
    L_archivo(2900, 900, w=440, c=0, p=4)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=3, x=2900, y=520, z=1.0, dur=30)], clips=["pear_lemon_still_life_fruit_88"])

LZ(51, [(51, 0), (51, "Y un sabor")], [
    L_texto("Estudiantes de 14 a 18 años que ya lo han probado", 960, 250, dt=2),
    L_barra(260, 420, 1400, color="gris", h=110, dur=10),
    L_barra(260, 420, 693, color="rojo", h=110, dur=20, dt=6),
    L_rotulo("La mitad", 606, 420, dt=24, tam=60, color="blanco"),
    L_traza([[260, 760], [1500, 760]], p=1, w=4, color="tinta", dur=20),
    L_punto(300, 760, p=1, pulso=False, color="tinta"), L_texto("hoy", 300, 820, p=1),
    L_punto(1500, 760, p=1, dt=16, r=22), L_rotulo("≈ jun. 2028", 1500, 840, p=1, dt=16, tam=50, color="rojo"),
    L_nota("fecha de caducidad", 900, 680, p=1, dt=24, tam=64),
    L_foto("g_reloj", 1720, 900, 180, p=1, dt=10)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=1, x=1000, y=600, z=1.0, dur=24)],
   fuente="ESTUDES 2025 · BOE, RD 1044/2026")

LZ(52, [(52, 0), (52, "Si no funciona"), (52, "Pero ya no")], [
    L_pildora("¿Funciona la norma?", 960, 200, color="tinta", tam=50, sale=2),
    L_flecha([[860, 250], [520, 420]], w=5, dt=8, sale=2),
    L_rotulo("Sí", 640, 300, tam=56, dt=14, sale=2),
    L_foto("g_persiana", 520, 780, 300, dt=16),
    L_texto("muchas tiendas cerrarán", 520, 840, dt=22),
    L_flecha([[1060, 250], [1400, 420]], p=1, w=5, sale=2),
    L_rotulo("No", 1280, 300, p=1, dt=6, tam=56, sale=2),
    L_pildora("Mango", 1400, 520, p=1, dt=10, color="rojo", tam=56),
    L_texto("seguirá vendiéndose", 1400, 610, p=1, dt=16),
    L_titulo("Pero ya no *en la esquina*", 960, 1120, p=2, tam=110, marca=2, dtMarca=16)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=960, y=860, z=1.0, dur=26)])

if __name__ == "__main__":
    G.escribe("VAPEADORES")
