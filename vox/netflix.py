"""Netflix · «Sube precios y prohibe compartir cuentas… y tiene mas suscriptores que nunca» — edicion «lienzo»
(Vox x Johnny Harris) sobre papel OSCURO (paleta de sala de cine).

Camara que viaja por un lienzo negro; metraje a sangre para situar; cada dato como prueba. Recursos propios del
tema: la pantalla de la tele (capa g_tele con la pantalla tapada) como tablero donde aparecen titulos, contrasenas
y la recapitulacion; la tabla de precios por plan que se va llenando; columnas de suscriptores y de publicidad;
la valla publicitaria («tu atencion»); el mapa de Espana con Tres Cantos. Titulos de series solo como texto.
Todo el dinero en euros (cambio de la investigacion: 1 $ ≈ 0,86 €; en 2000, 1 $ ≈ 1,08 €).
La version anterior («cine», rechazada) esta en vox/flujo/viejos/netflix_libre.py.

    python netflix.py      -> vox/netflix.spec.json
"""
from planos import *

MARCA = {"nombre": "NETFLIX", "color": "#E50914", "claro": "#F5F5F1", "oscuro": "#141414", "acento": "#E50914"}
G = Guion("netflix", MARCA, medios=["parallax2/proyecto/stock_gimnasio", "parallax2/proyecto/stock_aeropuerto",
                                    "parallax2/proyecto/stock_loteria", "parallax2/proyecto/stock_hotel",
                                    "parallax2/proyecto/stock_farmacia", "parallax2/proyecto/stock_mercadona",
                                    "parallax2/proyecto/stock_aerolinea"],
          estilo=dict(nombre="vox_jh_netflix", cortes=["corte"], grano=0.06, vineta=0.2))
G.relevo = False
G.paleta = dict(papel="#17171A", tinta="#EDE9E3", texto="#A9A39A", rojo="#E0483E", azul="#6F93B8", ama="#E9C46A",
                fibra="0.22", oscuro="1", tintaMarca="#1B1B1B", serif="C Old", cond="M Archivo")
P = por_parrafos(G, "NETFLIX")
LZ = G.lienzo

# clips revisados a ojo (fotograma a 1 s y al 60 %)
ESCROLL = "smartphone_app_scrolling_hands_65"        # hombre mirando el movil en casa
SUSCR = "monthly_subscription_payment_phone_41"      # manos con movil, camisa amarilla
ESPERA = "people_sitting_waiting_hall_dark_20"       # siluetas sentadas esperando
TORRES = "glass_skyscrapers_facade_city_64"          # rascacielos de cristal (Nueva York: no se rotula como Dallas)
MESA = "investors_discussing_documents_office_152"   # solo manos y papeles sobre mesa blanca
ESTANTE = "official_archive_folders_32"              # (mal etiquetado) dedos pasando cajas, como un videoclub
PAGO = "smartphone_payment_hand_37"                  # dedo pulsando un movil
CATALOGO = "b3_website_screen_scrolling_32"          # mosaicos borrosos, como un catalogo
ESCALERA = "woman_phone_stairs_d30"                  # mujer con el movil
DATAFONO = "card_terminal_shop_counter_c22"
COMPRA = "laptop_online_purchase_36"                 # tarjeta en la mano frente al portatil
MOVILN = "phone_screen_shopping_35"                  # manos con movil, fondo oscuro
SELLOS = "stamping_papers_office_desk_d10"
PUEBLO = "illuminated_lettering_building_top_109"    # (mal etiquetado) ciudad espanola desde el aire
PLAZA = "crowd_walking_aerial_white_plaza_45"
PUERTO = "harbour_town_night_aerial_d26"             # casas de noche
CALLE = "spanish_town_street_shops_38"
NIEVE = "snowy_trees_winter_mountain_65"
LLUVIA = "light_rain_window_night_136"
PUERTA = "door_opening_closing_entrance_83"
SKYLINE = "city_skyline_night_lights_aerial_45"
OBRA = "concrete_frame_building_construction_131"
ESTRELLAS = "person_rating_stars_phone_screen_122"
TELEVIEJA = "city_skyline_sunset_towers_10"         # (mal etiquetado) tele antigua con la pantalla en blanco
OFICINA = "open_plan_office_people_working_72"
GRAFICO = "stock_exchange_trading_floor_screens_31"  # mano con lapiz y grafica en el portatil

PANT = "#0E0F13"      # pantalla apagada de la tele
TESELA = "#2A2B33"    # mosaicos del escaparate / fondo de barras
TIERRA = "#2A2A30"    # mapa
OSCURA = "#1B1B1B"    # letra sobre la valla blanca


def abre(de, pasos, clip, rotulo=None, sub=None, extra=(), fuente=None, clips=()):
    """Metraje a sangre sin oscurecer + rotulo de lugar/idea abajo a la izquierda (Johnny Harris)."""
    it = []
    if rotulo:
        it += [L_rotulo(rotulo, 120, 900, a="i", tam=76, color="blanco", fijo=True, sombra=True, dt=8),
               L_traza([[122, 952], [122 + min(1500, 30 * len(rotulo)), 952]], color="ama", w=5, dt=16, dur=14, fijo=True)]
    if sub:
        it.append(L_texto(sub, 124, 994, a="i", color="blanco", fijo=True, sombra=True, dt=20))
    LZ(de, pasos, it + list(extra), fondo="clip", clips=[clip, *clips], fuente=fuente)


def capitulo(de, n, titulo, sub, clip, pasos=None, extra=(), fuente=None):
    pasos = pasos or [de if isinstance(de, tuple) else (de, 0)]
    LZ(de, pasos, [
        L_pildora("Parte %d" % n, 120, 690, a="i", color="ama", tinta="papel", tam=40, fijo=True, dt=4),
        L_titulo(titulo, 116, 820, a="i", tam=124, color="blanco", sombra=True, fijo=True, dt=8, marca=0, dtMarca=30),
        L_texto(sub, 124, 940, a="i", color="blanco", sombra=True, fijo=True, dt=22), *extra],
       fondo="clip", clips=[clip], fuente=fuente)


def pil(t, x, y, color="azul", **k):
    """Pildora legible sobre papel oscuro: letra oscura salvo en las rojas."""
    if color != "rojo":
        k.setdefault("tinta", "papel")
    return L_pildora(t, x, y, color=color, **k)


def pantalla(x, y, w):
    """Rectangulo de la pantalla de g_tele (800x560, blanco en x 28..770, y 29..529) para una tele de ancho w con base y."""
    h = w * 560 / 800
    l, t = x - w / 2, y - h
    return l + 0.04 * w, t + 0.06 * h, l + 0.96 * w, t + 0.94 * h


def tele(x, y, w, p=0, dt=0, sale=None, color=PANT):
    x0, y0, x1, y1 = pantalla(x, y, w)
    return [L_foto("g_tele", x, y, w, p=p, dt=dt, sale=sale),
            L_mancha([[x0, y0], [x1, y0], [x1, y1], [x0, y1]], p=p, dt=dt + 3, color=color, sale=sale)]


def movil(x, y, w, p=0, dt=0, sale=None):
    """g_movil (869x1468): pantalla en x 108..492, y 30..925. Devuelve capa + pantalla oscura y su centro."""
    h = w * 1468 / 869
    l, t = x - w / 2, y - h
    x0, x1, y0, y1 = l + 0.135 * w, l + 0.56 * w, t + 0.03 * h, t + 0.62 * h
    return ([L_foto("g_movil", x, y, w, p=p, dt=dt, sale=sale),
             L_mancha([[x0, y0], [x1, y0], [x1, y1], [x0, y1]], p=p, dt=dt + 3, color=PANT, sale=sale)],
            ((x0 + x1) / 2, (y0 + y1) / 2))


def columna(x, base, alto, ancho=200, p=0, dt=0, color="rojo", op=None, sale=None):
    k = dict(op=op) if op else {}
    return L_mancha([[x - ancho / 2, base - alto], [x + ancho / 2, base - alto], [x + ancho / 2, base], [x - ancho / 2, base]],
                    p=p, dt=dt, color=color, sale=sale, **k)


def mapa(sale=None, **k):
    out = L_mapa_espana(**k)
    if sale is not None:
        for it in out:
            it["sale"] = sale
    return out


def raya(x0, x1, y, p, dt=0, w=7):
    return L_traza([[x0, y], [x1, y]], p=p, dt=dt, w=w, color="rojo", dur=12)


# ============================================================ 0-4 · gancho
abre(0, [(0, 0), (0, "Y que, si querían")], ESCROLL, "Febrero de 2023", "Netflix: se acabó compartir la contraseña", extra=[
    pil("Si sigues compartiendo, pagas", 124, 780, a="i", p=1, color="rojo", tam=42, fijo=True)],
    fuente="Netflix, 08-02-2023")

M1, (MX, MY) = movil(1650, 1000, 420)
LZ(1, [(1, 0), (1, "Según la consultora"), (1, "Las bajas"), (2, 0), (2, "Otra vez")], [
    mapa(color="tinta", tierra=TIERRA, sale=3),
    L_rotulo("España", 700, 330, tam=60, color="texto", dt=10, sale=3),
    L_cifra("≈ 1 millón", 700, 560, p=1, tam=130, color="rojo", fija=True, sale=3),
    L_texto("de usuarios menos en 3 meses · según Kantar", 700, 660, p=1, dt=8, color="tinta", sale=3),
    pil("Bajas × 3", 700, 780, p=2, color="ama", tam=48, sale=3),
    M1,
    L_rotulo("Baja", MX, MY - 30, p=2, dt=6, tam=50, color="rojo"),
    L_texto("confirmar", MX, MY + 40, p=2, dt=10, tam=18),
    pil("Sube el precio", 2150, 900, p=3, color="rojo", tam=50),
    L_traza([[2150, 860], [2150, 760], [2450, 760]], p=4, w=4, color="texto"),
    pil("Otra vez", 2450, 760, p=4, dt=6, color="rojo", tam=50),
    L_traza([[2450, 720], [2450, 620], [2750, 620]], p=4, dt=14, w=4, color="texto"),
    pil("Y otra", 2750, 620, p=4, dt=20, color="rojo", tam=50)],
   cam=[dict(x=900, y=600, z=0.95), dict(p=3, x=2080, y=700, z=1.0, dur=30)],
   fuente="Kantar vía Bloomberg Línea, 26-04-2023 · Kantar vía Xataka Móvil")

LZ(3, [(3, 0), (3, "Más que nunca"), (3, "Y con el mayor")], [
    L_foto("g_globo", 500, 1000, 500, dt=4),
    L_cifra("> 325 M", 1250, 390, tam=200, color="tinta", dt=6),
    L_texto("suscripciones de pago en todo el mundo · finales de 2025", 1250, 520, dt=16),
    pil("Más que nunca", 1250, 640, p=1, color="rojo", tam=50),
    L_titulo("Y con el *mayor margen* de su historia", 1250, 830, p=2, tam=62, marca=2, dtMarca=20)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=2, x=1000, y=590, z=1.0, dur=26)],
   fuente="Netflix, carta a los accionistas, 20-01-2026")

LZ(4, [(4, 0), (4, "sube precios"), (4, "y la gente no se va"), (4, "¿Cómo es posible?")], [
    pil("Prohíbe compartir", 340, 300, color="rojo", tam=40),
    pil("Sube precios", 920, 300, p=1, color="rojo", tam=40),
    pil("Y la gente paga más", 1530, 300, p=2, color="ama", tam=40),
    L_archivo(1530, 600, w=520, c=0, p=2, dt=6),
    L_titulo("¿Cómo es *posible*?", 620, 640, p=3, tam=110, marca=3, dtMarca=14)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=3, x=960, y=540, z=1.0, dur=24)],
   clips=[PAGO])

# ============================================================ parte 1: una reunion en Dallas
capitulo((4, "Para entenderlo"), 1, "Una reunión *en Dallas*", "Año 2000 · una empresa que castigaba a sus clientes", SKYLINE)

LZ(5, [(5, 0), (5, "viajan a Dálas"), (5, "Allí está la sede")], [
    L_rotulo("Año 2000", 260, 170, a="i", tam=64, color="ama"),
    pil("Reed Hastings", 470, 400, color="azul", tam=46, dt=6),
    pil("Marc Randolph", 470, 500, color="azul", tam=46, dt=12),
    L_texto("fundadores de una empresa pequeña", 470, 590, dt=16),
    L_flecha([[760, 450], [1130, 450]], p=1, w=5, color="tinta"),
    L_rotulo("Dallas (Texas)", 1170, 450, a="i", p=1, dt=10, tam=60),
    pil("Sede de Blockbuster", 1420, 560, p=2, color="rojo", tam=44),
    L_texto("el gigante del alquiler de películas", 1420, 640, p=2, dt=8),
    L_archivo(1420, 870, w=480, c=0, dt=8)],
   cam=[dict(x=900, y=500, z=1.0), dict(p=2, x=980, y=560, z=1.0, dur=26)],
   clips=[ESTANTE], fuente="Fundadores y exdirectivo de Blockbuster, a Variety (2013)")

LZ(6, [(6, 0), (6, "Nétflix"), (7, 0), (7, "Unos cincuenta y cuatro")], [
    L_titulo("Le ofrecen su propia empresa: *Netflix*", 960, 200, tam=76, marca=1, dtMarca=4),
    L_foto("g_escritura", 600, 800, 640, dt=6),
    L_rotulo("El precio", 1380, 420, p=2, tam=60, color="texto"),
    L_cifra("≈ 54 M€", 1380, 600, p=3, tam=170, color="rojo", fija=True),
    L_texto("al cambio de entonces", 1380, 720, p=3, dt=8)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=1000, y=560, z=1.0, dur=26)],
   fuente="Fundadores y exdirectivo de Blockbuster, a Variety (2013)")

LZ(8, [(8, 0), (8, "se aguantaba la risa"), (8, "Antióco, por su parte"), (8, "niega que hubiera")], [
    L_rotulo("Blockbuster dijo que no", 960, 150, tam=64),
    L_traza([[960, 240], [960, 700]], w=3, color="texto", dur=20, dt=6),
    pil("Randolph, en su libro", 560, 280, color="azul", tam=40, dt=4),
    L_texto("el jefe de Blockbuster, John Antioco…", 560, 380, dt=10),
    L_nota("«se aguantaba la risa»", 560, 500, p=1, tam=64, color="ama"),
    pil("Antioco", 1360, 280, p=2, color="rojo", tam=40),
    L_texto("confirma la visita", 1360, 380, p=2, dt=8, color="tinta"),
    L_texto("niega negociaciones serias", 1360, 450, p=3, color="tinta"),
    L_circulo(1360, 450, 260, 50, p=3, dt=10, color="rojo"),
    L_archivo(960, 860, w=440, c=0, dt=10)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=980, y=540, z=1.0, dur=24)],
   clips=[MESA], fuente="Fortune, 14-04-2023 · Newsweek")

LZ(9, [(9, 0), (9, "teníamos la opción")], [
    L_texto("un exdirectivo de Blockbuster, años después, a la revista Variety", 960, 150),
    L_foto("g_periodico", 520, 1000, 760, dt=4),
    L_recorte("«Teníamos la opción de comprar Netflix (…) y *no lo hicimos*»", 1150, 470, p=1, w=1000, tam=58, marca=1, dtMarca=50,
              rot=-1.0, cabecera="Problemas Millonarios · Hemeroteca", fecha="2013", fuente="Variety, 2013", lineas=2)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=1, x=1020, y=540, z=1.04, dur=30)],
   fuente="Variety, 2013")

LZ(10, [(10, 0), (10, "las multas"), (11, 0), (11, "Según la agencia"), (11, "Otras estimaciones")], [
    L_rotulo("Su negocio funcionaba", 600, 200, tam=56, color="texto"),
    L_titulo("Y una parte: *las multas*", 600, 320, p=1, tam=84, marca=1, dtMarca=16),
    L_foto("g_reloj", 1450, 520, 260, dt=6),
    pil("Devolver tarde = recargo", 1450, 610, p=2, color="rojo", tam=40),
    L_mancha([[260, 780], [1660, 780], [1660, 880], [260, 880]], p=3, color=TESELA),
    L_barra(260, 830, 266, p=3, dt=6, color="rojo", h=100, dur=30),
    L_rotulo("19 %", 640, 830, p=3, dt=30, tam=66, color="rojo"),
    L_texto("de los ingresos de Blockbuster en 2000 · según AP", 960, 930, p=3, dt=12, color="tinta"),
    L_nota("otras estimaciones: bastante menos", 1250, 1010, p=4, tam=50, color="ama")],
   cam=[dict(x=960, y=460, z=1.0), dict(p=3, x=960, y=600, z=1.0, dur=26)],
   fuente="AP vía HeraldNet · CNN Money, 20-12-2004")

LZ(12, [(12, 0), (12, "hizo la cuenta"), (12, "Ese año iba a renunciar"), (12, "Y a entre doscientos")], [
    pil("Enero de 2005", 560, 200, color="rojo", tam=46),
    L_texto("Blockbuster quita las multas en EE. UU.", 560, 290, dt=8, color="tinta"),
    L_texto("y hace la cuenta ante el regulador de la bolsa", 560, 340, p=1),
    L_archivo(1440, 290, w=560, c=0, dt=6),
    L_tabla(200, 540, 2, 2, 620, 150, color="texto", w=3, p=2),
    L_texto("Ingresos a los que renuncia", 510, 615, p=2, dt=8, color="tinta"),
    L_cifra("345–390 M€", 1130, 615, p=2, dt=14, tam=76, color="rojo", fija=True),
    L_texto("Beneficio", 510, 765, p=3, color="tinta"),
    L_cifra("215–260 M€", 1130, 765, p=3, dt=6, tam=76, color="rojo", fija=True),
    L_nota("en un solo año", 1600, 700, p=3, dt=30, tam=58, color="ama")],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=960, y=560, z=1.0, dur=26)],
   clips=[SELLOS], fuente="Blockbuster, documento ante la SEC, diciembre de 2004")

T13 = pantalla(740, 880, 1000)
LZ(13, [(13, 0), (13, "No te cobra"), (13, "se inventó su propio")], [
    tele(740, 880, 1000),
    L_rotulo("Netflix, hoy", 740, 120, tam=56, color="texto"),
    L_rotulo("Nada que devolver", (T13[0] + T13[2]) / 2, (T13[1] + T13[3]) / 2, p=1, tam=58),
    L_texto("veinte años después de Dallas", 1580, 360, p=2),
    pil("Su propio recargo", 1580, 450, p=2, dt=8, color="rojo", tam=40)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=1000, y=540, z=1.0, dur=24)])

# ============================================================ parte 2: un solo hogar
capitulo(14, 2, "Un solo *hogar*", "8-2-2023 · Canadá, Nueva Zelanda, Portugal y España", PUERTO)

LZ((14, "La frase clave"), [(14, "La frase clave"), (14, "para un solo hogar"), (15, 0), (15, "O podías añadirlo"),
                            (15, "Lo pagaba el titular"), (15, "Y solo se podía")], [
    L_recorte("Cada cuenta de Netflix está diseñada para *un solo hogar*", 760, 470, w=1000, tam=62, marca=1, dtMarca=10,
              rot=-1.0, cabecera="Comunicado de Netflix", fecha="8-2-2023", fuente="Netflix, 08-02-2023", lineas=2),
    L_foto("g_casa", 2300, 1060, 400, dt=10),
    pil("Titular", 2300, 440, color="azul", tam=46, dt=20),
    pil("Alguien de fuera de tu casa", 3150, 560, p=2, color="rojo", tam=42),
    L_texto("tenía que hacerse su cuenta…", 3150, 650, p=2, dt=10, color="tinta"),
    L_flecha([[2800, 780], [2530, 780]], p=3, w=5, color="ama"),
    pil("…o miembro extra: 5,99 € al mes", 3150, 780, p=3, dt=8, color="ama", tam=40),
    L_circulo(2300, 440, 150, 56, p=4, color="rojo"),
    L_texto("lo paga el titular", 2300, 1110, p=4, dt=6, color="tinta"),
    pil("Solo en Estándar y Premium", 3150, 920, p=5, color="azul", tam=40)],
   cam=[dict(x=840, y=480, z=1.0), dict(p=2, x=2760, y=760, z=0.9, dur=34)],
   fuente="Netflix, 08-02-2023")

LZ(16, [(16, 0), (16, "una de cada diez")], [
    L_archivo(540, 520, w=760, c=0),
    L_rotulo("En España", 1380, 240, tam=56, color="texto"),
    L_cifra("1 de cada 10", 1380, 420, p=1, tam=130, color="tinta", fija=True),
    L_texto("de los que seguían suscritos pensaba darse de baja", 1380, 540, p=1, dt=8),
    L_texto("según Kantar", 1380, 590, p=1, dt=12),
    [L_punto(1020 + 80 * j, 720, p=1, dt=14 + 3 * j, r=18, color="rojo" if j == 9 else "texto", pulso=False) for j in range(10)]],
   cam=[dict(x=960, y=500, z=1.0), dict(p=1, x=980, y=520, z=1.0, dur=24)],
   clips=[ESCALERA], fuente="Kantar vía Xataka Móvil")

LZ(17, [(17, 0), (17, "Scái Shóutaim"), (17, "Y Práim Vídeo")], [
    L_rotulo("Los rivales lo aprovecharon", 960, 170, tam=62),
    L_texto("altas nuevas en España, 1.er trimestre de 2023", 960, 290, p=1),
    L_mancha([[260, 380], [1660, 380], [1660, 480], [260, 480]], p=1, color=TESELA),
    L_barra(260, 430, 456, p=1, dt=6, color="azul", h=100, dur=30),
    L_rotulo("32,6 %", 840, 430, p=1, dt=30, tam=64, color="azul"),
    L_texto("SkyShowtime", 260, 530, a="i", p=1, dt=10, color="tinta"),
    pil("Prime Video: la que más creció", 1260, 680, p=2, color="ama", tam=42),
    L_archivo(520, 790, w=480, c=0, dt=10)],
   cam=[dict(x=960, y=480, z=1.0), dict(p=2, x=960, y=560, z=1.0, dur=24)],
   clips=[CATALOGO], fuente="Kantar, 1.er trimestre de 2023")

# ============================================================ parte 3: el manual se equivocaba
LZ(18, [(18, 0), (18, "En el cuarto trimestre"), (18, "Fue el mejor")], [
    L_pildora("Parte 3", 120, 690, a="i", color="ama", tinta="papel", tam=40, fijo=True, dt=4, sale=1),
    L_titulo("El manual *se equivocaba*", 116, 820, a="i", tam=124, color="blanco", sombra=True, fijo=True, dt=8, marca=0, dtMarca=30, sale=1),
    L_cifra("+13,1 M", 116, 760, a="i", p=1, tam=170, color="blanco", sombra=True, fijo=True, dt=6),
    L_texto("suscriptores netos en el mundo · 4.º trimestre de 2023", 124, 870, a="i", p=1, dt=14, color="blanco", sombra=True, fijo=True),
    pil("El mejor 4.º trimestre de su historia", 120, 960, a="i", p=2, color="ama", tam=40, fijo=True)],
   fondo="clip", clips=[MOVILN], fuente="CNBC, 23-01-2024 · CBS")

LZ(19, [(19, 0), (19, "Y la propia empresa")], [
    L_traza([[300, 880], [1250, 880]], w=3, color="texto", dur=16),
    columna(1000, 876, 590, 240, dt=0, color="rojo"),
    L_cifra("13,1 M", 1000, 240, tam=80, color="rojo", fija=True, dt=6),
    L_rotulo("4.º trim. 2023", 1000, 930, tam=42, dt=6),
    columna(600, 876, 346, 240, dt=14, color="texto"),
    L_cifra("7,7 M", 600, 480, tam=80, color="tinta", fija=True, dt=20),
    L_rotulo("4.º trim. 2022", 600, 930, tam=42, dt=20, color="texto"),
    L_archivo(1530, 480, w=520, c=0, dt=10),
    L_nota("la empresa lo atribuye, en parte,", 1530, 760, p=1, tam=46, color="ama"),
    L_nota("a cobrar por compartir", 1530, 830, p=1, dt=16, tam=46, color="ama")],
   cam=[dict(x=960, y=540, z=1.0), dict(p=1, x=1000, y=560, z=1.0, dur=24)],
   clips=[PAGO], fuente="CNBC, 23-01-2024 · CBS")

T20 = pantalla(700, 900, 900)
LZ(20, [(20, 0), (20, "Que la persona"), (20, "Lo que quería")], [
    tele(700, 900, 900),
    L_texto("contraseña", (T20[0] + T20[2]) / 2, 480, p=1),
    L_rotulo("• • • • • • • •", (T20[0] + T20[2]) / 2, 570, p=1, dt=6, tam=64),
    L_nota("la de su cuñado", (T20[0] + T20[2]) / 2, 700, p=1, dt=14, tam=52, color="ama"),
    L_rotulo("No quería dejar de verlo", 1540, 420, p=1, dt=20, tam=38, color="texto"),
    L_titulo("Quería *no pagarlo*", 1540, 600, p=2, tam=86, marca=2, dtMarca=14)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=1, x=1000, y=560, z=1.0, dur=24)])

LZ(21, [(21, 0), (21, "Sacó la tarjeta")], [
    L_rotulo("Le cerraron la puerta", 120, 900, a="i", tam=76, color="blanco", fijo=True, sombra=True, dt=6, sale=1),
    L_titulo("No se fue: *sacó la tarjeta*", 116, 900, a="i", tam=100, color="blanco", sombra=True, fijo=True, p=1, dt=4, marca=1, dtMarca=14)],
   fondo="clip", clips=[PUERTA, (COMPRA, 1)])

LZ(22, [(22, 0), (22, "Eran clientes")], [
    L_rotulo("No eran clientes perdidos", 120, 900, a="i", tam=76, color="blanco", fijo=True, sombra=True, dt=6, sale=1),
    L_titulo("Eran clientes *en espera*", 116, 900, a="i", tam=110, color="blanco", sombra=True, fijo=True, p=1, marca=1, dtMarca=10)],
   fondo="clip", clips=[ESPERA])

# ============================================================ parte 4: subir el precio
capitulo(23, 4, "Subir *el precio*", "El siguiente paso es evidente", DATAFONO)

C0, C1, C2 = 380, 740, 1100            # columnas de la tabla de precios
FILAS = [440, 560, 680, 800]


def precios(p_filas, dt0=0):
    """Tabla de precios en Espana: plan | oct. 2025 | abr. 2026. p_filas = paso en que entra cada fila."""
    pb, pa, pe, pp = p_filas
    return [
        L_tabla(200, 260, 3, 5, 360, 120, color="texto", w=3, dt=dt0),
        L_texto("Plan", C0, 320, dt=dt0 + 4), L_rotulo("Oct. 2025", C1, 320, tam=44, dt=dt0 + 4, color="texto"),
        L_rotulo("Básico", C0, FILAS[0] - 18, p=pb, tam=36, color="texto"), L_texto("7,99 €", C0, FILAS[0] + 26, p=pb, dt=4),
        raya(250, 510, FILAS[0], pb, dt=16),
        pil("Eliminado", C1, FILAS[0] - 14, p=pb, dt=22, color="rojo", tam=30), L_texto("oct. 2023", C1, FILAS[0] + 34, p=pb, dt=26, color="rojo"),
        L_rotulo("Con anuncios", C0, FILAS[1], p=pa, tam=34), L_cifra("6,99 €", C1, FILAS[1], p=pa, dt=6, tam=60, color="tinta", fija=True),
        L_rotulo("Estándar", C0, FILAS[2], p=pe, tam=34), L_cifra("13,99 €", C1, FILAS[2], p=pe, dt=6, tam=60, color="tinta", fija=True),
        L_rotulo("Premium", C0, FILAS[3], p=pp, tam=34), L_cifra("19,99 €", C1, FILAS[3], p=pp, dt=6, tam=60, color="tinta", fija=True)]


LZ(24, [(24, 0), (24, "eliminó en España"), (24, "con anuncios, seis"), (24, "Estándar, trece"), (24, "Prémium, diecinueve")], [
    L_rotulo("Netflix en España", 660, 170, tam=56, color="ama"),
    precios((1, 2, 3, 4)),
    L_archivo(1600, 540, w=520, c=0, dt=10)],
   cam=[dict(x=900, y=520, z=1.0), dict(p=2, x=940, y=560, z=1.0, dur=30)],
   clips=[SUSCR], fuente="Xataka")

LZ(25, [(25, 0), (25, "El plan con anuncios"), (25, "un veintinueve"), (25, "El Estándar"), (26, 0), (26, "Por primera vez")], [
    L_rotulo("Netflix en España", 660, 170, tam=56, color="ama"),
    precios((0, 0, 0, 0)),
    L_rotulo("20-4-2026", C2, 320, tam=44, color="rojo", dt=8),
    L_cifra("8,99 €", C2, FILAS[1], p=1, tam=60, color="rojo", fija=True),
    pil("+29 %", 1310, FILAS[1], a="i", p=2, color="rojo", tam=32),
    L_cifra("14,99 €", C2, FILAS[2], p=3, tam=60, color="rojo", fija=True),
    L_cifra("21,99 €", C2, FILAS[3], p=4, tam=60, color="rojo", fija=True),
    L_circulo(C2, FILAS[3], 150, 52, p=5, color="ama"),
    L_archivo(1620, 300, w=440, c=0, dt=6),
    pil("Más de 20 €", 1310, FILAS[3], a="i", p=5, dt=6, color="ama", tam=32),
    L_texto("por primera vez", 1310, FILAS[3] + 60, a="i", p=5, dt=10)],
   cam=[dict(x=940, y=540, z=1.0), dict(p=4, x=960, y=580, z=1.0, dur=24)],
   clips=[COMPRA], fuente="MuyComputer, 21-04-2026 · El Independiente, 20-04-2026")

LZ(27, [(27, 0), (27, "Cuatrocientos treinta")], [
    L_rotulo("Premium con dos miembros extra, sin anuncios", 960, 180, tam=50, color="texto"),
    L_cifra("21,99 €", 330, 400, tam=80, color="tinta", fija=True, dt=4), L_texto("Premium", 330, 480, dt=8),
    L_rotulo("+", 560, 400, tam=80, dt=10, color="texto"),
    L_cifra("5,99 €", 780, 400, tam=80, color="tinta", fija=True, dt=14), L_texto("miembro extra", 780, 480, dt=18),
    L_rotulo("+", 1000, 400, tam=80, dt=20, color="texto"),
    L_cifra("5,99 €", 1220, 400, tam=80, color="tinta", fija=True, dt=24), L_texto("miembro extra", 1220, 480, dt=28),
    L_rotulo("=", 1430, 400, tam=80, dt=30, color="texto"),
    L_cifra("35,97 €", 1660, 400, tam=90, color="rojo", fija=True, dt=34), L_texto("al mes", 1660, 480, dt=38),
    L_circulo(1660, 400, 200, 84, dt=44, color="ama"),
    L_flecha([[1660, 540], [1660, 650]], p=1, w=5, color="texto"),
    L_rotulo("× 12", 1760, 595, p=1, dt=4, tam=48, color="texto"),
    L_cifra("431,64 €", 1560, 770, p=1, dt=10, tam=110, color="rojo", fija=True),
    L_texto("al año", 1560, 870, p=1, dt=16),
    L_foto("g_monedas", 360, 1000, 170, dt=10)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=1, x=1000, y=600, z=1.0, dur=24)],
   fuente="MuyComputer, 21-04-2026")

LZ(28, [(28, 0), (28, "Que era coherente"), (28, "Traducido")], [
    L_rotulo("¿Y la reacción de sus clientes?", 760, 160, tam=58),
    L_recorte("Una reacción «coherente con ajustes anteriores y con *nuestras expectativas*»", 760, 470, p=1, w=1050, tam=56,
              marca=1, dtMarca=40, rot=-1.0, cabecera="Carta a los accionistas", fecha="3.er trim. 2026",
              fuente="Netflix, carta del 3.er trimestre de 2026", lineas=2),
    L_nota("traducido: ya contábamos con ello", 760, 840, p=2, tam=60, color="ama"),
    L_archivo(1600, 560, w=480, c=0, dt=8)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=2, x=960, y=560, z=1.0, dur=24)],
   clips=[OFICINA], fuente="Netflix, carta del 3.er trimestre de 2026")

# ============================================================ parte 5: la otra mitad del truco
capitulo(29, 5, "La otra mitad *del truco*", "El plan con anuncios", TELEVIEJA, pasos=[(29, 0)])

T29 = pantalla(1560, 860, 560)
LZ((29, "Nétflix lo lanzó"), [(29, "Nétflix lo lanzó"), (29, "A los doscientos días"), (29, "En mayo de dos mil")], [
    pil("Nov. 2022: nace el plan con anuncios", 660, 170, color="rojo", tam=40),
    L_traza([[300, 880], [1150, 880]], w=3, color="texto", dur=16),
    columna(500, 876, 30, 240, p=1, color="texto"),
    L_cifra("≈ 5 M", 500, 790, p=1, dt=4, tam=70, color="tinta", fija=True),
    L_rotulo("a los 200 días", 500, 930, p=1, tam=40, color="texto"),
    columna(900, 876, 564, 240, p=2, color="rojo"),
    L_cifra("94 M", 900, 260, p=2, dt=8, tam=90, color="rojo", fija=True),
    L_rotulo("mayo de 2025", 900, 930, p=2, tam=40),
    L_texto("usuarios activos al mes", 700, 995, p=1, dt=10),
    tele(1560, 860, 560),
    pil("Anuncio", (T29[0] + T29[2]) / 2, (T29[1] + T29[3]) / 2, color="ama", tam=44, dt=10)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=2, x=980, y=560, z=1.0, dur=24)],
   fuente="Axios · NBC")

LZ(30, [(30, 0), (30, "cobra a los anunciantes"), (30, "En dos mil veinticinco"), (30, "Dos veces y media"), (30, "Para dos mil veintiséis")], [
    L_foto("g_valla", 520, 800, 760, dt=4),
    L_rotulo("Tu atención", 522, 338, p=1, tam=66, color=OSCURA),
    L_texto("publicidad de Netflix en el mundo", 1380, 160, p=2),
    L_traza([[1000, 900], [1780, 900]], p=2, w=3, color="texto", dur=14),
    columna(1100, 896, 124, 200, p=2, dt=4, color="texto"), L_rotulo("2024", 1100, 950, p=2, dt=4, tam=40, color="texto"),
    columna(1380, 896, 310, 200, p=2, dt=10, color="azul"), L_rotulo("2025", 1380, 950, p=2, dt=10, tam=40),
    L_cifra("> 1.290 M€", 1380, 540, p=2, dt=16, tam=56, color="azul", fija=True),
    L_nota("× 2,5", 1150, 690, p=3, tam=60, color="ama"),
    columna(1660, 896, 557, 200, p=4, color="rojo", op=0.55), L_rotulo("2026", 1660, 950, p=4, tam=40, color="rojo"),
    L_cifra("≈ 2.320 M€", 1660, 290, p=4, dt=8, tam=56, color="rojo", fija=True),
    L_texto("previsión, rebajada en octubre", 1520, 1010, p=4, dt=14)],
   cam=[dict(x=900, y=520, z=1.0), dict(p=2, x=980, y=560, z=1.0, dur=26)],
   fuente="Netflix, carta del 3.er trimestre de 2026")

# ============================================================ parte 6: dejar de contar
capitulo(31, 6, "Dejar *de contar*", "Abril de 2024: adiós al número trimestral", ESTANTE, fuente="Axios, 18-04-2024")

LZ((31, "Desde dos mil veinticinco"), [(31, "Desde dos mil veinticinco"), (31, "solo avisaría"), (32, 0)], [
    L_rotulo("2024", 600, 300, tam=60, color="texto"),
    L_tabla(260, 360, 4, 1, 170, 150, color="texto", w=3),
    [L_texto("T%d" % (j + 1), 345 + 170 * j, 400, dt=6 + 3 * j) for j in range(4)],
    [L_punto(345 + 170 * j, 460, dt=10 + 3 * j, color="azul", pulso=False) for j in range(4)],
    L_texto("publicado", 600, 560, dt=20, color="azul"),
    L_rotulo("2025", 1380, 300, tam=60, color="rojo", dt=10),
    L_tabla(1040, 360, 4, 1, 170, 150, color="rojo", w=3, dt=10),
    [L_texto("T%d" % (j + 1), 1125 + 170 * j, 400, dt=16 + 3 * j) for j in range(4)],
    [L_rotulo("—", 1125 + 170 * j, 465, dt=20 + 3 * j, tam=60, color="rojo") for j in range(4)],
    pil("Solo hitos", 1380, 590, p=1, color="ama", tam=44),
    L_cifra("≈ 301 M", 600, 730, p=2, tam=110, color="tinta", fija=True),
    L_texto("última cifra trimestral · finales de 2024", 600, 830, p=2, dt=8),
    L_archivo(1500, 840, w=440, c=0, dt=10)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=2, x=980, y=580, z=1.0, dur=24)],
   clips=[SELLOS], fuente="Axios, 18-04-2024 · Variety")

LZ(33, [(33, 0), (33, "Porque ya no quiere"), (33, "Quiere que la midas")], [
    L_titulo("¿Por qué dejar de contar algo que *le va bien*?", 960, 160, tam=62, marca=0, dtMarca=40),
    L_foto("g_balanza", 960, 1010, 800, dt=6),
    pil("Cuánta gente entra", 680, 790, p=1, color="azul", tam=26),
    raya(490, 870, 790, 1, dt=24),
    pil("Cuánto paga cada uno", 1240, 790, p=2, color="rojo", tam=26)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=2, x=980, y=560, z=1.02, dur=24)])

LZ(34, [(34, 0), (34, "un dieciséis"), (34, "Su margen operativo")], [
    L_rotulo("Netflix · 2025", 480, 170, tam=52, color="ama"),
    L_cifra("≈ 38.900 M€", 480, 320, tam=110, color="tinta", fija=True, dt=4),
    L_texto("de ingresos", 480, 410, dt=10),
    pil("+16 %", 480, 500, p=1, color="azul", tam=44),
    L_archivo(480, 790, w=480, c=0, dt=8),
    L_texto("margen operativo", 1350, 200, p=2),
    L_traza([[1000, 800], [1700, 800]], p=2, w=3, color="texto", dur=14),
    L_traza([[1100, 532], [1600, 420]], p=2, dt=10, w=6, color="rojo", dur=20),
    L_punto(1100, 532, p=2, dt=8, color="texto", pulso=False), L_punto(1600, 420, p=2, dt=28, color="rojo"),
    L_rotulo("26,7 %", 1100, 610, p=2, dt=8, tam=50, color="texto"),
    L_rotulo("29,5 %", 1600, 340, p=2, dt=28, tam=70, color="rojo"),
    L_rotulo("2024", 1100, 850, p=2, tam=40, color="texto"), L_rotulo("2025", 1600, 850, p=2, tam=40),
    L_texto("eje recortado", 1350, 900, p=2, dt=20)],
   cam=[dict(x=900, y=520, z=1.0), dict(p=2, x=980, y=540, z=1.0, dur=24)],
   clips=[GRAFICO], fuente="Netflix, resultados 2025 (Yahoo Finance, S&P)")

LZ(35, [(35, 0), (35, "Y le quedaron")], [
    L_foto("g_monedas", 420, 980, 210, dt=4),
    L_cifra("≈ 9.440 M€", 1150, 360, tam=130, color="tinta", fija=True),
    L_texto("de beneficio en 2025", 1150, 470, dt=8),
    L_cifra("≈ 8.140 M€", 1150, 690, p=1, tam=130, color="azul", fija=True),
    L_texto("libres en caja", 1150, 800, p=1, dt=8)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=1, x=980, y=560, z=1.0, dur=20)],
   fuente="Netflix, resultados 2025 (Yahoo Finance, S&P)")

LZ(36, [(36, 0), (36, "dio el hito"), (36, "Y una audiencia")], [
    L_recorte("Más de *325 millones* de suscripciones de pago", 720, 400, w=1000, tam=64, marca=1, dtMarca=30,
              rot=-1.0, cabecera="Carta a los accionistas", fecha="20-1-2026", fuente="Netflix, carta a los accionistas, 20-01-2026", lineas=2),
    L_archivo(1520, 360, w=520, c=0),
    L_cifra("≈ 1.000 M", 1300, 760, p=2, tam=120, color="azul", fija=True),
    L_texto("de personas de audiencia, según la empresa", 1300, 860, p=2, dt=8)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=2, x=1000, y=560, z=1.0, dur=24)],
   clips=[PLAZA], fuente="Netflix, carta a los accionistas, 20-01-2026")

LZ(37, [(37, 0), (37, "Porque en lo que va")], [
    L_rotulo("Suscripciones de pago", 700, 170, tam=54, color="texto"),
    L_traza([[260, 860], [1560, 860]], w=3, color="texto", dur=16),
    L_traza([[400, 608], [1000, 320]], dt=10, w=6, color="rojo", dur=20),
    L_punto(400, 608, dt=8, color="texto", pulso=False), L_punto(1000, 320, dt=28, color="rojo"),
    L_rotulo("≈ 301 M", 400, 540, dt=8, tam=54), L_rotulo("> 325 M", 1000, 250, dt=28, tam=66, color="rojo"),
    L_rotulo("fin 2024", 400, 910, tam=40, color="texto"), L_rotulo("fin 2025", 1000, 910, tam=40, color="texto"),
    L_texto("eje recortado", 330, 960, a="i"),
    L_traza([[1000, 320], [1080, 320], [1110, 320], [1190, 320], [1220, 320], [1300, 320]], p=1, w=3, color="texto", dur=16),
    L_rotulo("?", 1400, 330, p=1, dt=10, tam=150, color="ama"),
    L_rotulo("2026", 1400, 910, p=1, tam=40, color="ama"),
    L_nota("no ha vuelto a dar el número", 1300, 520, p=1, dt=20, tam=48, color="ama"),
    L_foto("g_globo", 1720, 960, 300, dt=10)],
   cam=[dict(x=960, y=540, z=1.0), dict(p=1, x=1000, y=560, z=1.0, dur=24)],
   fuente="Netflix, carta a los accionistas, 20-01-2026")

LZ(38, [(38, 0), (38, "un doce por ciento"), (38, "Y su margen llegó"), (38, "Una parte del salto")], [
    L_rotulo("3.er trimestre de 2026", 500, 170, tam=56, color="ama"),
    L_cifra("≈ 11.070 M€", 500, 320, tam=110, color="tinta", fija=True, dt=4),
    L_texto("de ingresos en tres meses", 500, 410, dt=10),
    pil("+12 %", 500, 500, p=1, color="azul", tam=44),
    L_archivo(500, 790, w=460, c=0, dt=8),
    L_texto("margen operativo", 1300, 300, p=2),
    L_barra(1050, 420, 507, p=2, dt=4, color="texto", h=90, etiqueta="3T 2025", valor="28,2 %", tamE=34, tamV=56),
    L_barra(1050, 560, 623, p=2, dt=14, color="rojo", h=90, etiqueta="3T 2026", valor="34,6 %", tamE=34, tamV=56),
    L_nota("en parte, por gastos que cambiaron de trimestre", 1330, 720, p=3, tam=44, color="ama")],
   cam=[dict(x=920, y=500, z=1.0), dict(p=2, x=980, y=540, z=1.0, dur=24)],
   clips=[MESA], fuente="Netflix, carta del 3.er trimestre de 2026 · Advanced Television, 20-10-2026")

LZ(39, [(39, 0), (39, "un trece por ciento"), (39, "con un margen")], [
    L_rotulo("Previsión de ingresos", 960, 170, tam=56, color="texto"),
    L_barra(520, 330, 778, color="texto", h=100, dt=4, etiqueta="2025", valor="≈ 38.900 M€", tamE=36, tamV=60),
    L_barra(520, 480, 878, dt=16, color="rojo", h=100, etiqueta="2026 · previsión", valor="≈ 43.900 M€", tamE=36, tamV=60),
    pil("+13 %", 1180, 600, p=1, color="azul", tam=44),
    L_archivo(500, 810, w=460, c=0, dt=10),
    L_cifra("31,5 %", 1300, 790, p=2, tam=110, color="rojo", fija=True),
    L_texto("margen previsto para 2026", 1300, 890, p=2, dt=8)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=2, x=980, y=560, z=1.0, dur=24)],
   clips=[GRAFICO], fuente="Netflix, previsión 2026")

# ============================================================ parte 7: dificil de dejar
capitulo(40, 7, "Difícil *de dejar*", "Y aquí entra España", CALLE)

TC = geo(-3.70, 40.61, X0=40, Y0=150, K=80)
LZ(41, [(41, 0), (41, "Lo abrió en dos mil diecinueve"), (41, "En dos mil veintidós"), (41, "Hoy es su mayor")], [
    L_mapa_espana(X0=40, Y0=150, K=80, color="tinta", tierra=TIERRA),
    L_rotulo("2018", 1220, 260, a="i", tam=56, color="ama"),
    L_texto("primer centro de producción en Europa", 1220, 315, a="i", dt=6, color="tinta"),
    L_punto(*TC, p=1, color="rojo"),
    L_rotulo("Tres Cantos", TC[0] + 30, TC[1] - 50, a="i", p=1, dt=6, tam=46),
    L_rotulo("2019", 1220, 420, a="i", p=1, tam=56, color="ama"),
    L_texto("lo abre a las afueras de Madrid", 1220, 475, a="i", p=1, dt=6, color="tinta"),
    L_texto("Ciudad de la Tele · Grupo Secuoya", 1220, 520, a="i", p=1, dt=10),
    L_rotulo("2022", 1220, 620, a="i", p=2, tam=56, color="ama"),
    L_texto("de 5 a 10 platós, con postproducción", 1220, 675, a="i", p=2, dt=6, color="tinta"),
    L_rotulo("Hoy", 1220, 780, a="i", p=3, tam=56, color="rojo"),
    L_texto("su mayor superficie de rodaje en la UE", 1220, 835, a="i", p=3, dt=6, color="tinta"),
    L_archivo(1500, 1000, w=400, c=0, p=2, dt=10)],
   cam=[dict(x=960, y=560, z=0.96), dict(p=2, x=1010, y=580, z=0.94, dur=26)],
   clips=[OBRA], fuente="Netflix, notas de prensa")

T42 = pantalla(680, 900, 900)
LZ(42, [(42, 0), (42, "La casa de papel se estrenó"), (42, "Nétflix la compró")], [
    L_rotulo("La historia que mejor lo explica", 680, 130, tam=50, color="texto"),
    tele(680, 900, 900),
    L_titulo("La casa de papel", (T42[0] + T42[2]) / 2, (T42[1] + T42[3]) / 2, p=1, tam=84),
    pil("2017 · Antena 3", 1500, 400, p=1, dt=10, color="azul", tam=44),
    L_texto("audiencias flojas", 1500, 490, p=1, dt=16, color="tinta"),
    L_flecha([[1500, 550], [1500, 660]], p=2, w=5, color="texto"),
    pil("Netflix la compra", 1500, 730, p=2, dt=8, color="rojo", tam=48),
    L_texto("ese mismo año", 1500, 810, p=2, dt=14)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=2, x=1000, y=540, z=1.0, dur=24)],
   fuente="Variety")

LZ(43, [(43, 0), (43, "Era un récord"), (43, "Y en la lista histórica"), (44, 0)], [
    L_archivo(960, 210, w=380, c=0),
    L_cifra("34,3 M", 500, 470, tam=140, color="tinta", dt=4),
    L_texto("cuentas en su primera semana · parte 3", 500, 570, dt=10),
    pil("Récord de una serie de habla no inglesa", 500, 660, p=1, color="rojo", tam=30),
    L_cifra("106 M", 1420, 470, p=2, tam=140, color="rojo"),
    L_texto("visualizaciones · parte 4", 1420, 570, p=2, dt=8),
    L_titulo("El tipo de serie que hace que *no canceles*", 960, 850, p=3, tam=72, marca=3, dtMarca=12)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=3, x=960, y=580, z=1.0, dur=22)],
   clips=[ESTRELLAS], fuente="Variety · Netflix Top 10")

LZ(45, [(45, 0), (45, "Su codirector")], [
    pil("10 años en España", 680, 280, color="azul", tam=48),
    L_traza([[260, 400], [1100, 400]], w=4, color="texto", dur=20, dt=6),
    L_punto(300, 400, dt=6, color="texto", pulso=False), L_rotulo("2015", 300, 470, dt=6, tam=46, color="texto"),
    L_punto(1060, 400, dt=24, color="rojo"), L_rotulo("2025", 1060, 470, dt=24, tam=46, color="rojo"),
    L_cifra("> 1.000 M€", 680, 660, p=1, tam=130, color="rojo"),
    L_texto("de inversión en España, 2025–2028", 680, 760, p=1, dt=8, color="tinta"),
    L_texto("anunciada por su codirector, Ted Sarandos", 680, 810, p=1, dt=12),
    L_archivo(1500, 540, w=600, c=0, dt=8)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=1, x=960, y=560, z=1.0, dur=22)],
   clips=[PUERTO], fuente="Netflix · La Moncloa, 10-06-2025")

LZ(46, [(46, 0), (46, "Ha rodado"), (46, "Y en dos mil veinticuatro")], [
    L_archivo(560, 500, w=760, c=0),
    L_texto("según la propia empresa", 560, 780, dt=10),
    L_cifra("> 1.000", 1360, 260, tam=110, color="tinta"), L_texto("títulos españoles desde 2017", 1360, 350, dt=8),
    L_cifra("> 200", 1360, 520, p=1, tam=110, color="azul"), L_texto("municipios de rodaje", 1360, 610, p=1, dt=8),
    L_cifra("> 5.000 M", 1360, 780, p=2, tam=110, color="rojo"), L_texto("de horas vistas de títulos españoles en 2024", 1360, 870, p=2, dt=8)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=2, x=980, y=560, z=1.0, dur=24)],
   clips=[PUEBLO], fuente="Netflix, 10-06-2025")

TESELAS = [(650, 360, "Las chicas del cable"), (1150, 360, "Élite"), (650, 670, "Berlín"), (1150, 670, "La sociedad de la nieve")]
LZ(47, [(47, 0), (47, "O La sociedad")], [
    tele(900, 900, 1100),
    [L_mancha([[x - 235, y - 130], [x + 235, y - 130], [x + 235, y + 130], [x - 235, y + 130]], p=1 if j == 3 else 0, dt=8 + 6 * j,
              color="rojo" if j == 3 else TESELA) for j, (x, y, _) in enumerate(TESELAS)],
    [L_rotulo(t, x, y - (20 if j == 3 else 0), p=1 if j == 3 else 0, dt=12 + 6 * j, tam=26 if j == 3 else 28) for j, (x, y, t) in enumerate(TESELAS)],
    pil("12 Goyas", 1150, 720, p=1, dt=10, color="ama", tam=34),
    L_archivo(1680, 620, w=400, c=0, p=1, dt=6)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=1, x=1000, y=540, z=1.0, dur=20)],
   clips=[NIEVE], fuente="Netflix, 10-06-2025")

T48 = pantalla(1700, 940, 360)
LZ(48, [(48, 0), (48, "Un diez por ciento"), (48, "Una parte de cada euro")], [
    L_cifra("≈ 17.200 M€", 600, 300, tam=120, color="rojo", fija=True, dt=4),
    L_texto("en contenido en 2026, en todo el mundo · según Variety", 600, 400, dt=10),
    pil("+10 %", 600, 490, p=1, color="azul", tam=44),
    L_nota("una parte de cada euro que te suben…", 1300, 520, p=2, tam=48, color="ama"),
    L_foto("g_monedas", 1150, 960, 150, p=2, dt=6),
    L_flecha([[1260, 800], [1380, 740], [1500, 780]], p=2, dt=16, w=5, color="ama"),
    tele(1700, 940, 360, p=2, dt=20),
    L_rotulo("Series", (T48[0] + T48[2]) / 2, (T48[1] + T48[3]) / 2, p=2, dt=30, tam=44)],
   cam=[dict(x=900, y=480, z=1.0), dict(p=2, x=1040, y=600, z=1.0, dur=26)],
   fuente="Variety")

# ============================================================ parte 8: la compra que no hizo
capitulo(49, 8, "La compra *que no hizo*", "Con toda esa caja", TORRES)

LZ(50, [(50, 0), (50, "Unos setenta")], [
    L_recorte("Netflix acuerda comprar los estudios y la plataforma de Warner Bros. Discovery, *incluido HBO Max*", 760, 420, w=1100, tam=54,
              marca=0, dtMarca=70, rot=-1.0, cabecera="Problemas Millonarios · Hemeroteca", fecha="5-12-2025", fuente="CNBC", lineas=2),
    L_cifra("≈ 71.400 M€", 760, 820, p=1, tam=130, color="rojo", fija=True),
    L_archivo(1600, 760, w=440, c=0, dt=10)],
   cam=[dict(x=960, y=500, z=1.0), dict(p=1, x=980, y=560, z=1.0, dur=22)],
   clips=[MESA], fuente="CNBC")

LZ(51, [(51, 0), (51, "Paramáunt Scáidans"), (51, "Y el veintiséis de febrero"), (51, "Dijo que")], [
    L_rotulo("Pero apareció otro comprador", 960, 130, tam=56, color="texto"),
    L_traza([[960, 210], [960, 640]], w=3, color="texto", dur=20),
    pil("Netflix", 560, 260, color="rojo", tam=46),
    pil("Paramount Skydance", 1360, 260, p=1, color="azul", tam=46),
    L_texto("ofrece más por cada acción", 1360, 340, p=1, dt=8, color="tinta"),
    L_archivo(1360, 520, w=420, c=0, p=1, dt=10),
    L_rotulo("26-2-2026", 560, 420, p=2, tam=60),
    pil("Se retira", 560, 520, p=2, dt=8, color="ama", tam=46),
    L_recorte("A ese precio, la compra ya no tenía *sentido financiero*", 960, 820, p=3, w=1000, tam=50, marca=3, dtMarca=40,
              rot=-0.8, cabecera="Netflix, al retirarse", fecha="26-2-2026", fuente="NPR, 26-02-2026", lineas=1)],
   cam=[dict(x=960, y=460, z=1.0), dict(p=3, x=960, y=580, z=1.0, dur=24)],
   clips=[SKYLINE], fuente="NPR, 26-02-2026")

LZ(52, [(52, 0), (52, "Más de noventa")], [
    L_rotulo("La operación", 960, 190, tam=56, color="texto"),
    L_barra(520, 400, 714, color="texto", h=100, dt=4, etiqueta="Netflix ofrecía", valor="≈ 71.400 M€", tamE=36, tamV=60),
    L_barra(520, 580, 940, p=1, color="rojo", h=100, etiqueta="Paramount pagó", valor="> 94.000 M€", tamE=36, tamV=60),
    L_texto("cierra la compra en octubre de 2026", 990, 690, p=1, dt=10),
    L_foto("g_escritura", 1500, 1000, 380, dt=10)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=1, x=980, y=560, z=1.0, dur=20)],
   fuente="CNBC · NPR · cambio nuestro")

# ============================================================ cierre
abre(53, [(53, 0)], LLUVIA, extra=[
    L_texto("Así que…", 124, 700, a="i", color="blanco", fijo=True, sombra=True, dt=4),
    L_titulo("¿Prohibir, subir precios… y tener *más suscriptores que nunca*?", 116, 850, a="i", tam=84, ancho=1500,
             color="blanco", sombra=True, fijo=True, dt=10, marca=0, dtMarca=40)])

T54 = pantalla(960, 1000, 1300)
REC = [(660, 340, "Quien compartía, paga", "+13,1 M", "4.º trim. 2023", "tinta"),
       (1260, 340, "Plan con anuncios", "94 M", "usuarios al mes, mayo de 2025", "azul"),
       (660, 750, "Cada subida, en series", "≈ 17.200 M€", "contenido en 2026", "rojo"),
       (1260, 750, "Cuánto paga cada uno", "29,5 %", "margen operativo de 2025", "ama")]
LZ(54, [(54, 0), (54, "Porque quien no quiere"), (54, "Porque cada subida"), (54, "Y porque dejó")], [
    tele(960, 1000, 1300),
    sum([[L_mancha([[x - 280, y - 185], [x + 280, y - 185], [x + 280, y + 185], [x - 280, y + 185]], p=j, dt=4, color=TESELA),
      L_rotulo(t, x, y - 100, p=j, dt=8, tam=30, color="texto"),
      L_cifra(c, x, y + 10, p=j, dt=12, tam=80, color=k, fija=True),
      L_texto(s, x, y + 110, p=j, dt=16)] for j, (x, y, t, c, s, k) in enumerate(REC)], [])],
   cam=[dict(x=960, y=530, z=0.97), dict(p=3, x=960, y=550, z=1.02, dur=60)],
   fuente="CNBC · Axios · Variety · Netflix, resultados 2025")

LZ(55, [(55, 0), (55, "Nétflix cobra")], [
    L_traza([[960, 140], [960, 940]], w=3, color="texto", dur=20),
    pil("Blockbuster", 520, 190, color="rojo", tam=48),
    L_archivo(520, 450, w=600, c=0, dt=6),
    L_texto("castigaba a clientes", 520, 690, dt=10, color="tinta"),
    L_texto("que podían irse a otra tienda", 520, 740, dt=14, color="tinta"),
    pil("Netflix", 1400, 190, p=1, color="azul", tam=48),
    L_archivo(1400, 450, w=600, c=1, p=1, dt=6),
    L_texto("cobra a clientes", 1400, 690, p=1, dt=10, color="tinta"),
    L_texto("que no quieren irse", 1400, 740, p=1, dt=14, color="rojo")],
   cam=[dict(x=960, y=480, z=1.0), dict(p=1, x=980, y=500, z=1.0, dur=20)],
   clips=[ESTANTE, (ESPERA, 1)])

LZ(56, [(56, 0), (56, "Veinticinco años")], [
    L_rotulo("2000", 520, 200, tam=64, color="ama"),
    L_cifra("≈ 54 M€", 520, 380, tam=120, color="tinta", fija=True, dt=4),
    raya(300, 740, 380, 0, dt=40),
    L_texto("Blockbuster no compra Netflix", 520, 490, dt=10),
    L_foto("g_escritura", 520, 880, 440, dt=12),
    L_rotulo("2026", 1400, 200, p=1, tam=64, color="ama"),
    L_cifra("≈ 71.400 M€", 1400, 380, p=1, tam=110, color="tinta", fija=True, dt=4),
    raya(1110, 1690, 380, 1, dt=40),
    L_texto("Netflix no compra Warner", 1400, 490, p=1, dt=10),
    L_nota("no le compensaba", 1400, 600, p=1, dt=50, tam=56, color="ama"),
    L_foto("g_escritura", 1400, 880, 440, p=1, dt=12)],
   cam=[dict(x=960, y=520, z=1.0), dict(p=1, x=980, y=540, z=1.0, dur=20)],
   fuente="Variety, 2013 · CNBC · NPR, 26-02-2026")

abre(57, [(57, 0), (57, "Según uno de sus fundadores"), (57, "Tú la pagas")], SUSCR, extra=[
    L_rotulo("Acuérdate de aquella reunión en Dallas", 120, 820, a="i", tam=54, color="blanco", fijo=True, sombra=True, dt=6, sale=2),
    L_texto("según uno de sus fundadores, Blockbuster se rio de la idea", 124, 900, a="i", color="blanco", fijo=True, sombra=True, p=1, sale=2),
    L_titulo("Tú la pagas *cada mes*", 116, 900, a="i", tam=120, color="blanco", sombra=True, fijo=True, p=2, marca=2, dtMarca=20)])

if __name__ == "__main__":
    G.escribe("NETFLIX")
