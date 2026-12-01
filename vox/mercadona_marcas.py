"""Guion tecnico de «Por que Mercadona quito marcas de siempre de sus estanterias» — planos libres, estilo «lineal».

    python mercadona_marcas.py            -> vox/mercadona_marcas.spec.json

Se escribe por PARRAFOS de la locucion (MERCADONA_MARCAS/locucion.txt). Fuentes: config/guion_mercadona_marcas.md.
Estilo propio (ver vox/estilos.md): titulos en Poppins (sin serif), palabra clave subrayada en verde,
cortina vertical en las cartelas, numero de capitulo en contorno, acabado calido, y como piezas de la casa
la estanteria que se vacia, los trazos y las notas a mano.
"""
from planos import *

MARCA = {"nombre": "MERCADONA", "color": "#0A8F4E", "claro": "#E3F6EB", "oscuro": "#06341F", "acento": "#3DDC84"}
ESTILO = {"nombre": "lineal", "fuentes": {"M Serif": "Poppins-Bold.ttf"}, "trans": "cortina",
          "colores": ["#0A8F4E", "#F4F5F7", "#3DDC84", "#0B0C10", "#0A8F4E"], "resalta": "subraya", "tinta": "#3DDC84",
          "cartela": "contorno", "grano": 0.2, "vineta": 0.36, "filtro": "sepia(0.06) saturate(1.06)"}
G = Guion("mercadona_marcas", MARCA, medios=["parallax2/proyecto/stock_mercadona", "vox/media/mercadona_fuera", "vox/media/lidl_mercadona"], estilo=ESTILO)
P = por_parrafos(G, "MERCADONA_MARCAS")

PAS, SAL, ME, ME2, MESA = "supermarket_aisle_shelves", "hacendado_sauces", "mercadona_store_facade_street", "mercadona_sign_pylon", "calculator_papers"
FAB, ENV, LOG, GOB, REU = "food_factory_conveyor", "packaging_conveyor", "mercadona_logistics_center", "government_building", "elderly_people_meeting"
AM, ROJO = "#FFD95A", "#FF4D3D"
MARCAS6 = [dict(src="g_crema_pan", w=300), dict(src="g_atun", w=150), dict(src="g_zumo_cafe", w=260), dict(src="g_fregona", w=150)]

# =============================================================== GANCHO
P(0, [(0, 0), (0, 2), (0, 4), (0, 6), (0, 7)], [
    hoja(2009), tit("Vas a *Mercadona*", 330, 160, a="i", tam=84),
    lineal(960, 160, [[dict(src="g_crema_pan", w=330, quita=1), dict(src="g_atun", w=170, quita=2), dict(src="g_zumo_cafe", w=280, quita=3), dict(src="g_fregona", w=170, quita=3, dt=8)]], w=1560, alto=560, hueco="NO ESTÁ", tamHueco=40),
    nota("Nocilla, Calvo, Bimbo, Don Simón, Bonka, Vileda…", 960, 900, p=4, tam=66)], fuente="DARetail, 22-1-2009 · PuroMarketing, 27-1-2009", clips=[PAS], luz=0.45)
P(1, [(1, 0), (1, 1)], [
    im("g_abarrotado", 560, 1040, 860), dato("≈ 800", 1420, 330, "productos fuera en pocos meses", tam=230, color="rojo", maxPie=700),
    dato("≈ 1.000", 1420, 700, "al final", p=1, tam=170, color="ambar")], fuente="Mercadona, enero de 2009 · caso UPF-ESADE", clips=[SAL], luz=0.4)
P(2, [(2, 0), (2, 1)], [tit("Para un manual de marketing, *un suicidio*", y=110, tam=84), im("g_cesta", 960, 1060, 620), nota("¡en plena crisis!", 1500, 420, p=1, tam=90, color=ROJO)], clips=[ME], luz=0.4)
P(3, [(3, 0), (3, 1)], [
    dato("+100.000", 960, 420, "clientes nuevos", tam=280, color="verde"), sello("AL DÍA", 960, 790, p=1, tam=110, color=AM),
    eti("Según la propia empresa", 960, 930, p=1, tam=30)], fuente="caso UPF-ESADE con datos de Mercadona, 2010", clips=[ME2], luz=0.35)
P(4, [(4, 0), (4, 1), (4, 2), (4, 3)], [
    linea("¿Por qué lo hizo?", 300, 300, tam=74), linea("¿Le salió bien?", 300, 460, p=1, tam=74), linea("¿Lo ha vuelto a hacer?", 300, 620, p=2, tam=74),
    circulo(960, 800, 900, 170, p=3, color="#3DDC84"), tit("Casi la mitad de *tu compra*", y=800, p=3, tam=70)], clips=[PAS], luz=0.35, trans=True)

# =============================================================== 1
G.cap(5, 1, "Perseguir *el céntimo*", "La crisis de 2008", clips=[ME], el="g_moneda", ew=420, ex=1560, ey=900, nx=1340)
P((5, 1), [(5, 1), (5, 2)], [
    hoja(2008), tit("Otoño", 330, 160, a="i", tam=96), chip("Cae Lehman Brothers", 640, 360, color="rojo", tam=56),
    chip("El paro se dispara", 1180, 500, p=1, color="humo", tam=56), chip("Cada euro cuenta", 860, 640, p=2, color="ambar", tam=56)], clips=[MESA], luz=0.35)
P(6, [(6, 0), (6, "esta crisis")], [
    im("g_roig", 420, 1100, 560), tit("Juan Roig", 820, 180, a="i", tam=90), eti("Presidente de Mercadona", 824, 250, a="i", tam=28),
    cita("«La tercera guerra mundial, pero sin balas»", 820, 380, 1000, p=1, tam=84)], fuente="Público, «Perlas de Juan Roig»", clips=[ME2], luz=0.3)
P(7, [(7, 0), (7, 1), (7, "por la alcantarilla")], [
    tit("Bajar precios *sin perder dinero*", y=110, tam=84), im("g_monedas", 560, 1060, 300, p=1),
    nota("costes «por la alcantarilla»", 1180, 600, p=2, tam=84, color=AM)], clips=[MESA], luz=0.35)
P(8, [(8, 0), (8, 1)], [
    im("g_moneda", 520, 700, 360), tit("1 céntimo menos por producto", 1260, 330, tam=70, max=1000),
    flecha(760, 560, 960, 560, p=1), dato("100 M€", 1300, 600, "para Mercadona", p=1, tam=220, color="verde")], fuente="Juan Roig, 4-3-2010", clips=[ENV], luz=0.35)
P(9, [(9, 0), (9, "perseguir"), (9, "Y los encontraron")], [
    tit("El lema del año siguiente", y=110, tam=80), detras("«perseguir el céntimo»", 960, 480, p=1, tam=150, color="#3DDC84"), nota("en sitios que nadie miraba", 960, 780, p=2, tam=80)],
    fuente="caso UPF-ESADE", clips=[LOG], luz=0.35)
P(10, [(10, 0), (10, "Las latas"), (10, "La fruta"), (10, "Todo son")], [
    im("g_leche", 300, 900, 230), dato("2,6 M€", 300, 280, "leche sin papel satinado", tam=110, color="verde", maxPie=440),
    im("g_atun", 960, 900, 240, p=1, gris=1), dato("1,5 M€", 960, 280, "latas sin pintar", p=1, tam=110, color="verde"),
    im("g_cesta", 1620, 920, 420, p=2), chip("Fruta a granel", 1620, 300, p=2, color="ambar", tam=48),
    eti("Al año · datos de Mercadona", 960, 1010, p=3, tam=28)], fuente="caso UPF-ESADE, 2010", clips=[FAB], luz=0.35)
P(11, [(11, 0), (11, 1), (11, "hasta")], [
    dato("−10 %", 560, 380, "el carro", tam=230, color="verde"), dato("−16 %", 1360, 380, "el beneficio de 2009", p=1, tam=230, color="rojo"),
    dato("270 M€", 1360, 720, p=2, tam=130, color="blanco")], fuente="Libertad Digital, 4-3-2010", clips=[ME], luz=0.35)
P(12, [(12, 0), (12, 1)], [tit("El céntimo más grande", y=110, tam=84), im("g_lineal", 960, 1060, 1000, p=1), circulo(960, 640, 1100, 640, p=1, dt=10, color=AM), nota("estaba aquí", 1640, 300, p=1, dt=20, tam=84, color=AM)], clips=[PAS], luz=0.4, trans=True)

# =============================================================== 2
G.cap(13, 2, "Dieciocho *guantes*", "Demasiado de todo", clips=[PAS], el="g_abarrotado", ew=620, ex=1560, ey=1020, nx=1300)
P((13, 1), [(13, 1), (13, 2)], [
    dato("9.000", 960, 300, "referencias en 2008", tam=240, color="blanco", desde=0),
    par("Una referencia = cada producto distinto. *Natural* o *de fresa*. *Pack de 4* o *de 8*.", 360, 600, 1200, p=1, tam=58)], clips=[PAS], luz=0.35)
P(14, [(14, 0), (14, 1), (14, "En zumos"), (14, "En postres"), (14, "En guantes")], [
    im("g_abarrotado", 560, 1060, 780, p=1), eti("Caso UPF-ESADE con datos de Mercadona", 1340, 160, tam=28),
    dato("115", 1340, 340, "zumos distintos", p=2, tam=150, color="ambar"), dato("250", 1340, 600, "postres lácteos", p=3, tam=150, color="ambar"),
    dato("18", 1340, 860, "guantes de cocina", p=4, tam=150, color="rojo")], fuente="Amat y Valls, Revista de Contabilidad y Dirección, 2010", clips=[PAS], luz=0.35)
P(15, [(15, 0)], [detras("18", 960, 520, tam=640, color=ROJO), tit("guantes de cocina", y=900, tam=90), nota("¿de verdad?", 1520, 300, tam=100)], clips=[SAL], luz=0.3)
P(16, [(16, 0), (16, "pedirlo"), (16, "almacenarlo"), (16, "colocarlo"), (16, "Y muchos")], [
    tit("Cada producto cuesta", y=110, tam=84),
    chip("Un hueco", 420, 320, tam=50, color="humo"), chip("Pedirlo", 900, 320, p=1, tam=50, color="humo"), chip("Almacenarlo", 1430, 320, p=2, tam=50, color="humo"),
    chip("Colocarlo", 640, 470, p=3, tam=50, color="humo"), chip("Que no caduque", 1200, 470, p=3, dt=8, tam=50, color="humo"),
    sello("Y muchos casi no se vendían", 960, 720, p=4, tam=58, color=ROJO)], clips=[LOG], luz=0.35)
P(17, [(17, 0), (17, "Rotación"), (17, "Duplicidad"), (17, "Y necesidad")], [
    tit("Tres filtros", y=110, tam=96),
    linea("*Rotación*: cuánto se vende", 380, 330, p=1, tam=64), linea("*Duplicidad*: si otro hace lo mismo", 380, 490, p=2, tam=64),
    linea("*Necesidad*: si de verdad hace falta", 380, 650, p=3, tam=64)], fuente="DARetail, 22-1-2009", clips=[MESA], luz=0.35)
P(18, [(18, 0), (18, "De las primeras"), (18, "La mitad")], [
    tit("El dato que casi nadie cuenta", y=110, tam=80),
    reparto(260, 380, 1400, [dict(v=400, t="400 de marcas ajenas", color="humo"), dict(v=400, t="400 de sus propias marcas", color="verde")], p=1),
    im("g_blancos", 960, 1020, 900, p=2), sello("La mitad, suyas", 960, 600, p=2, tam=70, color=AM)], fuente="Mercadona, vía MarketingDirecto, 23-2-2009", clips=[ENV], luz=0.35)
P(19, [(19, 0), (19, "Fue una guerra"), (19, "Lo que pasa")], [
    chip("No contra las marcas", 600, 330, color="humo", tam=60), chip("Contra el exceso", 1300, 460, p=1, color="verde", tam=72),
    im("g_tomates6", 960, 1050, 760, p=2), nota("pero se notaron las que todos conocían", 960, 660, p=2, tam=70, color=AM)], clips=[PAS], luz=0.35)
P(20, [(20, 0), (20, "Con unos ocho mil")], [
    dato("+1.000.000", 560, 380, "productos de alimentación en España", tam=150, color="blanco", maxPie=760),
    dato("≈ 8.000", 1400, 380, "«cubren de sobra» al cliente", p=1, tam=170, color="verde", maxPie=700),
    im("g_lineal", 1400, 1060, 620, p=1)], fuente="caso UPF-ESADE, 2010", clips=[ME2], luz=0.35, trans=True)

# =============================================================== 3
G.cap(21, 3, "La guerra *de las marcas*", "2009", clips=[ME], el="g_tele", ew=640, ex=1520, ey=900, nx=1330)
P(22, [(22, 0), (22, 1), (22, "Según")], [
    im("g_fabrica", 520, 1040, 720), tit("Salir de Mercadona…", 1000, 200, a="i", tam=80),
    dato("≈ 1 de cada 4", 1380, 440, "compras del país", p=1, tam=130, color="ambar"),
    sello("Muchos calcularon −50 %", 1380, 740, p=2, tam=54, color=ROJO)], fuente="CNC 2011 · DARetail, 22-1-2009", clips=[FAB], luz=0.35)
P(23, [(23, 0), (23, 1)], [
    hoja(2009), chip("Promarca", 520, 300, color="azul", tam=72),
    dato("36", 600, 600, "marcas juntas", p=1, tam=200, color="blanco"), dato("7", 1150, 600, "anuncios de TV", p=1, dt=8, tam=200, color="blanco"),
    dato("4", 1600, 600, "de prensa", p=1, dt=16, tam=200, color="blanco")], fuente="PuroMarketing, 31-7-2009", clips=[REU], luz=0.35)
P(24, [(24, 0), (24, "Y hasta"), (24, "Cuatro")], [
    im("g_tele", 1180, 960, 980), chip("Danone: «no fabricamos para otras marcas»", 640, 220, color="azul", tam=46),
    nota("«creemos en las marcas»", 1180, 560, p=2, tam=84, color="#0B0C10", rot=-2), eti("Las televisiones también", 1180, 1010, p=1, tam=30)], fuente="El Temps, 14-4-2009", clips=[ME], luz=0.3)
P(25, [(25, 0), (25, "Que no")], [
    im("g_aceite", 480, 1040, 160), im("g_aceite", 640, 1060, 170, dt=4), im("g_aceite", 800, 1040, 160, dt=8),
    dato("30-40", 1350, 380, "aceites, decían las rivales", tam=200, color="ambar"), chip("«Que no nos comparen»", 1350, 700, p=1, color="humo", tam=52)],
    fuente="ANGED, revista Agricultura, abril de 2009", clips=[SAL], luz=0.35)
P(26, [(26, 0), (26, "Carrefur"), (26, "Bon Préu")], [
    im("g_super_c", 500, 900, 700, p=1), sello("Marca propia ≤ 25 %", 500, 300, p=1, tam=56, color=AM),
    chip("Bon Preu: «nunca retiraremos primeras marcas»", 1300, 600, p=2, color="rojo", tam=44)], fuente="El Temps, 14-4-2009", clips=[ME2], luz=0.35)
P(27, [(27, 0), (27, "Aguantó"), (27, "Las quejas")], [
    tit("Un precedente", y=110, tam=90), eti("Según El Temps", 960, 190, tam=28),
    chip("Carrefour quita Coca-Cola", 960, 340, color="rojo", tam=58), dato("15 días", 960, 580, p=1, tam=220, color="ambar"), nota("y la devolvió", 1400, 820, p=2, tam=84)], clips=[PAS], luz=0.35)
P(28, [(28, 0), (28, "Mercadona dice")], [
    tit("Algunos proveedores *se fueron*", y=110, tam=84), chip("Dulcesol, 2009", 960, 320, color="humo", tam=56),
    cita("«Nos pedía ser interproveedor en exclusiva»", 260, 450, 1400, tam=62), chip("Mercadona: ya no la exige", 960, 820, p=1, color="verde", tam=50)], fuente="La Marea, 9-12-2015", clips=[FAB], luz=0.35)
P(29, [(29, 0), (29, 2), (29, "Pero según")], [
    tit("¿Y los clientes?", y=110, tam=96), nota("algún cliente perdido", 600, 360, p=1, tam=84, color=ROJO),
    dato("+10 %", 640, 640, "sus marcas", p=2, tam=190, color="verde"), dato("−4,1 %", 1320, 640, "las de fabricante", p=2, dt=8, tam=190, color="rojo"),
    eti("Según El Temps, 14-4-2009", 960, 900, p=2, tam=28)], fuente="caso UPF-ESADE · El Temps", clips=[ME], luz=0.35)
P(30, [(30, 0), (30, 1), (30, "No dijo")], [
    hoja(2009), lineal(960, 240, [[dict(src="g_crema_pan", w=300, quita=0, dt=-40), dict(src="g_atun", w=150, quita=0, dt=-40, vuelve=1), dict(src="g_zumo_cafe", w=260, quita=0, dt=-40), dict(src="g_fregona", w=150, quita=0, dt=-40)]], w=1400, alto=520, hueco=""),
    dato("≈ 50", 1500, 260, "vuelven", p=1, tam=150, color="verde"), chip("¿Cuáles? No lo dijo", 960, 900, p=2, color="humo", tam=50)], fuente="Cinco Días, 19-10-2009", clips=[PAS], luz=0.35)
P(31, [(31, 0), (31, 1), (31, "Y Mercadona")], [
    rejilla(100, 20, 500, 260, s=44, marcados=5, pm=1, color="humo", color2="verde"),
    dato("5 de cada 100", 960, 820, p=1, tam=130, color="verde"), sello("Sin cambio de estrategia", 1560, 420, p=2, tam=48, color=AM)], clips=[MESA], luz=0.3)
P(32, [(32, 0), (32, 1)], [detras("EXCEPCIÓN", 960, 500, tam=260, color="#3DDC84"), tit("No era una marcha atrás", y=860, tam=84)], clips=[ME2], luz=0.3, trans=True)

# =============================================================== 4
G.cap(33, 4, "El *portero*", "Quién controla la puerta", clips=[GOB], el="g_cordon", ew=820, ex=1470, ey=1000, nx=1330)
P((33, "hay que leer"), [(33, "hay que leer")], [hoja(2011), chip("Comisión Nacional de la Competencia", 960, 330, color="azul", tam=60), tit("Un informe sobre fabricantes y súper", y=520, tam=72)], fuente="CNC, informe de 5-10-2011", clips=[GOB], luz=0.35)
P(34, [(34, 0), (34, 1)], [sello("No es una sanción", 960, 380, tam=90, color=AM), linea("Un estudio del sector", 640, 620, p=1, tam=64)], clips=[GOB], luz=0.3)
P(35, [(35, 0), (35, "Los economistas"), (35, "En inglés")], [im("g_cordon", 960, 1040, 1000, p=1), detras("EL PORTERO", 960, 400, p=1, tam=200, color="#3DDC84"), nota("gatekeeper", 1480, 180, p=2, tam=90)], clips=[ME], luz=0.3)
P(36, [(36, 0), (36, "Pero para la marca"), (36, "La fuerza")], [
    tit("Quitar una marca…", y=110, tam=84),
    chip("Al súper: le cuesta poco", 560, 330, color="verde", tam=54), chip("A la marca: pierde muchísimo", 1340, 480, p=1, color="rojo", tam=54),
    im("g_cordon", 960, 1060, 640, p=2), nota("el que controla la puerta", 960, 690, p=2, tam=76)], fuente="CNC, 2011", clips=[PAS], luz=0.35)
P(37, [(37, 0), (37, "Y su marca")], [
    dato("24,2 %", 560, 420, "de las ventas de los grandes grupos, 2009", tam=210, color="verde", maxPie=760),
    dato("38 %", 1400, 420, "de lo que vendía era marca propia", p=1, tam=210, color="ambar", maxPie=760)], fuente="CNC, informe de 5-10-2011", clips=[ME2], luz=0.35)
P(38, [(38, 0), (38, "Sus marcas"), (38, "Y desde el año"), (38, "En dos mil diez"), (38, "Casa Tarradellas")], [
    tit("La otra mitad del plan", y=110, tam=84),
    chip("Hacendado", 360, 290, p=1, color="verde", tam=48), chip("Bosque Verde", 780, 290, p=1, dt=5, color="verde", tam=48),
    chip("Deliplus", 1180, 290, p=1, dt=10, color="verde", tam=48), chip("Compy", 1520, 290, p=1, dt=15, color="verde", tam=48), eti("desde 1996", 960, 380, p=1, tam=30),
    im("g_fabrica", 560, 1040, 640, p=2), dato("103", 1380, 640, "interproveedores en 2010", p=3, tam=170, color="blanco"),
    chip("Tarradellas: pizzas y fuet", 1380, 900, p=4, color="ambar", tam=44)], fuente="caso UPF-ESADE, 2010", clips=[FAB], luz=0.35)
P(39, [(39, 0), (39, "Siro"), (39, "En dos mil veintidós")], [
    tit("Depender *del portero*", y=110, tam=90), chip("Siro: galletas y pasta", 600, 300, p=1, color="humo", tam=50),
    dato("69 %", 600, 600, "de lo que facturaba, de Mercadona (2020)", p=1, tam=230, color="rojo", maxPie=700),
    hoja(2022, x=1200, y=520), linea("Crisis y fondos de inversión", 1080, 700, p=2, tam=52)], fuente="Emprendedores · prensa económica", clips=[FAB], luz=0.35, trans=True)

# =============================================================== 5
G.cap(40, 5, "Nunca *terminó*", "2022-2026", clips=[PAS], el="g_sobre", ew=640, ex=1500, ey=900, nx=1330)
P(41, [(41, 0), (41, "Y Juan Roch")], [
    hoja(2022), dato("+800", 960, 380, "referencias fuera, otra vez", tam=260, color="rojo"),
    cita("«Nos llevamos muchísimos enfados y cabreos»", 300, 640, 1400, p=1, tam=64)], fuente="Valencia Plaza, 14-3-2023", clips=[PAS], luz=0.35)
P(42, [(42, 0), (42, 1)], [tit("Un solo tamaño", y=110, tam=96), chip("2-3 tamaños de cada cosa", 640, 360, color="humo", tam=52), sello("Azúcar: solo 1 kg", 1240, 560, p=1, tam=80, color=AM)], clips=[SAL], luz=0.35)
P(43, [(43, 0), (43, "Roch confesó"), (43, "Vendían"), (43, "Ni el producto")], [
    im("g_roig", 360, 1100, 460), im("g_sobre", 1420, 1060, 520, p=1, rot=-6),
    cita("«…que solo consumía yo»", 700, 200, 1100, p=1, tam=70), dato("< 1", 960, 560, "sobre al día por tienda", p=2, tam=150, color="rojo"),
    nota("ni el del presidente", 960, 860, p=3, tam=80)], fuente="Valencia Plaza, 14-3-2023", clips=[ME2], luz=0.3)
P(44, [(44, 0), (44, "Salió"), (44, "A cambio"), (44, "Su presidente")], [
    hoja(2024), chip("Leche Pascual", 520, 310, color="azul", tam=60), im("g_leche", 640, 1030, 300),
    chip("Solo Burgos y Segovia", 1300, 330, p=1, color="humo", tam=50), chip("Hace bebidas vegetales para Hacendado", 1300, 480, p=2, color="verde", tam=44),
    cita("«No quería depender excesivamente de nadie»", 1000, 640, 860, p=3, tam=52)], fuente="The Objective, 15-3-2024 · El Independiente, 17-4-2024", clips=[ME], luz=0.35)
P(45, [(45, 0), (45, "En Mercadona"), (45, "Con su propia")], [
    tit("Mismo fabricante, *otra marca*", y=110, tam=84), chip("PepsiCo · un aperitivo estrella", 960, 250, color="azul", tam=48),
    ticket(360, 360, [dict(t="1 kg, marca Hacendado", v=["5,33 €"], gana=0, p=1), dict(t="1 kg, su marca, otras cadenas", v=["≈ 13 €"], pierde=0, p=2)], w=1200, tam=46, rot=-1)],
    fuente="Alimarket, 8-1-2024", clips=[ENV], luz=0.35)
P(46, [(46, 0), (46, "Ninguna")], [
    tit("Marcas de fabricante en el lineal, en seis años", y=110, tam=70),
    col("−45 %", 360, 950, 560, "Mercadona", color="rojo", w=240, tam=80), col("−42 %", 700, 950, 523, "Día", color="humo", w=240, tam=80),
    col("−31 %", 1040, 950, 386, "Eroski", color="humo", w=240, tam=80), col("−23 %", 1380, 950, 286, "Alcampo", color="humo", w=240, tam=80),
    col("−20 %", 1720, 950, 249, "Carrefour", color="humo", w=240, tam=80)], fuente="Kantar, vía El Cronista y elEconomista, 2024", clips=[PAS], luz=0.3, trans=True)

# =============================================================== CIERRE
G.cap(47, 6, "Ocho mil, *otra vez*", "Lo que cambió", clips=[ME], el="g_blancos", ew=760, ex=1450, ey=1000, nx=1330)
P(48, [(48, 0), (48, 1), (48, 2)], [
    dato("≈ 8.000", 560, 420, "2009", tam=200, color="blanco"), dato("≈ 8.000", 1360, 420, "2025", p=1, tam=200, color="verde"),
    sello("La misma estantería", 960, 760, p=2, tam=70, color=AM)], fuente="caso UPF-ESADE · Memoria de Mercadona 2025", clips=[PAS], luz=0.35)
P(49, [(49, 0), (49, "En dos mil diez"), (49, "En dos mil veinticinco")], [
    tit("Marca propia en las ventas de Mercadona", y=110, tam=70),
    col("38 %", 700, 950, 300, "2010", p=1, color="humo", w=320, tam=100), col("77,8 %", 1220, 950, 620, "2025", p=2, color="verde", w=320, tam=100)],
    fuente="CNC 2011 · Worldpanel 2025", clips=[SAL], luz=0.3)
P(50, [(50, 0), (50, "Hoy es"), (50, "Y si cuentas")], [
    tit("Marca blanca en España", y=110, tam=84),
    serie(300, 880, 1100, 560, [dict(v=[29.5, 32.4, 45.6], color="verde", t="45,6 %")], ejes=["2008", "2009", "2025"], maximo=50, p=1, dur=60),
    sello("En productos: más de la mitad", 760, 300, p=2, tam=48, color=AM)], fuente="Nielsen vía ACES · Worldpanel 2026 · PLMA-NielsenIQ", clips=[SAL], luz=0.3)
P(51, [(51, 0), (51, "Mercadona tiene"), (51, "El año pasado"), (51, "Pero la última")], [
    tit("¿Quién decide qué entra?", y=110, tam=90), dato("20", 500, 420, "centros de coinnovación", p=1, tam=200, color="verde"),
    dato("8.500", 1400, 420, "sesiones con clientes en 2025", p=2, tam=170, color="blanco"), sello("La última palabra: la empresa", 960, 760, p=3, tam=60, color=AM)],
    fuente="Memoria de Mercadona 2025", clips=[REU], luz=0.35)
P(52, [(52, 0), (52, "y ganó")], [
    im("g_super_m", 560, 1000, 820), dato("41.858 M€", 1380, 360, "ventas en 2025", tam=160, color="blanco"),
    dato("1.729 M€", 1380, 680, "de beneficio, récord", p=1, tam=160, color="verde")], fuente="Mercadona, resultados de 2025", clips=[ME], luz=0.4)
P(53, [(53, 0), (53, "En los productos"), (53, "La marca es")], [
    tit("Mira la *etiqueta*", y=110, tam=96), im("g_tomate1", 760, 1000, 340, p=1),
    circulo(760, 760, 300, 120, p=1, dt=10, color=AM), nota("aquí pone quién lo fabrica", 1340, 520, p=1, dt=20, tam=72), chip("Muchas veces, una empresa grande y conocida", 1240, 860, p=2, color="verde", tam=42)],
    fuente="Memoria de Mercadona 2025", clips=[SAL], luz=0.35)
P(54, [(54, 0), (54, "Porque cada"), (54, "Porque con menos"), (54, "Y porque")], [
    tit("¿Por qué quitó las marcas de siempre?", y=110, tam=76),
    linea("Cada producto que no se vende *cuesta dinero*", 300, 330, p=1, tam=58), linea("Con menos productos se compra *más barato*", 300, 480, p=2, tam=58),
    linea("Y el portero *decide quién entra*", 300, 630, p=3, tam=58), im("g_cordon", 1600, 1060, 420, p=3)], clips=[PAS], luz=0.3)
P(55, [(55, 0), (55, "no es elegir"), (55, "Es acertar")], [
    im("g_roig", 420, 1100, 560), hoja(2026, x=900, y=180),
    cita("«El cliente, lo que tiene que hacer, no es elegir»", 820, 360, 1000, p=1, tam=72), detras("ES ACERTAR", 1300, 800, p=2, tam=150, color="#3DDC84")],
    fuente="Directo al Paladar, 11-3-2026", clips=[ME2], luz=0.3)
P(56, [(56, 0), (56, 1)], [
    lineal(960, 220, [[dict(src="g_crema_pan", w=300), dict(src="g_atun", w=150), dict(src="g_zumo_cafe", w=260), dict(src="g_blancos", w=420)]], w=1500, alto=480),
    nota("¿elegir tú…", 600, 860, tam=100), nota("…o que elijan por ti?", 1300, 960, p=1, tam=100, color="#3DDC84")], clips=[PAS], luz=0.3)

if __name__ == "__main__":
    G.escribe("MERCADONA_MARCAS")
