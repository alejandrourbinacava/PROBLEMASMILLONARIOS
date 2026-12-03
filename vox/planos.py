"""Guiones tecnicos con planos libres (remotion/src/vox/video/libre.tsx).

Un guion (`vox/<tema>.py`) crea un `Guion`, le va anadiendo planos y cartelas, y lo escribe:

    from planos import *
    G = Guion("zara", MARCA, medios=["parallax2/proyecto/stock_mercadona"])
    G.plano(0, [(0, 0), (0, "su talla")], [im("g_percha", 500, 1080, 520), tit("...", 1300, 200, p=1)],
            fuente="...", clips=["f_tienda"])
    G.cap(6, 1, "Titulo con *acento*", "subtitulo", el="g_percha", ew=420, clips=["f_tienda"])
    if __name__ == "__main__": G.escribe()

Cada pieza es un diccionario de atras a delante. `p` es el paso en el que entra (0 = al empezar),
`dt` fotogramas de retraso, `sale` el paso en el que se va. Las posiciones son del lienzo 1920x1080:
en los textos (x, y) es el centro vertical y la izquierda, el centro o la derecha segun `a`
("i", "c", "d"); en las imagenes, el centro de la base.
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from tecnico import Media, Tiempos, construye  # noqa: E402


def _i(k, p, dt, sale, **d):
    d = {a: b for a, b in d.items() if b is not None}
    d["k"] = k
    if p:
        d["p"] = p
    if dt:
        d["dt"] = dt
    if sale is not None:
        d["sale"] = sale
    return d


def im(src, x, y, w, p=0, dt=0, sale=None, de="aba", **k):
    return _i("im", p, dt, sale, src=src, x=x, y=y, w=w, de=de, **k)


def tit(t, x=960, y=120, p=0, dt=0, sale=None, a="c", tam=78, **k):
    return _i("tit", p, dt, sale, t=t, x=x, y=y, ancla=a, tam=tam, **k)


def par(t, x, y, w, p=0, dt=0, sale=None, tam=52, **k):
    return _i("par", p, dt, sale, t=t, x=x, y=y, w=w, tam=tam, **k)


def dato(cifra, x, y, pie=None, p=0, dt=0, sale=None, a="c", tam=170, color="ambar", **k):
    return _i("dato", p, dt, sale, cifra=cifra, pie=pie, x=x, y=y, ancla=a, tam=tam, color=color, **k)


def chip(t, x, y, p=0, dt=0, sale=None, a="c", tam=46, color="humo", **k):
    return _i("chip", p, dt, sale, t=t, x=x, y=y, ancla=a, tam=tam, color=color, **k)


def sello(t, x, y, p=0, dt=0, sale=None, tam=68, **k):
    return _i("sello", p, dt, sale, t=t, x=x, y=y, tam=tam, **k)


def eti(t, x, y, p=0, dt=0, sale=None, a="c", tam=28, **k):
    return _i("eti", p, dt, sale, t=t, x=x, y=y, ancla=a, tam=tam, **k)


def detras(t, x, y, p=0, dt=0, sale=None, tam=260, **k):
    return _i("detras", p, dt, sale, t=t, x=x, y=y, tam=tam, **k)


def hoja(anio, x=190, y=160, p=0, dt=0, sale=None, **k):
    return _i("hoja", p, dt, sale, t=str(anio), x=x, y=y, **k)


def marca(tipo, x, y, p=0, dt=0, sale=None, s=4, **k):
    return _i(tipo, p, dt, sale, x=x, y=y, s=s, **k)


def flecha(x0, y0, x1, y1, p=0, dt=0, sale=None, **k):
    return _i("flecha", p, dt, sale, x0=x0, y0=y0, x1=x1, y1=y1, **k)


def barra(x, y, w, p=0, dt=0, sale=None, t=None, color="ambar", **k):
    return _i("barra", p, dt, sale, x=x, y=y, w=w, t=t, color=color, **k)


def col(t, x, y, alto, pie=None, p=0, dt=0, sale=None, color="cian", **k):
    return _i("col", p, dt, sale, t=t, x=x, y=y, alto=alto, pie=pie, color=color, **k)


def linea(t, x, y, p=0, dt=0, sale=None, tam=50, **k):
    return _i("linea", p, dt, sale, t=t, x=x, y=y, tam=tam, **k)


def cita(t, x, y, w, p=0, dt=0, sale=None, tam=66, **k):
    return _i("cita", p, dt, sale, t=t, x=x, y=y, w=w, tam=tam, **k)


def div(x, y, w=2, h=720, p=0, dt=0, sale=None):
    return _i("div", p, dt, sale, x=x, y=y, w=w, h=h)


def reparto(x, y, w, partes, p=0, dt=0, sale=None, **k):
    return _i("reparto", p, dt, sale, x=x, y=y, w=w, partes=partes, **k)


def serie(x, y, w, h, series, ejes=None, p=0, dt=0, sale=None, **k):
    return _i("serie", p, dt, sale, x=x, y=y, w=w, h=h, series=series, ejes=ejes, **k)


def rejilla(n, cols, x, y, p=0, dt=0, sale=None, **k):
    return _i("rejilla", p, dt, sale, n=n, cols=cols, x=x, y=y, **k)


def mapa(p=0, dt=0, sale=None, **k):
    return _i("mapa", p, dt, sale, **k)


def velo(p=0, dt=0, sale=None, **k):
    return _i("velo", p, dt, sale, **k)


def ticket(x, y, lineas, cols=None, titulo=None, total=None, w=760, p=0, dt=0, sale=None, tam=40, **k):
    """Tique de caja. lineas: [{"t": "Leche 1 l", "v": ["0,95 €", "0,99 €"], "p": paso, "gana": 0}]."""
    return _i("ticket", p, dt, sale, x=x, y=y, lineas=lineas, cols=cols, titulo=titulo, total=total, w=w, tam=tam, **k)


def lineal(x, y, filas, w=1500, alto=300, p=0, dt=0, sale=None, hueco="RETIRADO", **k):
    """Estanteria. filas: [[{"src": "g_x", "quita": paso, "vuelve": paso}, ...], ...]; y = arriba de la primera fila."""
    return _i("lineal", p, dt, sale, x=x, y=y, filas=filas, w=w, alto=alto, hueco=hueco, **k)


def circulo(x, y, w, h, p=0, dt=0, sale=None, color="#FF4D3D", **k):
    return _i("circulo", p, dt, sale, x=x, y=y, w=w, h=h, color=color, **k)


def nota(t, x, y, p=0, dt=0, sale=None, a="c", tam=72, **k):
    """Anotacion a mano (Caveat) que se escribe sola."""
    return _i("nota", p, dt, sale, t=t, x=x, y=y, ancla=a, tam=tam, **k)


def neon(t, x, y, p=0, dt=0, sale=None, a="c", tam=110, color="#FF3EA5", **k):
    """Rotulo de neon que parpadea al encenderse."""
    return _i("neon", p, dt, sale, t=t, x=x, y=y, ancla=a, tam=tam, color=color, **k)


def panel(x, y, filas, cab=None, anchos=None, p=0, dt=0, sale=None, tam=44, **k):
    """Panel de aeropuerto (split-flap). filas: [{"c": ["FR 1234", "DUBLIN", "10 EUR"], "p": paso}]."""
    return _i("panel", p, dt, sale, x=x, y=y, filas=filas, cab=cab, anchos=anchos, tam=tam, **k)


def calendario(x, y, v, cols=7, s=56, p=0, dt=0, sale=None, color="#2BE38A", **k):
    """Rejilla de dias / agenda: v = valores 0..1 (negativo = hueco vacio con borde)."""
    return _i("calendario", p, dt, sale, x=x, y=y, v=v, cols=cols, s=s, color=color, **k)


def movil(x, y, fotos, w=420, p=0, dt=0, sale=None, **k):
    """Telefono con un feed de productos (g_*) que se desliza; precios=[...], barra=color, titulo=..."""
    return _i("movil", p, dt, sale, x=x, y=y, fotos=fotos, w=w, **k)


def carrusel(x, y, fotos, w=300, p=0, dt=0, sale=None, **k):
    """Fila de tarjetas que se desliza (posters, productos); textos=[...], colores=[...], foco=i."""
    return _i("carrusel", p, dt, sale, x=x, y=y, fotos=fotos, w=w, **k)


def ruta(pts=None, p=0, dt=0, sale=None, color="#FFC244", **k):
    """Plano de ciudad con una ruta que se dibuja y un punto que la recorre."""
    return _i("ruta", p, dt, sale, pts=pts, color=color, **k)


# ---- piezas del plano «lienzo» (coordenadas del lienzo; la camara las encuadra)
def L_traza(pts, p=0, dt=0, sale=None, color="rojo", w=4, dur=18, **k):
    return _i("traza", p, dt, sale, pts=pts, color=color, w=w, dur=dur, **k)


def L_tabla(x, y, cols, filas, cw, ch, p=0, dt=0, sale=None, **k):
    return _i("tabla", p, dt, sale, x=x, y=y, cols=cols, filas=filas, cw=cw, ch=ch, **k)


def L_pildora(t, x, y, p=0, dt=0, sale=None, color="azul", tam=40, a="c", **k):
    return _i("pildora", p, dt, sale, t=t, x=x, y=y, color=color, tam=tam, a=a, **k)


def L_rotulo(t, x, y, p=0, dt=0, sale=None, tam=64, a="c", color="tinta", **k):
    return _i("rotulo", p, dt, sale, t=t, x=x, y=y, tam=tam, a=a, color=color, **k)


def L_texto(t, x, y, p=0, dt=0, sale=None, tam=26, a="c", **k):
    return _i("texto", p, dt, sale, t=t, x=x, y=y, tam=tam, a=a, **k)


def L_titulo(t, x, y, p=0, dt=0, sale=None, tam=84, a="c", marca=None, **k):
    return _i("titulo", p, dt, sale, t=t, x=x, y=y, tam=tam, a=a, marca=marca, **k)


def L_cifra(t, x, y, p=0, dt=0, sale=None, tam=220, a="c", color="rojo", **k):
    return _i("cifra", p, dt, sale, t=t, x=x, y=y, tam=tam, a=a, color=color, **k)


def L_silueta(src, x, y, w, p=0, dt=0, sale=None, color="rojo", **k):
    return _i("silueta", p, dt, sale, src=src, x=x, y=y, w=w, color=color, **k)


def L_foto(src, x, y, w, p=0, dt=0, sale=None, **k):
    return _i("foto", p, dt, sale, src=src, x=x, y=y, w=w, **k)


def L_recorte(titular, x, y, p=0, dt=0, sale=None, w=900, marca=None, **k):
    """Recorte de prensa recreado: cabecera, fecha, titular con *frase* que se subraya en el paso `marca`, fuente."""
    return _i("recorte", p, dt, sale, titular=titular, x=x, y=y, w=w, marca=marca, **k)


def L_circulo(x, y, rx, ry, p=0, dt=0, sale=None, **k):
    return _i("circulo", p, dt, sale, x=x, y=y, rx=rx, ry=ry, **k)


def L_archivo(x, y, w=1100, c=0, p=0, dt=0, sale=None, **k):
    return _i("archivo", p, dt, sale, x=x, y=y, w=w, c=c, **k)


def L_barra(x, y, w, p=0, dt=0, sale=None, etiqueta=None, valor=None, color="rojo", h=64, **k):
    """Barra horizontal: x,y = arranque a la izquierda (centro vertical); w = largo final."""
    return _i("barra", p, dt, sale, x=x, y=y, w=w, etiqueta=etiqueta, valor=valor, color=color, h=h, **k)


def L_mancha(pts, p=0, dt=0, sale=None, color="#CFC8BA", **k):
    return _i("mancha", p, dt, sale, pts=pts, color=color, **k)


def L_punto(x, y, p=0, dt=0, sale=None, r=14, color="rojo", **k):
    return _i("punto", p, dt, sale, x=x, y=y, r=r, color=color, **k)


def L_flecha(pts, p=0, dt=0, sale=None, color="rojo", w=5, dur=18, **k):
    return _i("flecha", p, dt, sale, pts=pts, color=color, w=w, dur=dur, **k)


# --- mapa de Espana peninsular a trazo (lon, lat) -> lienzo: x = X0 + (lon + 10) * K, y = Y0 + (44 - lat) * K * 1.3
ESPANA = [(-8.87, 41.87), (-8.9, 42.6), (-9.3, 42.9), (-9.2, 43.2), (-8.3, 43.55), (-7.7, 43.75), (-7.0, 43.55), (-5.8, 43.6), (-4.5, 43.4),
          (-3.8, 43.45), (-3.0, 43.35), (-1.8, 43.38), (-1.4, 43.05), (-0.7, 42.85), (0.7, 42.85), (1.45, 42.45), (2.2, 42.43), (3.18, 42.43),
          (3.2, 41.9), (2.2, 41.3), (1.0, 41.05), (0.9, 40.7), (0.0, 40.0), (-0.3, 39.5), (0.2, 38.75), (-0.5, 38.3), (-0.75, 37.6), (-1.6, 37.25),
          (-2.1, 36.73), (-3.0, 36.75), (-4.4, 36.7), (-5.0, 36.45), (-5.6, 36.0), (-6.0, 36.3), (-6.4, 36.8), (-7.4, 37.2), (-7.5, 37.6),
          (-7.0, 38.0), (-7.2, 38.6), (-7.0, 39.0), (-7.5, 39.6), (-6.9, 40.2), (-6.8, 41.0), (-6.2, 41.6), (-6.6, 41.95), (-7.4, 41.85),
          (-8.1, 42.05), (-8.87, 41.87)]
MALLORCA = [(2.35, 39.6), (3.1, 39.95), (3.45, 39.7), (3.0, 39.3), (2.6, 39.5), (2.35, 39.6)]
AEROPUERTOS = {"Santiago": (-8.42, 42.9), "Vigo": (-8.63, 42.23), "Asturias": (-6.03, 43.56), "Madrid": (-3.57, 40.47),
               "Barcelona": (2.08, 41.3), "Málaga": (-4.5, 36.68), "Palma": (2.74, 39.55), "Girona": (2.76, 41.9), "Reus": (1.17, 41.15)}


def geo(lon, lat, X0=0, Y0=0, K=110):
    return [round(X0 + (lon + 10) * K), round(Y0 + (44 - lat) * K * 1.3)]


def L_mapa_espana(X0=0, Y0=0, K=110, p=0, dt=0, color="tinta", tierra="#D2CABB", **k):
    """Tierra rellena + costa a trazo. Devuelve lista de piezas."""
    pen = [geo(a, b, X0, Y0, K) for a, b in ESPANA]
    bal = [geo(a, b, X0, Y0, K) for a, b in MALLORCA]
    return [L_mancha(pen, p=p, dt=dt, color=tierra), L_mancha(bal, p=p, dt=dt, color=tierra),
            L_traza(pen, p=p, dt=dt, color=color, w=3, dur=50, **k), L_traza(bal, p=p, dt=dt + 30, color=color, w=3, dur=14, **k)]


def L_nota(t, x, y, p=0, dt=0, sale=None, tam=60, a="c", **k):
    return _i("nota", p, dt, sale, t=t, x=x, y=y, tam=tam, a=a, **k)


def quien(nombre, cargo, x=110, y=150, p=0, tam=100):
    """Nombre grande y su cargo debajo (para las citas)."""
    return [tit(nombre, x, y, p=p, a="i", tam=tam), eti(cargo, x + 4, y + tam * 0.78, p=p, dt=5, a="i", tam=27)]


class Guion:
    def __init__(self, tema, marca, medios=None, color_cap=None, estilo=None):
        self.tema, self.marca = tema, dict(marca)
        if estilo:
            self.marca["estilo"] = estilo
        self.S = []
        self.media = Media((medios or ["parallax2/proyecto/stock_mercadona"]) + ["vox/media/" + tema],
                           os.path.join(AQUI, tema + ".media.json"))

    def plano(self, de, pasos, items, fuente=None, clips=None, cap=None, trans=None, **d):
        plana = []
        for it in items:
            plana.extend(it if isinstance(it, list) else [it])
        e = {"tipo": "anim", "de": de, "d": dict(comp="libre", items=plana, **d), "pasos": pasos}
        if fuente:
            e["fuente"] = fuente
        if clips:
            e["fondo_clip"] = [{"a": c, "paso": None} if isinstance(c, str) else {"a": c[0], "paso": c[1]} for c in clips]
        if cap is not None:
            e["cap"] = cap
        if trans:
            e["trans"] = True
        self.S.append(e)

    def lienzo(self, de, pasos, items, cam=None, fondo="papel", fuente=None, clips=None, trans=None, **d):
        """Plano «lienzo» (lienzo.tsx, estilo Vox x Johnny Harris): piezas en coordenadas de un lienzo grande y
        una camara que viaja entre claves cam=[dict(x, y, z, p, dt, dur, rx)]. fondo: papel | clip | negro."""
        plana = []

        def aplana(xs):
            for it in xs:
                aplana(it) if isinstance(it, (list, tuple)) else plana.append(it)
        aplana(items)
        if getattr(self, "paleta", None):
            d.setdefault("pal", self.paleta)
        if fondo == "papel":
            d.setdefault("claro", not (getattr(self, "paleta", None) or {}).get("oscuro"))
        e = {"tipo": "anim", "de": de, "d": dict(comp="lienzo", items=plana, cam=cam or [], fondo=fondo, **d), "pasos": pasos}
        if fuente:
            e["fuente"] = fuente
        if clips:
            e["fondo_clip"] = [{"a": c, "paso": None} if isinstance(c, str) else {"a": c[0], "paso": c[1]} for c in clips]
        if trans:
            e["trans"] = True
        self.S.append(e)

    def cap(self, de, num, titulo, sub=None, clips=None, **d):
        self.S.append({"tipo": "capitulo", "de": de, "d": dict(num=str(num), titulo=titulo, sub=sub, **d),
                       "pasos": [de if isinstance(de, tuple) else (de, 0), (de[0] if isinstance(de, tuple) else de, 0.03)], "cap": str(num),
                       "fondo_clip": [{"a": c, "paso": None} for c in (clips or [])]})

    def escribe(self, carpeta):
        base = os.path.abspath(os.path.join(AQUI, "..", "..", carpeta))
        loc = os.path.join(AQUI, self.tema + ".locucion.txt")
        if not os.path.exists(loc):
            loc = os.path.join(base, "locucion.txt")
        voz = os.path.join(AQUI, self.tema + ".voz.json")
        if not os.path.exists(voz):
            voz = os.path.join(base, "voz.json")
        if getattr(self, "relevo", True):
            self._relevos()
        return construye(Tiempos(loc, voz), self.S, self.marca, os.path.join(AQUI, (getattr(self, "salida", None) or self.tema) + ".spec.json"), self.media, piel="anim")

    def _relevos(self):
        """Cambio de metraje a mitad de plano (dinamismo): a cada plano de 3 o mas pasos con un solo clip le
        anade otro clip en su paso central, sin repetir el del plano anterior ni el siguiente. Solo de G.neutros:
        clips genericos del tema (sin significado propio), para no meter banderas o juzgados donde no tocan."""
        todos = list(getattr(self, "neutros", None) or [])
        if len(todos) < 3:
            return
        for i, e in enumerate(self.S):
            fc = e.get("fondo_clip") or []
            if e["tipo"] != "anim" or len(fc) != 1 or len(e.get("pasos") or []) < 3:
                continue
            vecinos = {c["a"] for j in (i - 1, i + 1) if 0 <= j < len(self.S) for c in (self.S[j].get("fondo_clip") or [])}
            cand = [a for a in todos if a != fc[0]["a"] and a not in vecinos]
            if cand:
                fc.append({"a": cand[(i * 7) % len(cand)], "paso": len(e["pasos"]) // 2})


def por_parrafos(G, carpeta):
    """Para escribir el guion tecnico por PARRAFOS de la locucion (lo natural al escribirlo) en vez de
    por fragmentos de la voz. Devuelve P(de, pasos, items, **k) y cambia G.cap para que acepte
    (parrafo, frase | "texto literal" | fraccion) o un parrafo entero."""
    import io, re
    from tecnico import trocea
    txt = io.open(os.path.join(AQUI, "..", "..", carpeta, "locucion.txt"), encoding="utf-8").read()
    pars = [x.strip() for x in txt.splitlines() if x.strip()]
    fr = trocea(txt)
    de, k = [], 0
    for pa in pars:
        ids, largo = [], 0
        while k < len(fr) and largo < len(pa) - 5:
            ids.append(k); largo += len(fr[k]) + 1; k += 1
        de.append(ids)
    assert k == len(fr), (k, len(fr))

    def frases(pa):
        return [x for x in re.split(r"(?<=[.!?…])\s+", pa) if x.strip()]

    def busca(q, trozo):
        for f in de[q]:
            if trozo.lower() in fr[f].lower():
                return (f, 0) if fr[f].lower().startswith(trozo.lower()) else (f, trozo)
        raise AssertionError("parrafo %d: no encuentro %r" % (q, trozo))

    def R(ref):
        if isinstance(ref, int):
            return (de[ref][0], 0)
        q, i = ref
        if isinstance(i, float):
            return (de[q][0], 0) if i < 0.05 else busca(q, pars[q][int(len(pars[q]) * i):][:18])
        if isinstance(i, int):
            fs = frases(pars[q])
            if i >= len(fs):
                print("AVISO parrafo %d: frase %d de %d" % (q, i, len(fs)), file=sys.stderr)
                i = len(fs) - 1
            return (de[q][0], 0) if i == 0 else busca(q, fs[i][:22])
        return busca(q, i)

    cap = G.cap
    G.cap = lambda d, *a, **kw: cap(R(d), *a, **kw)
    lz = G.lienzo
    G.lienzo = lambda d, pasos, items, **kw: lz(R(d), [R(x) for x in pasos], items, **kw)
    return lambda d, pasos, items, **kw: G.plano(R(d), [R(x) for x in pasos], items, **kw)
