"""Guion tecnico de «Por que Glovo pierde dinero con muchos pedidos (y sigue repartiendo)» — estilo «reparto».

    python glovo.py            -> vox/glovo.spec.json

Por PARRAFOS de GLOVO/locucion.txt. Fuentes: config/investigacion_glovo.md.
Estilo (vox/estilos12.py): Baloo, elastico, whip/giro en los cortes, rejilla de calles de fondo, mapa con la
ruta del repartidor como pieza propia, hora vacia en rejilla, tique oscuro del pedido.
"""
from planos import *
from estilos12 import estilo

MARCA = {"nombre": "GLOVO", "color": "#00A082", "claro": "#FFF4D6", "oscuro": "#06291F", "acento": "#FFC244"}
G = Guion("glovo", MARCA, medios=["parallax2/proyecto/stock_mercadona"], estilo=estilo("glovo"))
P = por_parrafos(G, "GLOVO")

NOCHE, ROT, CALLE, PAGO, MESA, GOB, REU, NAVE, BILL = ("traffic_sunset", "aerial_roundabout", "aerial_town_street", "woman_card_payment",
                                                       "calculator_papers", "government_building", "elderly_people_meeting", "warehouse_racks", "euro_banknotes")
AM, VERDE, ROJO = "#FFC244", "#2BE38A", "#FF5A4D"
HORA = [1, 1, 1, 0.9, 0.2, -1, -1, 0.3, 1, 1, 1, 1, 0.9, 0.4, -1, -1, -1, 0.2, 0.8, 1, 1, 1, 0.6, -1]

# =============================================================== GANCHO
P(0, [(0, 0), (0, 1), (0, 2)], [
    ruta(pts=[[260, 860], [640, 860], [640, 470], [1180, 470], [1180, 300], [1560, 300]], color=AM, dur=90),
    im("g_repartidor", 1560, 1000, 520, p=1, de="der"), tit("*20 €* de hamburguesa", 120, 140, a="i", tam=96),
    nota("¿el negocio perfecto?", 520, 300, p=2, tam=84)], clips=[NOCHE])
P(1, [(1, 0), (1, 1), (1, "incertidumbre")], [
    dato("+1.000 M", 960, 330, "de pedidos desde Barcelona, 2015", tam=230, color="ambar", desde=0),
    im("g_escritura", 520, 1070, 600, p=1), sello("«Incertidumbre significativa»", 1250, 700, p=2, tam=62, color=ROJO)],
    fuente="Glovo, mayo de 2025 · Delivery Hero, agosto de 2025", clips=[CALLE])
P(2, [(2, 0), (2, 1)], [detras("1.000 M", 960, 430, tam=330, color=AM), tit("…y dudas sobre si puede *seguir existiendo*", y=880, p=1, tam=78)], clips=[NOCHE], luz=0.4)
P(3, [(3, 0), (3, 1), (3, 2)], [
    im("g_mochila", 960, 1040, 640, p=2), tit("¿Cómo se pierde dinero con algo que *todos usan*?", y=140, tam=76),
    chip("¿Y por qué sigue repartiendo?", 960, 290, p=1, color="verde", tam=50)], clips=[ROT], trans=True)

# =============================================================== 1
G.cap(4, 1, "Abre *la bolsa*", "La cuenta de un pedido", clips=[NOCHE], el="g_mochila", ew=640, ex=1500, ey=1020, nx=1360)
P((4, 1), [(4, 1), (4, 2), (4, 3), (4, 4)], [
    tit("Tu pedido: *20 €*", y=120, tam=96),
    reparto(260, 330, 1400, [dict(v=70, t="Restaurante", color="humo"), dict(v=30, t="Glovo ≈ 30 %", color="ambar")], p=2),
    eti("Comisión con reparto, según los hosteleros (hasta un 35 %)", 960, 470, p=3, tam=30),
    im("g_paquete", 960, 1060, 420, p=1)], fuente="Blogs de hostelería (Qamarero)", clips=[PAGO], luz=0.45)
P(5, [(5, 0), (5, 1), (5, "Digamos")], [
    ticket(410, 170, [dict(t="Comisión 30 %", v=["6,00 €"], p=0), dict(t="Tarifa de servicio", v=["≈ 1,50 €"], p=1), dict(t="Envío", v=["≈ 1,50 €"], p=2)],
           total=dict(t="Glovo ingresa", v=["≈ 8-9 €"], p=2, dt=20), titulo="TU PEDIDO", w=1100, oscuro=True, borde=AM, tam=54, rot=-1)],
    fuente="ejemplo nuestro", clips=[NOCHE])
P(6, [(6, 0), (6, 1)], [dato("≈ 8-9 €", 960, 420, "por un pedido de 20 €", tam=260, color="ambar"), sello("Ejemplo nuestro, no dato de Glovo", 960, 760, p=1, tam=52, color=AM)], clips=[MESA])
P(7, [(7, 0), (7, 1)], [im("g_repartidor", 640, 1040, 760), tit("Hay que pagar *al de la moto*", 1120, 300, a="i", tam=80, max=760), nota("el centro de todo", 1400, 620, p=1, tam=84)], clips=[NOCHE])
P(8, [(8, 0), (8, "El convenio"), (8, "Con la Seguridad")], [
    hoja(2025), tit("Repartidores *asalariados*", 330, 160, a="i", tam=90),
    dato("9,26 €", 600, 520, "la hora, convenio de mensajería", p=1, tam=200, color="blanco"),
    flecha(900, 520, 1100, 520, p=2), dato("≈ 12,2 €", 1400, 520, "con Seguridad Social", p=2, tam=200, color="ambar")],
    fuente="Fairwork · Merca2, 2025", clips=[CALLE])
P(9, [(9, 0), (9, 1)], [
    tit("Una hora con *2,5 pedidos*", y=120, tam=90), calendario(560, 330, [1] * 5 + [0.95] * 5, cols=5, s=150, g=20, color=VERDE),
    dato("≈ 5 €", 1500, 520, "por pedido", p=1, tam=230, color="verde"), sello("Sale a cuenta", 1500, 820, p=1, dt=10, tam=60, color=VERDE)], clips=[ROT])
P(10, [(10, 0), (10, 1)], [
    tit("Una hora con *1 pedido*", y=120, tam=90), calendario(560, 330, [1] + [-1] * 9, cols=5, s=150, g=20, color=ROJO),
    dato("> 12 €", 1500, 520, "por pedido", p=1, tam=230, color="rojo"), sello("Ya no sale", 1500, 820, p=1, dt=10, tam=60, color=ROJO)], clips=[NOCHE])
P(11, [(11, 0)], [linea("Cobro con tarjeta", 420, 300, tam=58), linea("Descuentos", 420, 420, dt=10, tam=58), linea("Atención al cliente", 420, 540, dt=20, tam=58),
                   linea("Tecnología", 420, 660, dt=30, tam=58), linea("Publicidad", 420, 780, dt=40, tam=58), nota("y todavía falta esto", 1400, 300, dt=50, tam=76)], clips=[MESA])
P(12, [(12, 0), (12, 1)], [
    tit("Las 24 horas de un repartidor", y=110, tam=80), calendario(240, 300, HORA, cols=12, s=110, g=14, color=AM), im("g_reloj", 1700, 1060, 260),
    eti("Hueco = hora parada, sin pedidos", 960, 620, tam=30), nota("cada hueco, alguien lo paga", 960, 820, p=1, tam=88)], fuente="ilustración", clips=[NOCHE])
P(13, [(13, 0)], [detras("¿QUIÉN?", 960, 470, tam=360, color=AM), tit("Durante años, *no era Glovo*", y=880, tam=84)], clips=[ROT], trans=True)

# =============================================================== 2
G.cap(14, 2, "La hora *que no pagaba nadie*", "2015-2025", clips=[CALLE], el="g_moto", ew=720, ex=1440, ey=1030, nx=1380)
P((14, 1), [(14, 1), (14, "Diez años"), (14, "En dos mil veintidós")], [
    hoja(2015), chip("Óscar Pierre · Sacha Michaud", 640, 300, color="verde", tam=50), dato("6", 400, 560, "personas al empezar", tam=200, color="blanco"),
    dato("150.000", 1000, 560, "comercios, 23 países", p=1, tam=150, color="ambar"), dato("≈ 2.300 M€", 1560, 560, "valoración, 2022", p=2, tam=120, color="cian")],
    fuente="Glovo, mayo de 2025 · Bloomberg, 31-12-2021", clips=[CALLE])
P(15, [(15, 0)], [im("g_repartidor", 960, 1040, 700), sello("AUTÓNOMOS", 960, 300, tam=110, color=AM)], clips=[NOCHE])
P(16, [(16, 0), (16, 1), (16, "Se la comía"), (16, "La moto")], [
    calendario(240, 300, HORA, cols=12, s=110, g=14, color=AM), tit("Cobraba *por pedido*", y=120, tam=90),
    chip("Hora sin pedidos: 0 €", 960, 640, p=1, color="rojo", tam=56), linea("Moto, móvil, gasolina, su Seguridad Social: suyos", 300, 800, p=3, tam=50)], clips=[CALLE])
P(17, [(17, 0)], [tit("El gran problema del negocio…", y=300, tam=88), detras("NO EXISTÍA", 960, 640, dt=20, tam=220, color=AM)], clips=[MESA])
P(18, [(18, 0), (18, "Es la cifra")], [dato("+645 M€", 960, 400, "ahorrados, según su rival Just Eat", tam=230, color="ambar"), sello("Cifra de un competidor, no de un tribunal", 960, 740, p=1, tam=48, color=ROJO)],
  fuente="Just Eat en el juicio mercantil, 2025", clips=[GOB])
P(19, [(19, 0), (19, "Analizó"), (19, "Era un trabajador")], [hoja(2020), im("g_mazo", 560, 1040, 560, p=1), tit("Tribunal *Supremo*", 1000, 200, a="i", tam=90),
                                                   sello("No era autónomo: era trabajador", 1300, 620, p=2, tam=56, color=AM)], fuente="TS, sentencia 805/2020", clips=[GOB])
P(20, [(20, 0), (20, "El Constitucional")], [hoja(2021), chip("Ley rider", 700, 330, color="verde", tam=80), linea("Los repartidores de plataformas, asalariados", 300, 560, tam=56),
                                              linea("Avalada por el Constitucional", 300, 690, p=1, tam=56)], fuente="Ley 12/2021 · STC 147/2023", clips=[GOB])
P(21, [(21, 0), (21, 1), (21, "La Inspección")], [
    tit("Y aun así…", y=120, tam=96), serie(300, 760, 1300, 360, [dict(v=[1, 1, 1, 1, 0], color="ambar", t="fin")], ejes=["2021", "2022", "2023", "2024", "jun. 2025"], maximo=1.3, p=1, dur=70),
    dato("≈ 60.000", 1450, 300, "repartidores afectados, según la Inspección", p=2, tam=120, color="blanco", maxPie=700)], fuente="varios medios · Vozpópuli", clips=[CALLE], trans=True)

# =============================================================== 3
G.cap(22, 3, "La *factura*", "Actas, multas y un juzgado", clips=[GOB], el="g_escritura", ew=660, ex=1450, ey=1030, nx=1360)
P(23, [(23, 0), (23, "En dos mil veintitrés"), (23, "En total")], [
    col("79 M€", 420, 900, 280, "2022", color="humo", w=280, tam=80), col("56,7 M€", 820, 900, 200, "2023", p=1, color="humo", w=280, tam=80),
    col("205 M€", 1300, 900, 620, "Total multas + cuotas", p=2, color="ambar", w=320, tam=96), tit("Actas de Trabajo", y=110, tam=84)], fuente="Xataka · Público", clips=[MESA])
P(24, [(24, 0), (24, 1)], [im("g_escritura", 960, 1040, 760), sello("RECURRIDAS", 960, 380, tam=120, color=AM), eti("No son sanciones firmes", 960, 560, p=1, tam=36)], clips=[GOB])
P(25, [(25, 0), (25, "Y la dueña")], [dato("450 M€", 560, 380, "reclama la Seguridad Social", tam=200, color="rojo"),
                                       dato("520-860 M€", 1360, 380, "riesgo solo en España, según su dueña", p=1, tam=140, color="ambar", maxPie=700)],
  fuente="Delivery Hero, agosto de 2025", clips=[MESA])
P(26, [(26, 0), (26, "Pero escribió")], [chip("Sin provisión: «perder no es probable»", 960, 300, color="humo", tam=50), cita("«Incertidumbre significativa» sobre la continuidad de Glovo España", 260, 470, 1400, p=1, tam=70)],
  fuente="Delivery Hero, informe semestral 2025", clips=[REU])
P(27, [(27, 0), (27, "Entre otras"), (27, "Fue la primera"), (27, "A Glovo")], [
    hoja(2025), tit("Comisión *Europea*", 330, 160, a="i", tam=90), dato("329 M€", 600, 460, "cártel con su propia dueña", p=0, dt=10, tam=200, color="rojo"),
    chip("Pacto de no contratarse empleados", 1380, 330, p=1, color="humo", tam=46), sello("El primero de este tipo", 1300, 800, p=2, tam=52, color=AM),
    dato("105,7 M€", 600, 820, "a Glovo", p=3, tam=120, color="ambar")], fuente="Comisión Europea, 2-6-2025", clips=[GOB])
P(28, [(28, 0), (28, 1), (28, "El juez"), (28, "Él lo niega")], [
    im("g_mazo", 1500, 1040, 520), tit("Una causa *penal*", 120, 150, a="i", tam=90),
    linea("Juzgado de Barcelona: investiga al fundador", 120, 330, tam=52), linea("La Fiscalía pide juicio (sept. 2026)", 120, 460, p=1, tam=52),
    linea("El juez aún no ha decidido", 120, 590, p=2, tam=52), sello("Él lo niega · sin condena", 560, 780, p=3, tam=60, color=AM)],
  fuente="Noticias de Navarra, 2024 · Qué!, 5-9-2026", clips=[GOB])
P(29, [(29, 0), (29, "Justo el día"), (29, "Él negó")], [
    calendario(520, 400, [0.2, 0.2, 1, 0.9, 0.2, 0.2, 0.2], cols=7, s=120, g=16, color=AM, etiquetas=["", "", "2", "3", "", "", ""], cab=["L", "M", "X", "J", "V", "S", "D"]),
    tit("Diciembre de 2024", y=200, tam=84), chip("Anuncia contratos", 700, 640, p=1, color="verde", tam=44), chip("Declara ante la jueza", 1250, 720, p=1, dt=12, color="rojo", tam=44),
    nota("niega que fuera estrategia", 960, 880, p=2, tam=72)], fuente="Ara, diciembre de 2024", clips=[CALLE])
P(30, [(30, 0), (30, "Un juzgado")], [dato("295 M€", 960, 380, "reclamaba Just Eat por competencia desleal", tam=230, color="blanco"), sello("Demanda rechazada", 960, 720, p=1, tam=70, color=VERDE)],
  fuente="Juzgado Mercantil 2 de Barcelona, 10-7-2025", clips=[GOB], trans=True)

# =============================================================== 4
G.cap(31, 4, "La hora vacía *llega a las cuentas*", "Desde julio de 2025", clips=[NOCHE], el="g_repartidor", ew=620, ex=1460, ey=1040, nx=1350)
P((31, 1), [(31, 1), (31, "Los primeros"), (31, "Y la hora")], [
    dato("≈ 14.000", 960, 330, "repartidores con contrato", tam=230, color="ambar"), chip("Indefinidos de 30 horas", 960, 620, p=1, color="verde", tam=56),
    calendario(560, 760, HORA[:12], cols=12, s=60, g=8, color=AM, p=2)], fuente="Vozpópuli · Merca2", clips=[ROT])
P(32, [(32, 0), (32, "Justo")], [dato("2,5", 700, 420, "pedidos por hora, según un repartidor", tam=300, color="ambar", maxPie=760), nota("justo el punto en que sale a cuenta", 1300, 760, p=1, tam=72)],
  fuente="Merca2, 2025 (testimonio)", clips=[NOCHE])
P(33, [(33, 0), (33, "Y reconoció")], [dato("≈ 100 M€", 960, 380, "menos de beneficio operativo", tam=230, color="rojo"), sello("Frena a propósito en España", 960, 720, p=1, tam=60, color=AM)],
  fuente="Delivery Hero, 2-12-2024 y 3T 2025", clips=[MESA])
P(34, [(34, 0), (34, 1), (34, "Hubo tres"), (34, "Al final")], [
    hoja(2026), tit("ERE", 330, 160, a="i", tam=110), dato("750", 700, 520, "despidos propuestos", p=1, tam=200, color="blanco"),
    chip("3 días de huelga", 1100, 760, p=2, color="humo", tam=46), dato("436", 1450, 520, "despidos acordados", p=3, tam=200, color="rojo")], fuente="elDiario.es · Deia, 2026", clips=[CALLE])
P(35, [(35, 0), (35, 1)], [dato("+60", 960, 400, "localidades con menos servicio", tam=280, color="ambar"), nota("«para no tener que cerrarlas»", 960, 760, p=1, tam=80)], fuente="Glovo, marzo de 2026", clips=[CALLE])
P(36, [(36, 0), (36, 1), (36, 2)], [
    ruta(pts=[[300, 820], [520, 820], [520, 600], [760, 600]], color=ROJO, dur=40), calendario(1000, 300, [1, -1, -1, -1, 0.2, -1, -1, -1], cols=4, s=150, g=16, color=ROJO),
    tit("Pocos pedidos *por hora*", 120, 140, a="i", tam=84), sello("Cada pedido pierde", 1300, 760, p=2, tam=64, color=ROJO)], clips=[ROT], trans=True)

# =============================================================== 5
G.cap(37, 5, "Casi diez mil millones *en rojo*", "Las cuentas de Europa", clips=[MESA], el="g_fajos", ew=640, ex=1460, ey=1020, nx=1360)
P(38, [(38, 0), (38, 1)], [
    dato("9.693 M€", 560, 380, "en pedidos en Europa, 2025", tam=170, color="blanco"), dato("−79 M€", 1400, 380, "antes de amortizaciones e intereses", p=1, tam=200, color="rojo", maxPie=700),
    im("g_balanza", 960, 1060, 520, p=1)], fuente="Delivery Hero, informe anual 2025", clips=[MESA])
P(39, [(39, 0), (39, "El grupo")], [detras("−783 M€", 960, 460, p=1, tam=300, color=ROJO), tit("Todo el grupo, todos sus países, 2025", y=860, p=1, tam=64)], fuente="Delivery Hero, 2025", clips=[BILL])
P(40, [(40, 0), (40, 1)], [dato("1.535 M€", 960, 420, "comida rápida a domicilio en España, 2025", tam=230, color="ambar"), im("g_pizza", 1600, 1040, 420)], fuente="DBK-Informa, 2026", clips=[NOCHE])
P(41, [(41, 0)], [detras("¿POR QUÉ SIGUE?", 960, 520, tam=200, color=AM)], clips=[ROT], trans=True)

# =============================================================== 6
G.cap(42, 6, "Por qué *sigue repartiendo*", "Cuatro razones", clips=[NOCHE], el="g_moto", ew=700, ex=1440, ey=1030, nx=1360)
P((42, 1), [(42, 1), (42, "En una gran"), (42, "Por eso se retira")], [
    ruta(pts=[[200, 900], [420, 900], [420, 700], [700, 700], [700, 500], [980, 500], [980, 300], [1300, 300], [1300, 180]], color=VERDE, dur=110),
    tit("1 · La *densidad*", 120, 140, a="i", tam=90), chip("Ciudad, hora de cenar: entrega tras entrega", 1300, 860, p=1, color="verde", tam=44)], clips=[ROT])
P((42, "Por eso cobra"), [(42, "Por eso cobra"), (42, "Y por eso")], [
    movil(560, 560, ["g_pizza", "g_mochila", "g_paquete", "g_cesta"], precios=["Lluvia +", "Pedido pequeño +", "Envío"], barra="#FFC244", titulo="glovo", w=400),
    dato("4,99 €", 1380, 420, "Glovo Prime, al mes (su web)", p=1, tam=170, color="ambar"), nota("quien pide más, llena la hora vacía", 1350, 760, p=1, dt=20, tam=66)], fuente="Glovo", clips=[PAGO])
P(43, [(43, 0), (43, 1)], [
    tit("2 · Tiene *la mitad* del mercado", y=110, tam=84),
    reparto(260, 380, 1400, [dict(v=53.8, t="Glovo 53,8 %", color="ambar"), dict(v=28.5, t="Uber Eats 28,5 %", color="humo"), dict(v=17.7, t="Resto", color="blanco")], p=1),
    eti("Según datos citados en un juicio", 960, 530, p=1, tam=30)], fuente="datos del juicio mercantil, 2025", clips=[CALLE])
P(44, [(44, 0), (44, 1), (44, "Según la empresa"), (44, "Aunque")], [
    tit("3 · *Dark stores*", 120, 140, a="i", tam=90), im("g_nave", 560, 1040, 700, p=1), dato("+1.000 M€", 1380, 420, "al año, según Glovo", p=2, tam=170, color="ambar"),
    im("g_persiana", 1380, 1040, 380, p=3, de="arr"), chip("6 cerradas en 2024", 1380, 640, p=3, color="rojo", tam=46)], fuente="Glovo, 2025 · Alimarket, 2024", clips=[NAVE])
P(45, [(45, 0), (45, 1)], [tit("4 · Alguien *paga*", 120, 140, a="i", tam=90), hoja(2026, x=1650, y=180), dato("≈ 13.000 M€", 960, 520, "ofrece Uber por Delivery Hero", p=1, tam=200, color="blanco")],
  fuente="Merca2, 18-7-2026", clips=[BILL])
P(46, [(46, 0), (46, "Así que"), (46, "La operación")], [
    chip("Uber no puede quedarse Glovo España", 960, 280, color="rojo", tam=52), dato("≈ 1.400 M€", 960, 540, "a un fondo de EE. UU.", p=1, tam=200, color="ambar"),
    sello("Sin cerrar todavía", 960, 800, p=2, tam=60, color=AM)], fuente="Merca2 · Ara, 2026", clips=[REU])

# =============================================================== CIERRE
P(47, [(47, 0), (47, "que ha repartido"), (47, "está a punto")], [
    linea("Nació con 6 personas", 300, 330, tam=58), linea("1.000 M de pedidos", 300, 460, p=1, tam=58), linea("Pierde dinero en muchos", 300, 590, p=1, dt=12, tam=58),
    dato("1.400 M€", 1400, 700, "su posible precio", p=2, tam=170, color="ambar")], clips=[CALLE])
P(48, [(48, 0), (48, 1)], [tit("El problema nunca fue *la demanda*", y=380, tam=88), im("g_clientes", 960, 1060, 700, p=1)], clips=[NOCHE])
P(49, [(49, 0), (49, "Durante años"), (49, "Ahora"), (49, "Y eso explica")], [
    calendario(240, 260, HORA, cols=12, s=110, g=14, color=AM), chip("Antes la pagaba el repartidor", 600, 640, p=1, color="humo", tam=46),
    chip("Ahora la paga la empresa", 1300, 640, p=2, color="ambar", tam=46), nota("menos Glovo en tu pueblo, más en tu ciudad", 960, 860, p=3, tam=74)], clips=[ROT])
P(50, [(50, 0), (50, "No solo"), (50, "Sino")], [im("g_repartidor", 960, 1040, 760), tit("¿Quién paga el rato *que espera*?", y=170, p=2, tam=88)], clips=[NOCHE])

if __name__ == "__main__":
    G.escribe("GLOVO")
