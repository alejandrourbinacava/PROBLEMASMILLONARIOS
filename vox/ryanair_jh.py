"""Muestra de 25 s de Ryanair con la gramatica Vox x Johnny Harris (plano «lienzo», remotion/src/vox/video/lienzo.tsx).

    python ryanair_jh.py      -> vox/ryanair_jh.spec.json (solo para la muestra; el video sigue en ryanair.py)
"""
from planos import *

MARCA = {"nombre": "RYANAIR", "color": "#073590", "claro": "#E8EEFA", "oscuro": "#03163D", "acento": "#F1C933"}
G = Guion("ryanair", MARCA, medios=["parallax2/proyecto/stock_aerolinea", "parallax2/proyecto/stock_aeropuerto"],
          estilo=dict(nombre="vox_jh", cortes=["corte"], grano=0.06, vineta=0.2))
G.salida = "ryanair_jh"
G.relevo = False
P = por_parrafos(G, "RYANAIR")
LZ = G.lienzo
DESP = "airplane_taking_off_sunset"

# 1 · metraje a sangre + rotulo de lugar y fecha (Johnny Harris)
LZ(0, [(0, 0)], [
    L_rotulo("Londres · noviembre de 2016", 120, 900, a="i", tam=76, color="blanco", fijo=True, sombra=True, dt=10),
    L_traza([[122, 952], [700, 952]], color="#F4DA3A", w=5, dt=18, dur=14, fijo=True),
    L_texto("La promesa del jefe de Ryanair", 124, 994, a="i", color="blanco", fijo=True, sombra=True, dt=22)],
   fondo="clip", clips=[DESP])

# 2 · la prueba: el metraje (comprar un billete) proyectado y el recorte encima; la palabra se subraya cuando la dice
LZ((0, "En los próximos"), [(0, "En los próximos"), (0, "serán gratis")], [
    L_archivo(640, 400, w=980, c=0),
    L_recorte("«En cinco a diez años, los billetes de Ryanair serán *gratis*»", 1150, 700, w=1160, tam=70, marca=1, dtMarca=4, rot=-1.5, dt=16,
              cabecera="Problemas Millonarios · Hemeroteca", fecha="22 nov. 2016", fuente="IBTimes, 22-11-2016", lineas=3)],
   cam=[dict(x=700, y=430, z=1.0), dict(p=0, dt=14, x=930, y=560, z=0.95, dur=40), dict(p=1, x=1080, y=640, z=1.12, dur=26)],
   clips=["booking_flight_online_laptop"])

# 3 · linea de tiempo a trazo: la camara viaja 2016 -> 2012 -> 2009, cada parada con su prueba
Y = 760
LZ(1, [(1, 0), (1, "En dos mil doce"), (1, "y aseguró"), (1, "Años antes")], [
    L_traza([[3700, Y], [150, Y]], dur=70, w=4),
    L_archivo(3300, 360, w=700, c=0),
    L_traza([[3300, Y - 22], [3300, Y + 22]], dt=4, w=4),
    L_rotulo("2016", 3300, Y + 80, tam=72),
    L_pildora("Billetes gratis", 3300, Y - 110, color="azul", tam=44, dt=6),
    # 2012: la cabina de pie (tabla a trazo, dos columnas) junto a la cabina real
    L_traza([[1900, Y - 22], [1900, Y + 22]], p=1, w=4), L_rotulo("2012", 1900, Y + 80, p=1, tam=72),
    L_texto("Televisión irlandesa", 1900, Y + 140, p=1, dt=6),
    L_tabla(1600, 330, 2, 1, 300, 230, p=1, dt=10),
    L_pildora("Sentados", 1750, 270, p=1, dt=18, color="azul", tam=40), L_pildora("De pie", 2050, 270, p=1, dt=24, color="rojo", tam=40),
    L_cifra("25 €", 1750, 450, p=1, dt=26, tam=120, color="azul"), L_cifra("1 €", 2050, 450, p=1, dt=32, tam=120, color="rojo", fija=True),
    L_archivo(2560, 440, w=560, c=1, p=1, dt=4),
    L_circulo(2050, 450, 120, 85, p=2, dur=18),
    L_nota("«se llenaría antes»", 2060, 640, p=2, dt=12, tam=56),
    # 2009-2010: el baño (no hay metraje de un aseo de avion: senal propia)
    L_traza([[500, Y - 22], [500, Y + 22]], p=3, w=4), L_rotulo("2009", 500, Y + 80, p=3, tam=72),
    L_traza([[400, 300], [600, 300], [600, 500], [400, 500], [400, 300]], p=3, dt=4, w=6, color="azul", dur=20),
    L_rotulo("WC", 500, 400, p=3, dt=14, tam=130, color="azul"),
    L_pildora("Pagar por usar el baño", 500, Y - 140, p=3, dt=8, color="rojo", tam=44)],
   cam=[dict(x=3300, y=540, z=1), dict(p=1, x=2080, y=520, z=1.0, dur=34), dict(p=2, x=2120, y=500, z=1.1, dur=20), dict(p=3, x=560, y=560, z=1.05, dur=36)],
   clips=["wing_view_from_airplane_window", ("airplane_cabin_passengers_seated_rows_3", 1)],
   fuente="RTÉ 2012, vía LADbible · NBC, 2009")

# 4 · la cita (con la rueda de prensa proyectada) y el remate
LZ((1, "Su propio portavoz"), [(1, "Su propio portavoz"), (1, "Son publicidad")], [
    L_archivo(960, 330, w=860, c=0),
    L_titulo("«Michael se inventa muchas de estas cosas *sobre la marcha*»", 960, 730, tam=72, ancho=1500, marca=0, dtMarca=40, dt=8),
    L_texto("Su portavoz · Irish Times", 960, 900, dt=20),
    L_rotulo("Publicidad gratis", 960, 1180, p=1, tam=130, color="rojo"),
    L_traza([[620, 1270], [1300, 1270]], p=1, dt=10, w=6, dur=12)],
   cam=[dict(x=960, y=480, z=0.98), dict(p=0, dt=10, x=960, y=600, z=1.0, dur=90), dict(p=1, x=960, y=900, z=1.0, dur=24)],
   clips=["press_conference_microphones_podium"],
   fuente="Irish Times")

LZ(2, [(2, 0)], [], fondo="negro")

if __name__ == "__main__":
    G.escribe("RYANAIR")
