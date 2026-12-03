/**
 * Plano «lienzo» (dic. 2026): gramatica Vox x Johnny Harris.
 *
 * - Un lienzo de papel (o metraje a sangre, o negro) mas grande que la pantalla. Las piezas viven en
 *   coordenadas del lienzo y una CAMARA viaja de un punto a otro con la voz: las escenas se conectan
 *   moviendo la camara, no con efectos.
 * - Pocas piezas, alineadas, mucho vacio. Diagramas a trazo fino rojo que se dibujan (lineas que se pasan
 *   un poco del borde), pildoras azul/rojo con texto en condensada, siluetas planas, recorte de prensa con
 *   la frase subrayada en amarillo, archivo en marco redondeado con vineta, rotulos en condensada.
 * - Nada rebota, nada se balancea, nada se tuerce salvo el papel (1-2 grados).
 */
import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {EP} from './base';
import {Metraje} from './capas';

export const PAPEL = '#DEDAD2';
export const ROJO = '#C4382D';
export const AZUL = '#21405F';
export const TINTA = '#1B1B1B';
export const AMA = '#F4DA3A';
const COL: Record<string, string> = {rojo: ROJO, azul: AZUL, tinta: TINTA, ama: AMA, blanco: '#FFFFFF', papel: PAPEL, gris: '#8A867F', oro: '#C99A2E'};
const col = (c?: string, d = TINTA) => (c ? COL[c] ?? c : d);
/** Paleta por video (d.pal): papel, rojo, azul, tinta, ama, gris + letras serif/cond. Cada video cambia la suya. */
type Pal = Record<string, string>;
const DEF: Pal = {papel: PAPEL, rojo: ROJO, azul: AZUL, tinta: TINTA, ama: AMA, gris: '#8A867F', serif: 'M Serif', cond: 'C Cond', fibra: '0.55', texto: '#5A5650'};

const c01 = (u: number) => Math.min(1, Math.max(0, u));
const io = (u: number) => {
  const x = c01(u);
  return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
};
const sal = (u: number) => 1 - Math.pow(1 - c01(u), 3);
const rnd = (n: number) => {
  const x = Math.sin(n * 12.9898 + 78.233) * 43758.5453;
  return x - Math.floor(x);
};
const lerp = (a: number, b: number, u: number) => a + (b - a) * u;

type Cam = {p?: number; dt?: number; x: number; y: number; z?: number; dur?: number; rx?: number};

/** Posicion de la camara: cada clave arranca en su paso y llega en `dur` fotogramas (curva suave). */
const camara = (cams: Cam[], p: (k: number) => number, t: number) => {
  let x = cams[0].x;
  let y = cams[0].y;
  let z = cams[0].z ?? 1;
  let rx = cams[0].rx ?? 0;
  for (let i = 1; i < cams.length; i++) {
    const c = cams[i];
    const ti = p(c.p ?? 0) - (c.dt ?? 0);
    if (ti < 0) break;
    const u = io(ti / (c.dur ?? 28));
    x = lerp(x, c.x, u);
    y = lerp(y, c.y, u);
    z = lerp(z, c.z ?? z, u);
    rx = lerp(rx, c.rx ?? rx, u);
  }
  // empuje lento continuo y pulso de camara en mano muy leve: la imagen nunca esta muerta
  z *= 1 + 0.035 * c01(t / 300);
  x += Math.sin(t / 47) * 3;
  y += Math.cos(t / 59) * 2;
  return {x, y, z, rx};
};

// ------------------------------------------------------------------ piezas
type It = Record<string, any>;

const Traza: React.FC<{pts: number[][]; u: number; color: string; w: number; semilla: number}> = ({pts, u, color, w, semilla}) => {
  const q = pts.map((pt, i) => [pt[0] + (rnd(semilla + i) - 0.5) * 2.4, pt[1] + (rnd(semilla + i + 50) - 0.5) * 2.4]);
  const L = q.slice(1).reduce((a, b, i) => a + Math.hypot(b[0] - q[i][0], b[1] - q[i][1]), 0);
  return (
    <svg style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}} width={1} height={1}>
      <polyline points={q.map((a) => a.join(',')).join(' ')} fill="none" stroke={color} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round"
                strokeDasharray={L} strokeDashoffset={L * (1 - u)} />
    </svg>
  );
};

/** Texto que aparece desde su linea base (mascara), sin rebote. */
const Sube: React.FC<{u: number; children: React.ReactNode}> = ({u, children}) => (
  <span style={{display: 'inline-block', overflow: 'hidden', verticalAlign: 'bottom', paddingBottom: '0.08em', paddingTop: '0.24em', marginTop: '-0.24em'}}>
    <span style={{display: 'inline-block', transform: `translateY(${(1 - sal(u)) * 105}%)`}}>{children}</span>
  </span>
);

/** «*palabra*» marcada con subrayador amarillo que se pinta de izquierda a derecha cuando toca. */
const Marcado: React.FC<{texto: string; u: number; ama?: string; tinta?: string}> = ({texto, u, ama = AMA, tinta}) => (
  <>
    {texto.split(/(\*[^*]+\*)/).map((s, i) =>
      s.startsWith('*') ? (
        <span key={i} style={{backgroundImage: `linear-gradient(${ama}, ${ama})`, backgroundRepeat: 'no-repeat', backgroundPosition: tinta ? '0 60%' : '0 88%',
                              backgroundSize: `${(sal(u) * 100).toFixed(1)}% ${tinta ? 96 : 46}%`, padding: '0 0.06em', color: tinta && u > 0.5 ? tinta : undefined}}>{s.slice(1, -1)}</span>
      ) : (
        <span key={i}>{s}</span>
      ),
    )}
  </>
);

/** El «+» de las letras condensadas es diminuto y se lee como «−»: se dibuja con la sans gruesa. */
const signos = (t: any) =>
  typeof t !== 'string' || !t.includes('+')
    ? t
    : t.split('+').flatMap((x, k) => (k ? [<span key={k} style={{fontFamily: "'D Sans'", fontWeight: 900, fontSize: '0.92em'}}>+</span>, x] : [x]));

const ancla = (a?: string) => (a === 'i' ? '0%' : a === 'd' ? '-100%' : '-50%');

const Pieza: React.FC<{it: It; t: number; p: (k: number) => number; ctx: any; i: number; P: Pal}> = ({it, t: tp, p, ctx, i, P}) => {
  const col = (c?: string, dd = P.tinta) => (c ? P[c] ?? COL[c] ?? c : dd);
  const t = p(it.p ?? 0) - (it.dt ?? 0);
  if (t < 0) return null;
  const fuera = it.sale !== undefined ? c01(p(it.sale) / 8) : 0;
  if (fuera >= 1) return null;
  const op = (it.op ?? 1) * (1 - fuera);
  const x = it.x ?? 0;
  const y = it.y ?? 0;
  const pos: React.CSSProperties = {position: 'absolute', left: x, top: y, opacity: op};
  switch (it.k) {
    case 'traza':
      return <div style={{...pos, left: 0, top: 0}}><Traza pts={it.pts} u={c01(t / (it.dur ?? 18))} color={col(it.color, P.rojo)} w={it.w ?? 4} semilla={i * 7} /></div>;
    case 'tabla': {
      // rejilla de diagrama a trazo (Johnny Harris): las lineas se pasan del borde
      const {cols = 2, filas = 2, cw = 300, ch = 200, sobra = 26} = it;
      const ls: number[][][] = [];
      for (let r = 0; r <= filas; r++) ls.push([[x - sobra, y + r * ch], [x + cols * cw + sobra, y + r * ch]]);
      for (let c = 0; c <= cols; c++) ls.push([[x + c * cw, y - sobra], [x + c * cw, y + filas * ch + sobra]]);
      return (
        <div style={{position: 'absolute', left: 0, top: 0, opacity: op}}>
          {ls.map((l, j) => <Traza key={j} pts={l} u={c01((t - j * 3) / 14)} color={col(it.color, P.rojo)} w={it.w ?? 3} semilla={i * 31 + j} />)}
        </div>
      );
    }
    case 'pildora': {
      const u = sal(t / 11);
      const c = col(it.color, P.azul);
      return (
        <div style={{...pos, transform: `translate(${ancla(it.a)}, -50%)`, clipPath: `inset(-20% ${((1 - u) * 100).toFixed(1)}% -20% 0)`}}>
          <div style={{display: 'flex', alignItems: 'center', gap: 16, background: c, color: it.tinta ? col(it.tinta) : '#F4F1EA', borderRadius: (it.tam ?? 40) * 0.5,
                       padding: `${(it.tam ?? 40) * 0.32}px ${(it.tam ?? 40) * 0.7}px`, font: `400 ${it.tam ?? 40}px/1.05 '${P.cond}'`, letterSpacing: 1.5, textTransform: 'uppercase',
                       whiteSpace: 'nowrap', boxShadow: '0 3px 0 rgba(0,0,0,0.12)'}}>
            {it.icono && <Img src={staticFile('vox/media/' + it.icono + '.webp')} style={{height: (it.tam ?? 40) * 1.3, filter: 'brightness(0) invert(0.95)'}} />}
            <span>{signos(it.t)}</span>
          </div>
        </div>
      );
    }
    case 'rotulo':
      return (
        <div style={{...pos, transform: `translate(${ancla(it.a)}, -50%)`, font: `400 ${it.tam ?? 64}px/1 '${P.cond}'`, color: col(it.color), letterSpacing: (it.tam ?? 64) * 0.02,
                     textTransform: 'uppercase', whiteSpace: 'nowrap', textShadow: it.sombra ? '0 2px 18px rgba(0,0,0,0.55)' : undefined}}>
          <Sube u={t / 12}>{signos(it.t)}</Sube>
        </div>
      );
    case 'texto':
      return (
        <div style={{...pos, transform: `translate(${ancla(it.a)}, -50%)`, font: `600 ${it.tam ?? 26}px/1.25 'D Sans'`, color: col(it.color, P.texto), letterSpacing: 3,
                     textTransform: 'uppercase', whiteSpace: 'nowrap', opacity: op * c01((t - 4) / 8), textShadow: it.sombra ? '0 1px 10px rgba(0,0,0,0.6)' : undefined}}>
          {it.t}
        </div>
      );
    case 'titulo':
      return (
        <div style={{...pos, transform: `translate(${ancla(it.a)}, -50%)`, font: `${it.italica ? 'italic ' : ''}600 ${it.tam ?? 84}px/1.08 '${P.serif}'`, color: col(it.color),
                     width: it.ancho, textAlign: it.a === 'i' ? 'left' : it.a === 'd' ? 'right' : 'center', whiteSpace: it.ancho ? 'normal' : 'nowrap',
                     textShadow: it.sombra ? '0 2px 22px rgba(0,0,0,0.6)' : undefined}}>
          <Sube u={t / 13}><Marcado ama={P.ama} tinta={P.tintaMarca} texto={it.t} u={(p(it.marca ?? 99) - (it.dtMarca ?? 0)) / 14} /></Sube>
        </div>
      );
    case 'cifra': {
      const m = String(it.t).match(/[\d.,]+/);
      let s = String(it.t);
      if (m && !it.fija) {
        const fin = Number(m[0].replace(/\./g, '').replace(',', '.'));
        const dec = m[0].includes(',') ? m[0].split(',')[1].length : 0;
        const v = fin * sal(t / 26);
        const [e, f] = v.toFixed(dec).split('.');
        s = s.replace(m[0], t >= 26 ? m[0] : e.replace(/\B(?=(\d{3})+(?!\d))/g, '.') + (f ? ',' + f : ''));
      }
      return (
        <div style={{...pos, transform: `translate(${ancla(it.a)}, -50%)`, font: `700 ${it.tam ?? 220}px/1 '${P.serif}'`, color: col(it.color, P.rojo), whiteSpace: 'nowrap',
                     opacity: op * c01(t / 6), textShadow: it.sombra ? '0 3px 26px rgba(0,0,0,0.6)' : undefined}}>
          {s}
        </div>
      );
    }
    case 'silueta': {
      // objeto en color plano (como las siluetas rojas de Johnny Harris): la imagen hace de mascara
      const u = sal(t / 12);
      const url = `url(${staticFile('vox/media/' + it.src + '.webp')})`;
      return (
        <div style={{position: 'absolute', left: x - it.w / 2, top: y - (it.h ?? it.w * 0.66), width: it.w, height: it.h ?? it.w * 0.66, opacity: op,
                     background: col(it.color, P.rojo), WebkitMaskImage: url, maskImage: url, WebkitMaskSize: 'contain', maskSize: 'contain',
                     WebkitMaskRepeat: 'no-repeat', maskRepeat: 'no-repeat', WebkitMaskPosition: 'center bottom', maskPosition: 'center bottom',
                     clipPath: `inset(${((1 - u) * 100).toFixed(1)}% 0 0 0)`, transform: it.flip ? 'scaleX(-1)' : undefined}} />
      );
    }
    case 'foto': {
      const u = sal(t / 10);
      return (
        <Img src={staticFile('vox/media/' + it.src + '.webp')}
             style={{position: 'absolute', left: x - it.w / 2, top: y, width: it.w, transform: `translateY(-100%) scale(${0.97 + 0.03 * u})`, transformOrigin: '50% 100%', opacity: op * u,
                     filter: `drop-shadow(0 18px 24px rgba(0,0,0,0.28)) ${it.gris ? `grayscale(${it.gris})` : ''}`}} />
      );
    }
    case 'recorte': {
      // recorte de prensa recreado (cabecera del canal + fuente real debajo): papel con borde rasgado
      const w = it.w ?? 900;
      const u = sal(t / 12);
      const n = 26;
      const dientes = (lado: number) => Array.from({length: n + 1}, (_, j) => `${((j / n) * 100).toFixed(2)}% ${(lado + (lado ? -1 : 1) * rnd(i * 13 + j + lado) * 1.6).toFixed(2)}%`);
      const clip = `polygon(${[...dientes(0), ...dientes(100).reverse()].join(',')})`;
      return (
        <div style={{...pos, width: w, transform: `translate(-50%, -50%) rotate(${it.rot ?? -1.2}deg) translateY(${(1 - u) * 40}px)`, opacity: op * c01(t / 6),
                     filter: 'drop-shadow(0 16px 22px rgba(0,0,0,0.25))'}}>
          <div style={{background: '#FAF8F2', clipPath: clip, padding: '46px 54px 40px'}}>
            <div style={{display: 'flex', justifyContent: 'space-between', borderBottom: `2px solid ${TINTA}`, paddingBottom: 8, font: "700 20px 'C Old'", letterSpacing: 3, color: TINTA, textTransform: 'uppercase'}}>
              <span>{it.cabecera ?? 'Hemeroteca'}</span><span style={{fontWeight: 400}}>{it.fecha}</span>
            </div>
            <div style={{font: `700 ${it.tam ?? 64}px/1.1 'C Old'`, color: TINTA, margin: '26px 0 22px'}}>
              <Marcado texto={it.titular} u={(p(it.marca ?? 99) - (it.dtMarca ?? 0)) / 16} />
            </div>
            {Array.from({length: it.lineas ?? 5}, (_, j) => (
              <div key={j} style={{height: 12, margin: '12px 0', background: '#CFCAC0', width: `${j === (it.lineas ?? 5) - 1 ? 58 : 92 + rnd(j + i) * 8}%`, borderRadius: 3}} />
            ))}
            {it.fuente && <div style={{marginTop: 22, font: "600 18px 'D Sans'", letterSpacing: 3, color: '#77726A', textTransform: 'uppercase'}}>Fuente: {it.fuente}</div>}
          </div>
        </div>
      );
    }
    case 'circulo': {
      // ovalo a mano alrededor de algo: se dibuja con un pequeno rebase
      const {rx = 200, ry = 80} = it;
      const pts = Array.from({length: 46}, (_, j) => {
        const a = -Math.PI * 0.6 + (j / 45) * Math.PI * 2.15;
        const k = 1 + (rnd(i * 5 + j) - 0.5) * 0.05;
        return [x + Math.cos(a) * rx * k, y + Math.sin(a) * ry * k];
      });
      return <div style={{position: 'absolute', left: 0, top: 0, opacity: op}}><Traza pts={pts} u={c01(t / (it.dur ?? 16))} color={col(it.color, P.rojo)} w={it.w ?? 5} semilla={i * 3} /></div>;
    }
    case 'archivo': {
      // metraje en marco redondeado con vineta, como proyectado (Johnny Harris)
      const m = ctx?.clips?.[it.c ?? 0];
      if (!m) return null;
      const w = it.w ?? 1100;
      const h = w * 0.5625;
      const u = sal(t / 10);
      return (
        <div style={{position: 'absolute', left: x - w / 2, top: y - h / 2, width: w, height: h, borderRadius: 26, overflow: 'hidden', opacity: op * u,
                     transform: `scale(${0.98 + 0.02 * u})`, boxShadow: '0 20px 50px rgba(0,0,0,0.45)', filter: it.gris ? `grayscale(${it.gris}) contrast(1.05)` : undefined}}>
          <Metraje m={m} abs={ctx.f0 + (tp - t)} dur={99999} fps={ctx.fps} />
          <div style={{position: 'absolute', inset: 0, boxShadow: 'inset 0 0 120px 30px rgba(0,0,0,0.75)', borderRadius: 26}} />
        </div>
      );
    }
    case 'barra': {
      // barra horizontal que crece hasta su valor, etiqueta a la izquierda y cifra al final (Vox)
      const u = sal(t / (it.dur ?? 22));
      const h = it.h ?? 64;
      const c = col(it.color, P.rojo);
      return (
        <div style={{...pos, top: y - h / 2, height: h}}>
          {it.etiqueta && <div style={{position: 'absolute', right: 24, top: '50%', transform: 'translateY(-50%)', font: `400 ${it.tamE ?? 40}px/1 '${P.cond}'`,
                                        color: col(it.colorE), textTransform: 'uppercase', letterSpacing: 1.5, whiteSpace: 'nowrap', opacity: c01(t / 8)}}>{signos(it.etiqueta)}</div>}
          <div style={{position: 'absolute', left: 0, top: 0, height: h, width: it.w * u, background: c, borderRadius: 4}} />
          {it.valor && <div style={{position: 'absolute', left: it.w * u + 22, top: '50%', transform: 'translateY(-50%)', font: `700 ${it.tamV ?? h * 0.9}px/1 '${P.serif}'`,
                                     color: c, whiteSpace: 'nowrap', opacity: c01((t - 10) / 8)}}>{signos(it.valor)}</div>}
        </div>
      );
    }
    case 'mancha': {
      // poligono relleno (tierra de un mapa, zona): entra con fundido
      const pts = it.pts.map((a: number[]) => a.join(',')).join(' ');
      return (
        <svg style={{position: 'absolute', left: 0, top: 0, overflow: 'visible', opacity: op * c01(t / (it.dur ?? 14))}} width={1} height={1}>
          <polygon points={pts} fill={col(it.color, '#CFC8BA')} stroke="none" />
        </svg>
      );
    }
    case 'punto': {
      const r = it.r ?? 14;
      const u = sal(t / 8);
      const onda = (t % 50) / 50;
      const c = col(it.color, P.rojo);
      return (
        <div style={{position: 'absolute', left: x, top: y, opacity: op}}>
          {it.pulso !== false && <div style={{position: 'absolute', left: -r * (1 + 2.2 * onda), top: -r * (1 + 2.2 * onda), width: 2 * r * (1 + 2.2 * onda), height: 2 * r * (1 + 2.2 * onda),
                                                borderRadius: '50%', border: `3px solid ${c}`, opacity: (1 - onda) * 0.7 * c01(t / 10)}} />}
          <div style={{position: 'absolute', left: -r, top: -r, width: 2 * r, height: 2 * r, borderRadius: '50%', background: c, transform: `scale(${u})`,
                       border: '4px solid #F4F1EA', boxSizing: 'border-box'}} />
        </div>
      );
    }
    case 'flecha': {
      // traza con punta: la punta aparece al final del trazo
      const q: number[][] = it.pts;
      const u = c01(t / (it.dur ?? 18));
      const [a, b] = [q[q.length - 2], q[q.length - 1]];
      const ang = Math.atan2(b[1] - a[1], b[0] - a[0]);
      const L = it.punta ?? 26;
      const ala = (s: number) => [b[0] - L * Math.cos(ang + s * 0.5), b[1] - L * Math.sin(ang + s * 0.5)];
      return (
        <div style={{position: 'absolute', left: 0, top: 0, opacity: op}}>
          <Traza pts={q} u={u} color={col(it.color, P.rojo)} w={it.w ?? 5} semilla={i * 11} />
          {u >= 1 && <Traza pts={[ala(1), b, ala(-1)]} u={c01((t - (it.dur ?? 18)) / 5)} color={col(it.color, P.rojo)} w={it.w ?? 5} semilla={i * 13} />}
        </div>
      );
    }
    case 'nota':
      return (
        <div style={{...pos, transform: `translate(${ancla(it.a)}, -50%) rotate(${it.rot ?? -3}deg)`, font: `600 ${it.tam ?? 60}px/1.1 'C Mano'`, color: col(it.color, P.rojo), whiteSpace: 'nowrap',
                     clipPath: `inset(-30% ${((1 - c01(t / 18)) * 110 - 10).toFixed(1)}% -30% -4%)`}}>
          {it.t}
        </div>
      );
  }
  return null;
};

// ------------------------------------------------------------------ fondos
const Papel: React.FC<{P: Pal}> = ({P}) => (
  <AbsoluteFill style={{background: P.papel}}>
    <svg width="100%" height="100%" style={{position: 'absolute', inset: 0, opacity: Number(P.fibra), mixBlendMode: P.oscuro ? 'screen' : 'multiply'}}>
      <filter id="fibra"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7" /><feColorMatrix values="0 0 0 0 0.55  0 0 0 0 0.52  0 0 0 0 0.48  0 0 0 0.35 0" /></filter>
      <rect width="100%" height="100%" filter="url(#fibra)" />
    </svg>
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(255,255,255,0.18) 0%, rgba(0,0,0,0) 55%, rgba(60,50,40,0.22) 100%)'}} />
  </AbsoluteFill>
);

/** Metraje a sangre, sin oscurecer: el metraje es el protagonista. Empuje lento. */
const ClipSangre: React.FC<{ctx: any; t: number; dur: number}> = ({ctx, t, dur}) => {
  const clips: any[] = ctx?.clips ?? [];
  if (!clips.length) return <AbsoluteFill style={{background: '#0E0E0E'}} />;
  let k = 0;
  for (let j = 0; j < clips.length; j++) if (t >= clips[j].en) k = j;
  const c = clips[k];
  const fin = k + 1 < clips.length ? clips[k + 1].en : dur + 12;
  const u = c01((t - c.en) / Math.max(1, fin - c.en));
  return (
    <AbsoluteFill style={{background: '#0E0E0E', overflow: 'hidden'}}>
      <AbsoluteFill style={{transform: `scale(${1.03 + 0.07 * u})`}}>
        <Metraje key={k} m={c} abs={ctx.f0 + c.en} dur={fin - c.en + 2} fps={ctx.fps} />
      </AbsoluteFill>
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0) 55%, rgba(0,0,0,0.5) 100%)'}} />
    </AbsoluteFill>
  );
};

export const Lienzo: React.FC<EP> = ({d, t, dur, p, ctx}) => {
  const items: It[] = d.items ?? [];
  const cams: Cam[] = d.cam?.length ? d.cam : [{x: 960, y: 540, z: 1}];
  const c = camara(cams, p, t);
  const fondo = d.fondo ?? 'papel';
  const mundo = items.filter((it) => !it.fijo);
  const fijos = items.filter((it) => it.fijo);
  const P: Pal = {...DEF, ...(d.pal ?? {})};
  return (
    <AbsoluteFill style={{overflow: 'hidden'}}>
      {fondo === 'papel' ? <Papel P={P} /> : fondo === 'clip' ? <ClipSangre ctx={ctx} t={t} dur={dur} /> : <AbsoluteFill style={{background: '#0E0E0E'}} />}
      <AbsoluteFill style={{perspective: c.rx ? 1800 : undefined}}>
        <div style={{position: 'absolute', left: 0, top: 0, width: 1, height: 1, transformOrigin: '0 0',
                     transform: `translate(${960 - c.x * c.z}px, ${540 - c.y * c.z}px) scale(${c.z})${c.rx ? ` rotateX(${c.rx}deg)` : ''}`}}>
          {mundo.map((it, i) => <Pieza key={i} it={it} t={t} p={p} ctx={ctx} i={i} P={P} />)}
        </div>
      </AbsoluteFill>
      {fijos.map((it, i) => <Pieza key={'f' + i} it={it} t={t} p={p} ctx={ctx} i={100 + i} P={P} />)}
    </AbsoluteFill>
  );
};
