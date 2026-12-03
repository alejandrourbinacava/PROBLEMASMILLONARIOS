"""Shein · «Por que Shein ya vende a mas espanoles que Pull&Bear» — edicion «lienzo» (Vox x Johnny Harris).

Papel rosado y una camara que viaja; metraje a sangre para situar; cada dato como prueba. Recursos propios del
tema: el portatil como escaparate (capas de prendas dentro de la pantalla), la cadena probar -> vender -> repetir
con flechas, el esquema de proveedores alrededor de Panyu, el mapa de envios (paquetes que llegan a Espana), la
frontera de los 150 euros y el arancel de 3 euros por articulo con ejemplos de prendas, y las barras de las
cadenas de Inditex. Se comparan COMPRADORES, no ventas (las ventas en Espana no estan confirmadas).
La version anterior («feed», rechazada) esta en vox/flujo/viejos/shein_libre.py.

    python shein.py      -> vox/shein.spec.json
"""
from planos import *

MARCA = {"nombre": "SHEIN", "color": "#111111", "claro": "#FFF0F6", "oscuro": "#111111", "acento": "#FF6FB0"}
G = Guion("shein", MARCA, medios=["parallax2/proyecto/stock_loteria", "parallax2/proyecto/stock_aeropuerto",
                                  "parallax2/proyecto/stock_farmacia", "parallax2/proyecto/stock_gimnasio",
                                  "parallax2/proyecto/stock_aerolinea", "parallax2/proyecto/stock_bar",
                                  "parallax2/proyecto/stock_estanco", "parallax2/proyecto/stock_gasolinera",
                                  "parallax2/proyecto/stock_mercadona", "parallax2/proyecto/stock_hotel"],
          estilo=dict(nombre="vox_jh_shein", cortes=["corte"], grano=0.06, vineta=0.2))
G.relevo = False
G.paleta = dict(papel="#EFE6E4", rojo="#B23A48", azul="#3B3355", ama="#F6D365", texto="#6A5A5E")
P = por_parrafos(G, "SHEIN")
LZ = G.lienzo

# clips revisados a ojo (fotograma a 1 s y al 60 %)
CALLEC = "busy_shopping_street_90"                   # piernas y bolsas en una calle comercial
TIENDA = "clothes_shop_assistant_customer_d0"        # tienda de ropa con dependienta
MOVIL = "woman_smiling_phone_hand_106"               # movil sobre fondo azul
ONLINE = "online_shopping_phone_hands_parcel_62"
CAJAS = "warehouse_shelves_boxes_stacked_18"
CINTA = "machine_rollers_boxes_factory_40"           # caja en una cinta de rodillos
REPARTO = "courier_delivering_parcel_shop_22"        # mensajero con caja en la puerta
FURGO = "delivery_truck_unloading_boxes_32"
ESCANEO = "employee_handling_package_8"
PUERTO = "truck_container_port_crane_logistics_120"
NOCHE = "shipping_containers_logistics_70"           # ciudad portuaria de noche desde el aire (sin rotular el lugar)
BRUSELAS = "brussels_european_commission_building_35"
MAZO = "court_gavel_justice_31"
SELLO = "stamp_official_document_approval_42"
CUENTAS = "hands_laptop_papers_calculator_charts_144"
CONTROL = "airport_security_checkpoint_scanner_23"
BOLSA = "stock_exchange_trading_floor_screens_31"
CALLE = "spanish_town_street_shops_38"
REBAJAS = "sale_discount_sign_shop_68"               # cartel «SALE 50 %» escrito a mano
ATARDECER = "container_port_cargo_cranes_aerial_9"   # (mal etiquetado) ciudad al atardecer

GRIS = "#CBBFBC"
PRENDAS = ["g_camisa", "g_camiseta", "g_jersey", "g_maniqui", "g_camisa", "g_jersey"]


def abre(de, pasos, clip, rotulo=None, sub=None, extra=(), fuente=None, clips=()):
    """Metraje a sangre sin oscurecer + rotulo de lugar/idea abajo a la izquierda (Johnny Harris)."""
    it = []
    if rotulo:
        it += [L_rotulo(rotulo, 120, 900, a="i", tam=76, color="blanco", fijo=True, sombra=True, dt=8),
               L_traza([[122, 952], [122 + min(1500, 30 * len(rotulo)), 952]], color="ama", w=5, dt=16, dur=14, fijo=True)]
    if sub:
        it.append(L_texto(sub, 124, 994, a="i", color="blanco", fijo=True, sombra=True, dt=20))
    LZ(de, pasos, it + list(extra), fondo="clip", clips=[clip, *clips], fuente=fuente)


def capitulo(de, n, titulo, sub, clip, pasos=None, fuente=None, extra=(), tam=124):
    pasos = pasos or [de if isinstance(de, tuple) else (de, 0)]
    LZ(de, pasos, list(extra) + [
        L_pildora("Parte %d" % n, 120, 690, a="i", color="ama", tinta="tinta", tam=40, fijo=True, dt=4),
        L_titulo(titulo, 116, 820, a="i", tam=tam, color="blanco", sombra=True, fijo=True, dt=8, marca=0, dtMarca=30),
        L_texto(sub, 124, 940, a="i", color="blanco", sombra=True, fijo=True, dt=22)],
       fondo="clip", clips=[clip], fuente=fuente)


def pil(t, x, y, color="azul", **k):
    if color == "ama":
        k.setdefault("tinta", "tinta")
    return L_pildora(t, x, y, color=color, **k)


def pantalla(x, y, w):
    """Pantalla de g_portatil (1148x767; gris claro en x 124..1024, y 52..599) para un portatil de ancho w con base y."""
    h = w * 767 / 1148
    l, t = x - w / 2, y - h
    return l + 0.11 * w, t + 0.07 * h, l + 0.89 * w, t + 0.78 * h


def escaparate(x, y, w, p=0, dt=0, n=6, sale=None):
    """Portatil con una rejilla 3x2 de prendas (capas reales) dentro de la pantalla."""
    x0, y0, x1, y1 = pantalla(x, y, w)
    cw, ch = (x1 - x0) / 3, (y1 - y0) / 2
    out = [L_foto("g_portatil", x, y, w, p=p, dt=dt, sale=sale)]
    for j in range(n):
        c, r = j % 3, j // 3
        out.append(L_foto(PRENDAS[j], x0 + cw * (c + 0.5), y0 + ch * (r + 1) - 8, ch * 0.62, p=p, dt=dt + 8 + 4 * j, sale=sale))
    return out


def columna(x, base, alto, ancho=200, p=0, dt=0, color="rojo", op=None, sale=None):
    k = dict(op=op) if op else {}
    return L_mancha([[x - ancho / 2, base - alto], [x + ancho / 2, base - alto], [x + ancho / 2, base], [x - ancho / 2, base]],
                    p=p, dt=dt, color=color, sale=sale, **k)


def raya(x0, x1, y, p, dt=0, w=7):
    return L_traza([[x0, y], [x1, y]], p=p, dt=dt, w=w, color="rojo", dur=12)


def tacha(x, y, p, dt=0, r=26):
    return [L_traza([[x - r, y - r], [x + r, y + r]], p=p, dt=dt, w=8, color="rojo", dur=8),
            L_traza([[x + r, y - r], [x - r, y + r]], p=p, dt=dt + 6, w=8, color="rojo", dur=8)]


def bien(x, y, p, dt=0):
    return L_traza([[x - 22, y], [x - 6, y + 18], [x + 26, y - 20]], p=p, dt=dt, w=8, color="azul", dur=10)


# ============================================================ 0-4 · gancho
abre(0, [(0, 0), (0, "Por primera vez")], CALLEC, "España, 2023", "Más gente compra ropa en una tienda que no tiene tiendas", extra=[
    pil("…que en Pull&Bear", 124, 790, a="i", p=1, color="rojo", tam=44, fijo=True)],
    fuente="Kantar vía Modaes, 23-01-2024")

LZ(1, [(1, 0), (1, "En Púl and Bér, cuatro"), (1, "Un año después"), (1, "Y Shéin subía")], [
    L_rotulo("Compradores de moda en España", 960, 140, tam=60),
    escaparate(520, 560, 520, dt=4),
    L_rotulo("Shein", 520, 620, tam=56, color="rojo", dt=10),
    L_archivo(1400, 360, w=520, c=0, p=1),
    L_rotulo("Pull&Bear", 1400, 620, p=1, tam=56, color="azul"),
    L_texto("2023 · según el panel de Kantar", 960, 700, dt=14),
    L_barra(300, 790, 521, dt=10, color="rojo", h=70, dur=30), L_rotulo("5,21 M", 300 + 521 + 90, 790, dt=36, tam=50, color="rojo"),
    L_barra(1060, 790, 420, p=1, dt=6, color="azul", h=70, dur=30), L_rotulo("4,20 M", 1060 + 420 + 90, 790, p=1, dt=30, tam=50, color="azul"),
    L_texto("2024", 960, 900, p=2, color="tinta"),
    pil("Pull&Bear: fuera del top 10", 1400, 960, p=2, dt=6, color="azul", tam=38),
    L_barra(300, 960, 585, p=3, color="rojo", h=70, dur=30), L_rotulo("5,85 M", 300 + 585 + 90, 960, p=3, dt=26, tam=50, color="rojo")],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=960, y=620, z=1.0, dur=30)],
   clips=[TIENDA], fuente="Kantar vía Modaes, 23-01-2024 · Kantar vía Modaes, 20-02-2025")

LZ(2, [(2, 0), (2, "Púl and Bér vendió"), (2, "Y en el primer semestre")], [
    L_titulo("Pero esto no es la historia de *un hundimiento*", 960, 160, tam=66, marca=0, dtMarca=40),
    L_foto("g_perchero", 470, 980, 560, dt=6),
    L_rotulo("Pull&Bear · 2025", 1300, 330, p=1, tam=52, color="azul"),
    L_cifra("2.546 M€", 1300, 480, p=1, tam=130, color="tinta", dt=4),
    L_texto("en ventas", 1300, 580, p=1, dt=10),
    pil("+3 %", 1300, 660, p=1, dt=16, color="azul", tam=44),
    L_rotulo("1.er semestre de 2026", 1300, 800, p=2, tam=48, color="texto"),
    pil("Casi +9 %", 1300, 880, p=2, dt=8, color="rojo", tam=48)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=1000, y=580, z=1.0, dur=24)],
   fuente="FashionUnited, 17-03-2026 · Modaes")

LZ(3, [(3, 0), (3, "Y una web china"), (3, "¿Cómo encajan")], [
    L_foto("g_perchero", 480, 820, 440, dt=4),
    L_texto("una cadena que sigue creciendo", 480, 880, dt=10, color="tinta"),
    escaparate(1440, 700, 520, p=1),
    L_texto("una web china que llega a más españoles", 1440, 880, p=1, dt=10, color="tinta"),
    L_titulo("¿Cómo encajan *las dos cosas*?", 960, 200, p=2, tam=84, marca=2, dtMarca=14)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=2, x=960, y=520, z=1.0, dur=20)])

LZ(4, [(4, 0), (4, "viajar a un barrio"), (4, "y acabar en una aduana")], [
    L_rotulo("El viaje", 960, 170, tam=60, color="texto"),
    L_foto("g_perchero", 360, 450, 240, dt=2),
    L_punto(360, 500, dt=4, color="azul", pulso=False), pil("La familia Inditex", 360, 600, dt=8, color="azul", tam=40),
    L_flecha([[420, 500], [860, 500]], p=1, w=5, color="tinta"),
    L_foto("g_jersey", 960, 450, 170, p=1, dt=8),
    L_punto(960, 500, p=1, dt=14, color="rojo", pulso=False), pil("Un barrio de Cantón", 960, 600, p=1, dt=18, color="rojo", tam=40),
    L_nota("«la Coruña de China»", 960, 690, p=1, dt=30, tam=48),
    L_flecha([[1020, 500], [1460, 500]], p=2, w=5, color="tinta"),
    L_punto(1560, 500, p=2, dt=14, color="tinta", pulso=False), pil("Una aduana: 3 €", 1560, 600, p=2, dt=18, color="ama", tam=40),
    L_foto("g_paquete", 1560, 420, 220, p=2, dt=22)],
   cam=[dict(x=760, y=520, z=1.05), dict(p=2, x=1060, y=520, z=1.0, dur=30)])

# ============================================================ parte 1: la tienda de toda la vida
capitulo(5, 1, "La tienda *de toda la vida*", "Pull&Bear, una de las cadenas de Inditex", TIENDA)

LZ(6, [(6, 0), (6, "y ganó seis mil"), (6, "En España, sus ventas"), (6, "Y en el primer semestre")], [
    L_rotulo("Grupo Inditex · 2025", 520, 170, tam=56, color="azul"),
    L_cifra("39.864 M€", 520, 330, tam=120, color="tinta", fija=True, dt=4), L_texto("en ventas", 520, 420, dt=10),
    L_cifra("6.220 M€", 520, 560, p=1, tam=120, color="rojo", fija=True), L_texto("de beneficio", 520, 650, p=1, dt=6),
    L_archivo(1380, 380, w=600, c=0, dt=8),
    pil("En España: más de +8 %", 1380, 640, p=2, color="azul", tam=40),
    L_rotulo("1.er semestre de 2026", 1380, 780, p=3, tam=46, color="texto"),
    L_cifra("2.980 M€", 1380, 880, p=3, dt=6, tam=100, color="rojo", fija=True),
    L_nota("su mayor beneficio en un semestre", 1380, 980, p=3, dt=20, tam=46)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=2, x=980, y=600, z=1.0, dur=26)],
   clips=[CALLEC], fuente="FashionUnited, 17-03-2026 · Vozpópuli")

BX = 620
LZ(7, [(7, 0), (7, "Bérshca vendió"), (7, "Stradivarius, tres mil"), (7, "Óisho creció"), (8, 0), (8, "Junto a Zara")], [
    L_rotulo("Cuánto crecieron sus ventas en 2025", 900, 150, tam=56),
    L_barra(BX, 300, 12.2 * 50, p=1, color="azul", h=70, etiqueta="Bershka", valor="+12,2 %", tamE=40, tamV=50),
    L_texto("ventas: 3.286 M€", 1680, 300, p=1, dt=20, color="tinta"),
    L_barra(BX, 420, 12.7 * 50, p=2, color="azul", h=70, etiqueta="Stradivarius", valor="+12,7 %", tamE=40, tamV=50),
    L_texto("ventas: 3.002 M€", 1680, 420, p=2, dt=20, color="tinta"),
    L_barra(BX, 540, 15.5 * 50, p=3, color="azul", h=70, etiqueta="Oysho", valor="+15,5 %", tamE=40, tamV=50),
    L_barra(BX, 660, 3.1 * 50, p=4, color="rojo", h=70, etiqueta="Pull&Bear", valor="+3,1 %", tamE=40, tamV=50, colorE="rojo"),
    L_barra(BX, 780, 1.0 * 50, p=5, color="texto", h=70, etiqueta="Zara", valor="+1 %", tamE=40, tamV=50),
    L_circulo(BX - 120, 660, 170, 60, p=5, dt=10),
    L_nota("las que menos crecieron", 1100, 900, p=5, dt=20, tam=52),
    L_foto("g_perchero", 1660, 1020, 280, dt=6)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=4, x=960, y=560, z=1.0, dur=26)],
   fuente="FashionUnited, 17-03-2026")

LZ(9, [(9, 0), (9, "Treinta y seis millones"), (10, 0)], [
    L_rotulo("Pull&Bear · beneficio antes de impuestos, 2025", 960, 150, tam=52),
    L_cifra("422 M€", 560, 380, tam=150, color="tinta", fija=True, dt=4),
    pil("−7,9 %", 560, 520, dt=14, color="rojo", tam=48),
    pil("La única cadena del grupo que baja", 560, 620, dt=20, color="azul", tam=36),
    L_cifra("−36 M€", 1340, 380, p=1, tam=120, color="rojo", fija=True),
    L_texto("frente al año anterior", 1340, 480, p=1, dt=8),
    L_foto("g_persiana", 1340, 1000, 300, p=2, dt=4),
    L_rotulo("791 tiendas · 9 menos", 760, 860, p=2, dt=6, tam=56, color="rojo")],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=1000, y=600, z=1.0, dur=24)],
   fuente="FashionUnited, 17-03-2026 · Forbes · The Objective")

LZ(11, [(11, 0), (11, "Se queda atrás. Y"), (11, "Bérshca y Stradivarius")], [
    L_titulo("Pull&Bear no se muere. *Se queda atrás*", 960, 180, tam=76, marca=1, dtMarca=6),
    L_texto("frente a hermanas que buscan al mismo cliente joven", 960, 290, p=1, dt=14),
    L_archivo(560, 640, w=640, c=0, dt=6),
    L_rotulo("Bershka y Stradivarius", 1380, 500, p=2, tam=50, color="azul"),
    L_cifra("× 4", 1380, 660, p=2, dt=8, tam=170, color="rojo", fija=True),
    L_texto("crecieron cuatro veces más rápido", 1380, 790, p=2, dt=14)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=2, x=990, y=540, z=1.0, dur=24)],
   clips=[CALLEC], fuente="FashionUnited, 17-03-2026")

abre(12, [(12, 0), (12, "Una que no cierra")], MOVIL, "Otra tienda en el bolsillo", extra=[
    L_texto("una que no cierra nunca", 124, 994, a="i", color="blanco", fijo=True, sombra=True, p=1)])

# ============================================================ parte 2: la tienda que no tiene tiendas
capitulo(13, 2, "Una tienda *sin tiendas*", "Shein: nace en China en 2012 · sede en Singapur desde 2021", ONLINE)

T14 = pantalla(620, 800, 760)
LZ(14, [(14, 0), (14, "cuatro mil setecientos diseños"), (14, "Unos ciento noventa"), (14, "Por nuestra cuenta")], [
    L_texto("según el borrador del folleto de salida a bolsa · 1.er trimestre de 2026", 960, 120),
    escaparate(620, 800, 760, dt=4),
    L_cifra("4.700", 1450, 370, p=1, tam=170, color="rojo"),
    L_texto("diseños nuevos al día, de media", 1450, 480, p=1, dt=10),
    L_cifra("≈ 196", 1450, 640, p=2, tam=110, color="azul"), L_texto("por hora", 1450, 730, p=2, dt=8),
    L_foto("g_reloj", 1300, 900, 110, p=3),
    L_cifra("≈ 26", 1480, 850, p=3, dt=6, tam=90, color="rojo", fija=True),
    L_nota("en los 8 minutos de este vídeo (cuenta nuestra)", 1420, 975, p=3, dt=16, tam=42)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=3, x=1000, y=600, z=1.0, dur=24)],
   fuente="Modaes (borrador del folleto) · cuenta nuestra")

LZ(15, [(15, 0), (15, "Con un método")], [
    L_titulo("¿Cómo, sin llenar almacenes de ropa *que nadie quiere*?", 960, 170, tam=66, marca=0, dtMarca=40),
    L_archivo(620, 590, w=720, c=0, dt=6),
    pil("Probar y repetir", 1400, 560, p=1, color="rojo", tam=60),
    L_texto("como lo llaman en el sector", 1400, 660, p=1, dt=10)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=1, x=990, y=540, z=1.0, dur=20)],
   clips=[CAJAS], fuente="Sacra · Yicai")

LZ(16, [(16, 0), (16, "Las pone a la venta"), (16, "Mira qué se vende"), (16, "Y solo lo que funciona")], [
    [L_foto("g_jersey", 250 + 80 * j, 540, 120, dt=4 + 4 * j) for j in range(3)],
    L_texto("tirada pequeña", 330, 600, dt=14),
    L_flecha([[470, 460], [640, 460]], p=1, w=5, color="tinta"),
    escaparate(860, 560, 360, p=1, dt=4),
    L_texto("a la venta", 860, 600, p=1, dt=14),
    L_flecha([[1070, 460], [1240, 460]], p=2, w=5, color="tinta"),
    pil("¿Se vende?", 1360, 460, p=2, dt=6, color="ama", tam=44),
    bien(1360, 560, p=2, dt=20),
    L_flecha([[1360, 620], [1360, 700]], p=3, w=5, color="tinta"),
    [L_foto("g_jersey", 1010 + 100 * c, 800 + 110 * r, 110, p=3, dt=6 + 3 * (c + 5 * r)) for r in range(2) for c in range(7)],
    L_rotulo("Repetir, ya en grandes cantidades", 1300, 1000, p=3, dt=20, tam=48, color="rojo")],
   cam=[dict(x=900, y=500, z=1.0), dict(p=3, x=1080, y=640, z=1.0, dur=26)],
   fuente="Sacra · Yicai")

LZ(17, [(17, 0), (17, "fabricar poco"), (17, "Solo que llevada")], [
    L_rotulo("¿Te suena?", 960, 150, tam=60, color="texto"),
    L_traza([[1080, 230], [1080, 900]], w=3, color="tinta", dur=20),
    pil("Zara", 560, 280, color="azul", tam=48),
    L_foto("g_maniqui", 380, 860, 170, dt=6),
    L_texto("fabricar poco", 560, 480, p=1, a="i", color="tinta"), L_texto("mirar qué pide la gente", 560, 540, p=1, dt=6, a="i", color="tinta"),
    L_texto("reponer rápido", 560, 600, p=1, dt=12, a="i", color="tinta"),
    pil("Shein", 1500, 280, p=2, color="rojo", tam=48),
    L_titulo("La misma idea, *llevada al extremo*", 1500, 520, p=2, dt=6, tam=60, ancho=700, marca=2, dtMarca=24),
    L_texto("4.700 diseños nuevos al día", 1500, 700, p=2, dt=20, color="rojo")],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=1000, y=540, z=1.0, dur=22)])

# esquema de proveedores alrededor del centro de suministro (posiciones ilustrativas)
import math
PROV = [(900 + math.cos(k * 2.399) * (90 + 12 * (k % 23)), 560 + math.sin(k * 2.399) * (70 + 9 * (k % 23))) for k in range(46)]
LZ(18, [(18, 0), (18, "Según un boletín"), (18, "Ese mismo análisis")], [
    L_rotulo("Panyu, un distrito de Cantón", 900, 150, tam=60),
    L_texto("desde 2015, centro de suministro de Shein", 900, 230, dt=8),
    L_punto(900, 560, dt=6, r=26, color="rojo"),
    [L_punto(x, y, p=1, dt=2 + k, r=8, color="azul", pulso=False) for k, (x, y) in enumerate(PROV)],
    L_texto("300–400 proveedores principales a su alrededor", 900, 900, p=1, dt=20, color="tinta"),
    L_texto("esquema", 1180, 340, p=1, dt=30),
    L_nota("«la Coruña de China»", 1560, 700, p=2, tam=70),
    L_archivo(1560, 430, w=480, c=0, dt=10)],
   cam=[dict(x=900, y=540, z=1.04), dict(p=2, x=1000, y=560, z=1.0, dur=24)],
   clips=[CINTA], fuente="Chinesellers (boletín sobre comercio chino)")

LZ(19, [(19, 0), (19, "Las cifras van"), (19, "Y ninguno es")], [
    L_rotulo("Proveedores de Shein", 960, 160, tam=58),
    L_cifra("5.000–7.500", 960, 360, p=1, tam=150, color="azul", fija=True),
    L_texto("según el año · según la prensa del sector", 960, 470, p=1, dt=10),
    L_mancha([[360, 640], [1560, 640], [1560, 740], [360, 740]], p=2, color=GRIS),
    L_barra(360, 690, 72, p=2, dt=6, color="rojo", h=100, dur=16),
    L_rotulo("6 %", 360 + 72 + 70, 690, p=2, dt=16, tam=60, color="rojo"),
    L_texto("el mayor de todos, sobre el total de sus compras", 960, 800, p=2, dt=20, color="tinta"),
    L_nota("ninguno es imprescindible", 960, 920, p=2, dt=34, tam=56),
    L_archivo(1600, 300, w=360, c=0, dt=8)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=960, y=600, z=1.0, dur=24)],
   clips=[ESCANEO], fuente="Modaes")

CIUD = [(-3.7, 40.42), (2.17, 41.39), (-0.38, 39.47), (-5.98, 37.39), (-2.93, 43.26), (-0.88, 41.65), (-4.42, 36.72),
        (-8.41, 43.36), (-4.72, 41.65), (-1.13, 37.99), (-6.97, 38.88), (-3.6, 37.18), (-5.66, 43.54), (-1.98, 43.32)]
LZ(20, [(20, 0), (20, "más del noventa"), (20, "En Europa tiene"), (20, "Pero casi todo viaja"), (21, 0)], [
    L_rotulo("Según su folleto", 2400, 170, tam=50, color="texto", sale=3),
    L_foto("g_nave", 2400, 480, 640, dt=6, sale=3),
    L_cifra("> 90 %", 2400, 620, p=1, tam=130, color="rojo", sale=3),
    L_texto("de lo que ingresó en 2025: productos en almacenes de China", 2400, 720, p=1, dt=10, sale=3),
    pil("En Europa: 18 almacenes", 2400, 820, p=2, color="azul", tam=40, sale=3),
    L_mapa_espana(p=3),
    L_flecha([[2050, 300], [1700, 380], [1380, 420]], p=3, dt=10, w=6, color="rojo", dur=30),
    L_texto("desde China,", 1790, 250, p=3, dt=20, color="rojo"),
    L_texto("paquete a paquete", 1790, 290, p=3, dt=22, color="rojo"),
    [L_punto(*geo(*c), p=3, dt=36 + 3 * j, r=12, color="rojo", pulso=False) for j, c in enumerate(CIUD)],
    L_texto("puntos ilustrativos", 1180, 1110, a="i", p=3, dt=40),
    L_foto("g_paquete", 1650, 1000, 260, p=4)],
   cam=[dict(x=2400, y=520, z=1.0), dict(p=3, x=1000, y=580, z=0.92, dur=36)],
   fuente="Euronews, 24-08-2026 (folleto)")

LZ(22, [(22, 0), (22, "venía de Shéin"), (22, "El veinticuatro coma"), (22, "Ámazon, el cuarenta")], [
    L_rotulo("El último paquete que recibiste", 960, 150, tam=58),
    L_texto("compradores por internet en España · 2.º semestre de 2025", 960, 230, dt=8),
    L_archivo(1500, 440, w=520, c=0, dt=6),
    pil("Shein · Temu · AliExpress · Miravia", 600, 420, p=1, color="rojo", tam=40),
    L_mancha([[200, 620], [1720, 620], [1720, 740], [200, 740]], p=2, color=GRIS),
    L_barra(200, 680, 1520 * 0.247, p=2, dt=4, color="rojo", h=120, dur=24),
    L_rotulo("24,7 %", 200 + 1520 * 0.247 / 2, 680, p=2, dt=24, tam=54, color="blanco"),
    L_barra(200 + 1520 * 0.247, 680, 1520 * 0.478, p=3, color="azul", h=120, dur=24),
    L_rotulo("Amazon · 47,8 %", 200 + 1520 * (0.247 + 0.478 / 2), 680, p=3, dt=22, tam=54, color="blanco"),
    L_texto("el resto", 200 + 1520 * 0.86, 680, p=3, dt=26, color="tinta"),
    L_nota("casi uno de cada cuatro", 580, 840, p=2, dt=30, tam=56)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=960, y=560, z=1.0, dur=24)],
   clips=[REPARTO], fuente="CNMC, Panel de Hogares, 05-06-2026")

LZ(23, [(23, 0), (23, "Un ciento cuarenta"), (23, "Y por primera vez")], [
    L_rotulo("Paquetes enviados en España", 700, 150, tam=56),
    L_traza([[260, 880], [1100, 880]], w=3, color="tinta", dur=16),
    columna(450, 876, 238, 220, dt=4, color=GRIS), L_rotulo("2019", 450, 930, tam=42, color="texto", dt=4),
    columna(860, 876, 590, 220, dt=12, color="rojo"), L_rotulo("2025", 860, 930, tam=42, dt=12),
    L_cifra("1.335 M", 860, 240, dt=18, tam=80, color="rojo"),
    pil("+148 %", 600, 520, p=1, color="azul", tam=44),
    L_foto("g_paquete", 1500, 620, 420, dt=10),
    L_titulo("Por primera vez, más paquetes *que cartas*", 1500, 800, p=2, tam=56, ancho=700, marca=2, dtMarca=20)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=1000, y=560, z=1.0, dur=24)],
   fuente="CNMC, informe postal 2025 (05-08-2026)")

# ============================================================ parte 3: cuando el cliente descubre Shein
capitulo(24, 3, "Cuando el cliente *descubre Shein*", "¿Qué le pasa a la tienda?", ONLINE, tam=104)

LZ((24, "Un estudio"), [(24, "Un estudio"), (24, "Su conclusión"), (24, "Tanto en internet")], [
    L_rotulo("Escuela de negocios IESE", 600, 160, tam=54, color="azul"),
    L_cifra("5,76 M", 400, 340, tam=100, color="tinta", fija=True, dt=4), L_texto("compras analizadas", 400, 420, dt=10),
    L_cifra("237.000", 900, 340, tam=100, color="tinta", fija=True, dt=10), L_texto("usuarios de la app Fintonic", 900, 420, dt=16),
    L_archivo(1520, 330, w=480, c=0, dt=8),
    L_recorte("Cuando alguien empieza a comprar en Shein, *reduce lo que compra en otras marcas*", 900, 700, p=1, w=1150, tam=56,
              marca=1, dtMarca=50, rot=-1.0, cabecera="Problemas Millonarios · Hemeroteca", fecha="15-12-2022",
              fuente="IESE Insight, 15-12-2022", lineas=2),
    pil("En internet y en tienda", 1520, 940, p=2, color="rojo", tam=40)],
   cam=[dict(x=960, y=440, z=1.0), dict(p=1, x=960, y=560, z=1.0, dur=26)],
   clips=[ESCANEO], fuente="IESE Insight, 15-12-2022")

LZ(25, [(25, 0), (25, "Pero describe"), (25, "En dos mil veinticuatro")], [
    L_nota("el estudio no habla de Pull&Bear ni da porcentajes", 960, 170, tam=56),
    L_texto("pero describe lo mismo que muestran los datos de Kantar", 960, 280, p=1),
    escaparate(560, 900, 600, dt=6),
    L_cifra("14,3 M", 1380, 560, p=2, dt=6, tam=150, color="rojo"),
    L_texto("compradores de moda en tiendas", 1380, 670, p=2, dt=12),
    L_texto("que solo venden por internet", 1380, 710, p=2, dt=14),
    L_texto("España, 2024", 1380, 770, p=2, dt=18, color="tinta")],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=980, y=560, z=1.0, dur=24)],
   fuente="Modaes")

# ============================================================ parte 4: el dinero
capitulo(26, 4, "El *dinero*", "Según su folleto de salida a bolsa", CUENTAS, pasos=[(26, 0), (26, "Según su folleto")],
         extra=[pil("Ingresos de 2025: ≈ 36.000 M€", 124, 400, a="i", p=1, dt=30, color="ama", tam=44, fijo=True)],
         fuente="folleto vía elDiario.es, 06-08-2026 · Euronews")

LZ((26, "Un ocho por ciento"), [(26, "Un ocho por ciento"), (26, "Europa y el Reino Unido")], [
    L_rotulo("Shein · 2025", 520, 170, tam=56, color="rojo"),
    L_cifra("≈ 36.000 M€", 520, 330, tam=120, color="tinta", fija=True, dt=2),
    L_texto("de ingresos en el mundo", 520, 420, dt=6),
    pil("+8 %", 520, 510, dt=12, color="azul", tam=44),
    L_mancha([[300, 700], [1620, 700], [1620, 800], [300, 800]], p=1, color=GRIS),
    L_barra(300, 750, 1320 * 0.354, p=1, dt=4, color="rojo", h=100, dur=24),
    L_texto("Europa y Reino Unido: su mayor región", 300, 650, a="i", p=1, dt=8, color="tinta"),
    L_rotulo("≈ 12.700 M€", 300 + 1320 * 0.354 / 2, 750, p=1, dt=24, tam=44, color="blanco"),
    L_nota("más de un tercio del total ", 1000, 880, p=1, dt=12, tam=52),
    L_archivo(1400, 360, w=520, c=0, dt=8)],
   cam=[dict(x=960, y=440, z=1.0), dict(p=1, x=960, y=560, z=1.0, dur=24)],
   clips=[BOLSA], fuente="folleto vía elDiario.es, 06-08-2026 · Euronews")

LZ(27, [(27, 0), (27, "al uno coma nueve"), (27, "Índitex tiene")], [
    L_rotulo("Cuota del mercado mundial de la moda", 960, 150, tam=56),
    L_texto("según Euromonitor, citado por la prensa", 960, 230, dt=8),
    L_traza([[300, 880], [1560, 880]], w=3, color="tinta", dur=16),
    columna(500, 876, 0.5 * 180, 200, dt=6, color=GRIS), L_rotulo("0,5 %", 500, 740, dt=10, tam=56, color="texto"),
    L_texto("Shein · 2021", 500, 930, dt=6),
    columna(900, 876, 1.9 * 180, 200, p=1, color="rojo"), L_rotulo("1,9 %", 900, 490, p=1, dt=10, tam=64, color="rojo"),
    L_texto("Shein · 2025", 900, 930, p=1),
    columna(1300, 876, 2.5 * 180, 200, p=2, color="azul"), L_rotulo("2,5 %", 1300, 380, p=2, dt=10, tam=64, color="azul"),
    L_texto("Inditex", 1300, 930, p=2),
    L_foto("g_globo", 1700, 900, 260, dt=10)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=1000, y=540, z=1.0, dur=24)],
   fuente="Euromonitor vía elEconomista")

LZ(28, [(28, 0), (28, "Shéin vende cada vez más"), (28, "Su beneficio de dos mil"), (28, "Un treinta y ocho")], [
    L_rotulo("La paradoja", 960, 150, tam=60, color="texto"),
    L_titulo("Vende cada vez más. *Gana cada vez menos*", 960, 270, p=1, tam=76, marca=1, dtMarca=30),
    L_traza([[300, 900], [1200, 900]], p=2, w=3, color="tinta", dur=16),
    columna(500, 896, 290, 220, p=2, dt=4, color=GRIS), L_cifra("≈ 2.900 M€", 500, 560, p=2, dt=8, tam=64, color="texto", fija=True),
    L_texto("beneficio 2024", 500, 950, p=2, dt=6),
    columna(1000, 896, 177, 220, p=2, dt=12, color="rojo"), L_cifra("≈ 1.775 M€", 1000, 670, p=2, dt=16, tam=64, color="rojo", fija=True),
    L_texto("beneficio 2025", 1000, 950, p=2, dt=14),
    pil("−38 %", 1450, 620, p=3, color="rojo", tam=60),
    L_foto("g_monedas", 1650, 1000, 150, p=2, dt=20)],
   cam=[dict(x=960, y=440, z=1.0), dict(p=2, x=960, y=560, z=1.0, dur=24)],
   fuente="folleto vía prensa · Euronews")

LZ(29, [(29, 0), (29, "Un año antes"), (29, "Según eldiario"), (29, "En Estados Unidos")], [
    L_rotulo("1.er trimestre de 2026", 520, 170, tam=56, color="texto"),
    L_cifra("≈ −85 M€", 520, 340, tam=130, color="rojo", fija=True, dt=4),
    L_texto("de pérdidas", 520, 440, dt=10),
    L_texto("un año antes, en el mismo trimestre,", 520, 520, p=1, color="tinta"),
    L_texto("había ganado dinero", 520, 560, p=1, dt=4, color="tinta"),
    L_archivo(1420, 320, w=520, c=0, dt=8),
    pil("Según Shein: un ajuste contable de ≈ 280 M€", 1000, 720, p=2, color="azul", tam=40),
    L_rotulo("Estados Unidos, ese trimestre", 1000, 850, p=3, tam=46, color="texto"),
    pil("Ventas −40 %", 1000, 940, p=3, dt=8, color="rojo", tam=50)],
   cam=[dict(x=960, y=440, z=1.0), dict(p=2, x=980, y=600, z=1.0, dur=26)],
   clips=[CUENTAS], fuente="SCMP · Euronews · elDiario.es")

# ============================================================ parte 5: la bolsa
capitulo(30, 5, "La *bolsa*", "Primero lo intentó en Nueva York y en Londres", BOLSA,
         pasos=[(30, 0), (30, "Shéin quiso salir"), (30, "Luego lo intentó")],
         extra=[pil("Nueva York: no pudo", 124, 300, a="i", p=1, dt=20, color="rojo", tam=44, fijo=True),
                pil("Londres: tampoco", 124, 400, a="i", p=2, dt=20, color="rojo", tam=44, fijo=True)],
         fuente="Euronews · Bloomberg Línea")

LZ(31, [(31, 0), (31, "Acabó en Hong Kong")], [
    L_punto(360, 480, color="azul", pulso=False), L_rotulo("Nueva York", 360, 380, tam=56, dt=2),
    tacha(360, 560, 0, dt=6),
    L_flecha([[440, 480], [860, 480]], dt=8, w=5, color="tinta"),
    L_punto(960, 480, dt=14, color="azul", pulso=False), L_rotulo("Londres", 960, 380, dt=14, tam=56),
    tacha(960, 560, 0, dt=20),
    L_texto("en los dos casos, por las dudas de los reguladores", 660, 690, dt=30, color="tinta"),
    L_texto("sobre su cadena de suministro en China", 660, 735, dt=34, color="tinta"),
    L_flecha([[1040, 480], [1460, 480]], p=1, w=5, color="tinta"),
    L_punto(1560, 480, p=1, dt=10, color="rojo"), L_rotulo("Hong Kong", 1560, 380, p=1, dt=12, tam=56, color="rojo"),
    bien(1560, 560, 1, dt=24),
    L_archivo(1560, 830, w=440, c=0, p=1, dt=10)],
   cam=[dict(x=760, y=540, z=1.04), dict(p=1, x=1000, y=580, z=1.0, dur=26)],
   clips=[SELLO], fuente="Euronews · Bloomberg Línea")

abre(32, [(32, 0), (32, "El uno de septiembre"), (32, "Captó unos"), (32, "Llegó a caer")], NOCHE, "Salida a bolsa · 1-9-2026", extra=[
    pil("2022: llegó a valer ≈ 86.000 M€", 124, 560, a="i", color="ama", tam=40, fijo=True, dt=10),
    pil("Sale a 5,33 € por acción", 124, 650, a="i", p=1, color="rojo", tam=40, fijo=True),
    pil("Capta ≈ 1.460 M€", 124, 740, a="i", p=2, color="azul", tam=40, fijo=True),
    L_texto("cae hasta un 10 % durante el día y cierra casi plana", 124, 994, a="i", p=3, color="blanco", fijo=True, sombra=True)],
    fuente="Bloomberg Línea · SCMP · Portafolio")

LZ(33, [(33, 0), (33, "Una cuarta parte")], [
    L_rotulo("Lo que vale Shein", 960, 140, tam=58),
    L_traza([[400, 900], [1400, 900]], w=3, color="tinta", dur=16),
    columna(650, 896, 560, 260, dt=4, color=GRIS), L_cifra("≈ 86.000 M€", 650, 290, dt=10, tam=64, color="texto", fija=True),
    L_texto("2022", 650, 950, dt=6),
    columna(1150, 896, 147, 260, dt=14, color="rojo"), L_cifra("≈ 22.600 M€", 1150, 700, dt=20, tam=64, color="rojo", fija=True),
    L_texto("en su estreno, 2026", 1150, 950, dt=16),
    L_nota("una cuarta parte", 1500, 560, p=1, tam=64),
    L_archivo(1650, 330, w=380, c=0, dt=10)],
   cam=[dict(x=960, y=530, z=1.0), dict(p=1, x=1000, y=540, z=1.0, dur=20)],
   clips=[BOLSA], fuente="Bloomberg Línea · SCMP · Portafolio")

# ============================================================ parte 6: la ventaja se cierra
capitulo(34, 6, "Su ventaja *se cierra*", "La frontera de los 150 €", CONTROL)

LZ(35, [(35, 0), (35, "Esa exención")], [
    L_rotulo("Durante años", 960, 140, tam=56, color="texto"),
    L_traza([[960, 220], [960, 940]], w=6, color="tinta", dur=24),
    L_texto("fuera de la UE", 620, 240, dt=10), L_texto("Unión Europea", 1300, 240, dt=10),
    L_foto("g_paquete", 560, 640, 300, dt=8),
    L_flecha([[740, 520], [1180, 520]], dt=20, w=6, color="azul"),
    pil("Menos de 150 €: sin aranceles", 1400, 600, dt=26, color="azul", tam=40),
    L_foto("g_camiseta", 520, 920, 300, p=1),
    pil("Camiseta de 10 €", 520, 960, p=1, dt=8, color="ama", tam=40),
    L_nota("una a una, desde China", 1400, 860, p=1, dt=12, tam=56)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=1, x=960, y=560, z=1.0, dur=24)],
   fuente="Comisión Europea (DG TAXUD · Reglamento (UE) 2026/382)")

LZ(36, [(36, 0), (36, "Y desde el uno de julio")], [
    L_traza([[260, 420], [1660, 420]], w=4, color="tinta", dur=24),
    L_punto(500, 420, dt=8, color="azul"), L_rotulo("13-11-2025", 500, 340, dt=10, tam=52),
    L_texto("los gobiernos de la UE acuerdan", 560, 500, dt=16, color="tinta"),
    L_texto("acabar con la exención", 560, 540, dt=18, color="tinta"),
    L_punto(1420, 420, p=1, color="rojo"), L_rotulo("1-7-2026", 1420, 340, p=1, dt=4, tam=52, color="rojo"),
    L_foto("g_paquete", 1200, 940, 260, p=1, dt=10),
    L_cifra("3 €", 1580, 700, p=1, dt=16, tam=150, color="rojo", fija=True),
    L_texto("de aduana por artículo", 1580, 800, p=1, dt=22, color="tinta"),
    L_archivo(560, 790, w=500, c=0, dt=10)],
   cam=[dict(x=900, y=480, z=1.0), dict(p=1, x=1020, y=580, z=1.0, dur=26)],
   clips=[SELLO], fuente="Comisión Europea (DG TAXUD · Reglamento (UE) 2026/382)")

LZ(37, [(37, 0), (37, "Diez camisetas"), (37, "Una camiseta y unos"), (37, "Y está previsto")], [
    L_rotulo("Se cobra por tipo de producto, no por paquete", 960, 140, tam=54),
    L_traza([[960, 230], [960, 860]], w=3, color="tinta", dur=20, dt=6),
    [L_foto("g_camiseta", 330 + 115 * (j % 5), 470 + 95 * (j // 5), 200, p=1, dt=3 * j) for j in range(10)],
    L_rotulo("10 camisetas", 560, 700, p=1, dt=24, tam=50),
    pil("= 3 €", 560, 800, p=1, dt=30, color="rojo", tam=56),
    L_foto("g_camiseta", 1250, 580, 260, p=2),
    L_rotulo("+", 1400, 500, p=2, dt=6, tam=80, color="texto"),
    L_rotulo("calcetines", 1560, 500, p=2, dt=10, tam=50, color="azul"),
    L_rotulo("1 camiseta + calcetines", 1380, 700, p=2, dt=14, tam=50),
    pil("= 6 €", 1380, 800, p=2, dt=20, color="rojo", tam=56),
    L_nota("previsto hasta 2028", 960, 960, p=3, tam=56)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=3, x=960, y=560, z=1.0, dur=22)],
   fuente="Comisión Europea, Access2Markets")

LZ(38, [(38, 0), (38, "Francia ya cobra"), (38, "Y Estados Unidos")], [
    L_rotulo("Y vienen más", 600, 160, tam=58, color="texto"),
    pil("Bruselas: tasa de gestión de ≈ 2 € por paquete", 600, 330, color="azul", tam=38, dt=6),
    L_nota("cifra todavía provisional ", 600, 420, dt=24, tam=48),
    pil("Francia ya cobra la suya, desde marzo", 600, 580, p=1, color="rojo", tam=38),
    pil("EE. UU. también eliminó su exención", 600, 740, p=2, color="tinta", tam=38),
    L_archivo(1450, 520, w=600, c=0, dt=8)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=960, y=540, z=1.0, dur=22)],
   clips=[FURGO], fuente="Zonos · RTVC · Euronews")

LZ(39, [(39, 0), (39, "Un analista")], [
    L_texto("Shein culpa a la caída de sus beneficios a…", 640, 170),
    pil("Los aranceles", 420, 290, color="rojo", tam=44, dt=8),
    pil("El transporte", 820, 290, color="azul", tam=44, dt=14),
    L_texto("disparado por la guerra de Irán", 820, 370, dt=20),
    L_foto("g_barco", 620, 760, 700, dt=6),
    L_recorte("Los aranceles *erosionan su principal ventaja*", 1420, 620, p=1, w=820, tam=58, marca=1, dtMarca=36,
              rot=-1.2, cabecera="Un analista, en Euronews", fecha="1-9-2026", fuente="Euronews, 01-09-2026", lineas=2)],
   cam=[dict(x=900, y=480, z=1.0), dict(p=1, x=1020, y=560, z=1.0, dur=24)],
   fuente="Euronews · Bloomberg Línea")

# ============================================================ parte 7: no es el unico frente
capitulo(40, 7, "No es *el único frente*", "17-2-2026: la Comisión Europea abre un procedimiento", BRUSELAS,
         fuente="Comisión Europea, 17-02-2026")

LZ((40, "Investiga si"), [(40, "Investiga si"), (40, "el riesgo de un diseño"), (40, "y la transparencia")], [
    L_rotulo("Ley de servicios digitales: qué investiga", 960, 150, tam=56),
    escaparate(1500, 760, 560, dt=4),
    L_punto(260, 360, dt=6, color="rojo", pulso=False), L_texto("si frena la venta de productos ilegales", 300, 360, a="i", dt=8, color="tinta"),
    L_texto("por parte de vendedores externos", 300, 405, a="i", dt=12),
    L_punto(260, 540, p=1, color="rojo", pulso=False), L_texto("el riesgo de un diseño adictivo", 300, 540, a="i", p=1, dt=4, color="tinta"),
    L_punto(260, 720, p=2, color="rojo", pulso=False), L_texto("la transparencia de sus recomendaciones", 300, 720, a="i", p=2, dt=4, color="tinta")],
   cam=[dict(x=960, y=500, z=1.0), dict(p=2, x=960, y=540, z=1.0, dur=24)],
   fuente="Comisión Europea, 17-02-2026")

LZ(41, [(41, 0), (41, "La multa máxima"), (41, "Shéin dice que coopera")], [
    pil("Abrir un procedimiento no prejuzga el resultado", 960, 170, color="azul", tam=44),
    L_foto("g_balanza", 520, 900, 560, dt=6),
    L_rotulo("Multa máxima posible", 1350, 380, p=1, tam=50, color="texto"),
    L_cifra("6 %", 1350, 520, p=1, dt=6, tam=150, color="rojo", fija=True),
    L_texto("de su facturación mundial", 1350, 620, p=1, dt=12),
    pil("Shein dice que coopera", 1350, 760, p=2, color="ama", tam=40),
    pil("A día de hoy, sin resolución", 1350, 860, p=2, dt=10, color="azul", tam=40)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=980, y=560, z=1.0, dur=22)],
   fuente="Comisión Europea · Euronews · Irish Times")

LZ(42, [(42, 0), (42, "Y, según la prensa"), (42, "En España no consta")], [
    L_rotulo("En Francia sí hay multas", 640, 160, tam=58, color="rojo"),
    L_archivo(400, 460, w=480, c=0, dt=6),
    L_cifra("40 M€", 960, 400, tam=110, color="rojo", fija=True, dt=6),
    L_texto("2025 · por falsos descuentos", 960, 490, dt=12),
    L_cifra("> 22 M€", 960, 680, p=1, tam=110, color="rojo", fija=True),
    L_texto("2026 · por el plazo de devolución de 14 días", 960, 770, p=1, dt=8),
    L_nota("Shein ha anunciado que recurrirá", 900, 850, p=1, dt=24, tam=46),
    L_mapa_espana(X0=1240, Y0=320, K=45, p=2),
    pil("España: no consta ninguna sanción", 1560, 930, p=2, dt=10, color="azul", tam=38)],
   cam=[dict(x=900, y=480, z=1.0), dict(p=2, x=1020, y=580, z=1.0, dur=24)],
   clips=[REBAJAS], fuente="FashionUnited, 03-06-2026 · Modaes")

abre(43, [(43, 0)], CINTA, extra=[
    L_titulo("¿Cómo se fabrica *tanta ropa tan rápido*?", 116, 880, a="i", tam=84, ancho=1600, color="blanco", sombra=True,
             fijo=True, dt=6, marca=0, dtMarca=40)])

LZ((43, "En dos mil veinticuatro"), [(43, "En dos mil veinticuatro"), (43, "Describieron semanas"), (44, 0), (44, "Shéin respondió")], [
    L_rotulo("Public Eye · 2024", 960, 150, tam=58, color="azul"),
    L_texto("la ONG suiza entrevistó a 13 trabajadores de 6 talleres proveedores en Cantón", 960, 250, dt=6),
    L_foto("g_reloj", 1800, 940, 150, dt=10),
    L_barra(560, 480, 75 * 13, p=1, color="rojo", h=90, etiqueta="Lo que contaron", valor="≈ 75 h", tamE=34, tamV=56),
    L_texto("a la semana, con un día libre al mes", 560, 560, a="i", p=1, dt=20, color="tinta"),
    L_barra(560, 690, 60 * 13, p=2, color="azul", h=90, etiqueta="Código de Shein", valor="máx. 60 h", tamE=34, tamV=56),
    pil("Shein no reconoce muchas de esas acusaciones", 960, 860, p=3, color="ama", tam=38),
    L_texto("y dice que la muestra era de solo 13 personas", 960, 940, p=3, dt=10, color="tinta")],
   cam=[dict(x=960, y=440, z=1.0), dict(p=1, x=960, y=560, z=1.0, dur=26)],
   fuente="Fortune, 13-05-2024 · BoF")

# ============================================================ parte 8: la respuesta de Inditex
capitulo(45, 8, "¿Y qué hace *Inditex*?", "Sin plan anti Shein para Pull&Bear · Lefties, precios bajos", CALLE)

LZ(46, [(46, 0), (46, "Y gana compradores")], [
    L_rotulo("Lefties", 560, 170, tam=72, color="rojo"),
    L_texto("la cadena de precios bajos de Inditex", 560, 250, dt=8),
    pil("La única que abrió más tiendas de las que cerró en 2025", 760, 380, color="azul", tam=36, dt=12),
    L_barra(400, 600, 503 * 1.6, p=1, color="texto", h=80, etiqueta="2024", valor="5,03 M", tamE=40, tamV=50),
    L_barra(400, 720, 537 * 1.6, p=1, dt=14, color="rojo", h=80, etiqueta="2025", valor="5,37 M", tamE=40, tamV=50),
    L_texto("compradores, según Kantar", 400, 820, a="i", p=1, dt=24),
    L_foto("g_perchero", 1640, 1000, 340, dt=8)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=1, x=960, y=560, z=1.0, dur=22)],
   fuente="Merca2, 16-03-2026 · Kantar")

# ============================================================ cierre
abre(47, [(47, 0)], ONLINE, extra=[
    L_titulo("¿Por qué Shein ya vende a *más españoles* que Pull&Bear?", 116, 860, a="i", tam=84, ancho=1500,
             color="blanco", sombra=True, fijo=True, dt=6, marca=0, dtMarca=30)])

LZ(48, [(48, 0), (48, "Porque fabrica poco"), (48, "Y porque, durante años")], [
    escaparate(520, 620, 560, dt=4),
    pil("Compite con todas las tiendas a la vez", 520, 720, color="rojo", tam=36, dt=10),
    L_texto("desde el móvil · 4.700 diseños al día", 520, 800, dt=16),
    [L_foto("g_jersey", 1060 + 70 * j, 520, 100, p=1, dt=3 * j) for j in range(3)],
    L_flecha([[1270, 470], [1400, 470]], p=1, dt=10, w=5, color="tinta"),
    bien(1470, 470, 1, dt=18),
    pil("Fabrica poco, mira y repite", 1260, 600, p=1, dt=20, color="azul", tam=36),
    L_foto("g_paquete", 1680, 520, 200, p=2),
    pil("Cruzaba la frontera sin aranceles", 1500, 760, p=2, dt=8, color="ama", tam=36)],
   cam=[dict(x=860, y=520, z=1.0), dict(p=2, x=1040, y=560, z=1.0, dur=26)],
   fuente="Modaes · Sacra · Comisión Europea")

LZ(49, [(49, 0), (49, "Pero vende a menos")], [
    L_archivo(560, 470, w=640, c=0),
    pil("Pull&Bear sigue creciendo", 560, 760, color="azul", tam=40, dt=8),
    L_rotulo("pero vende a menos gente", 1360, 300, p=1, tam=54, color="texto"),
    L_barra(1100, 470, 420, p=1, dt=6, color="azul", h=70, etiqueta="Pull&Bear", valor="4,20 M", tamE=36, tamV=46),
    L_barra(1100, 590, 585, p=1, dt=14, color="rojo", h=70, etiqueta="Shein", valor="5,85 M", tamE=36, tamV=46),
    L_texto("que una web que hace diez años", 1360, 720, p=1, dt=24),
    L_texto("casi nadie conocía en España", 1360, 760, p=1, dt=26)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=1, x=1000, y=520, z=1.0, dur=20)],
   clips=[TIENDA], fuente="Kantar vía Modaes · FashionUnited")

LZ(50, [(50, 0), (50, "Bruselas investiga"), (50, "y Shéin gana menos"), (50, "Y aun así")], [
    pil("La frontera, más cara: 3 € por artículo", 560, 240, color="rojo", tam=38),
    pil("Bruselas investiga", 560, 360, p=1, color="azul", tam=38),
    pil("Gana menos: −38 %", 560, 480, p=2, color="ama", tam=38),
    L_foto("g_paquete", 560, 900, 300, p=3),
    L_rotulo("Y aun así…", 1360, 300, p=3, tam=56, color="texto"),
    L_cifra("24,7 %", 1360, 480, p=3, dt=6, tam=150, color="rojo", fija=True),
    L_texto("de los compradores online recibió", 1360, 590, p=3, dt=12),
    L_texto("su último paquete de una plataforma china", 1360, 635, p=3, dt=14, color="tinta")],
   cam=[dict(x=960, y=480, z=1.0), dict(p=3, x=980, y=540, z=1.0, dur=22)],
   fuente="Comisión Europea · folleto · CNMC, Panel de Hogares, 05-06-2026")

abre(51, [(51, 0), (51, "Es quién decide"), (51, "un diseñador en Galicia"), (51, "o un algoritmo")], CALLEC, extra=[
    L_rotulo("La pregunta ya no es si Pull&Bear sobrevive", 120, 600, a="i", tam=56, color="blanco", fijo=True, sombra=True, dt=6, sale=1),
    L_titulo("¿Quién decide qué se pone *un chaval de 18 años*?", 116, 700, a="i", tam=80, ancho=1500, color="blanco", sombra=True,
             fijo=True, p=1, marca=1, dtMarca=20),
    pil("Un diseñador en Galicia", 124, 900, a="i", p=2, color="azul", tam=48, fijo=True),
    pil("o un algoritmo en Singapur", 760, 900, a="i", p=3, color="rojo", tam=48, fijo=True)])

if __name__ == "__main__":
    G.escribe("SHEIN")
