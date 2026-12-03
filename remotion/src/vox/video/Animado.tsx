import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {EP, Escena, Estilo, MarcaCtx, Spec, useFuentes, useMarca} from './base';
import {Metraje} from './capas';
import {A, Cifra, Defs, Escenario, FondoCtx, IdxCtx, Eti, FONDO, GRIS, PAL, Palabras, Sans, Serif, T, TINTA, c01, grad, io, pop, rebote, sal, tr} from './kit';
import {Detras, FondoReal, Sujeto, med} from './m_capas';
import {Im, deriva} from './m_vox';
import {ESCENAS} from './mercadona';
import {PRIMARK} from './primark';
import {CHUPA} from './chupachups';
import {Lienzo} from './lienzo';
import {Libre} from './libre';

/** Registro de escenas de cada tema (el spec dice cual: `tema`). Sin tema propio, las de Mercadona. */
const REGISTROS: Record<string, Record<string, React.FC<any>>> = {primark: PRIMARK, chupachups: CHUPA};

/**
 * Piel `anim`: el video entero como una sucesion de escenas animadas (ver
 * kit.tsx), con corte seco entre ellas. Tipos:
 *
 *   anim      una escena del registro ESCENAS (d.comp)
 *   cita      tarjeta de cita: las palabras entran con la voz
 *   capitulo  cartela de capitulo
 *   broll     metraje real a sangre, limpio, con un rotulo
 */
const Cita: React.FC<EP> = ({d, t, p, dur, ctx}) => {
  const partes: string[] = d.partes;
  // cada parte ocupa el tramo entre su paso y el siguiente (o el final)
  const ini = (k: number) => t - p(k + 1);
  const act = partes.reduce((a, _, k) => (p(k + 1) >= 0 ? k : a), 0);
  const fin = act + 1 < partes.length ? ini(act + 1) : d.nota ? ini(partes.length) : dur - 6;
  const u = c01((t - ini(act)) / Math.max(10, (fin - ini(act)) * 0.86));
  const n = partes[act].length;
  // con retrato: plano por capas (fondo real desenfocado, el nombre detras, la persona delante)
  const ret = med(ctx, 'c_roig');
  const tam = ret ? (n > 170 ? 46 : n > 110 ? 56 : n > 62 ? 72 : n > 20 ? 92 : 170) : n > 170 ? 56 : n > 110 ? 68 : n > 62 ? 86 : 104;
  const X = ret ? 720 : 160;
  const AN = ret ? 1100 : 1600;
  const Y = ret ? 400 : 300;
  const AL = ret ? 480 : 520;
  const inic = String(d.autor).split(' ').map((x: string) => x[0]).join('').slice(0, 2);
  return (
    <AbsoluteFill>
      {ret ? <FondoReal ctx={ctx} t={t} dur={dur} blur={13} luz={0.34} /> : <Escenario />}
      {ret && <Detras x={650} y={236} t={t - 2} tam={190} ancla="i">{d.autor}</Detras>}
      {ret && <Sujeto src={ret} x={400} y={1110} alto={900} t={t - 5} de="aba" />}
      {!ret && <div style={{position: 'absolute', left: 140, top: 96, font: "700 380px/1 'M Serif'", color: PAL.verde[0], opacity: tr(t, 0, 6), transform: `scale(${0.6 + 0.4 * rebote(t / 12, 1.6)})`, transformOrigin: '20% 30%'}}>“</div>}
      {d.previo && (
        <T x={ret ? X + 4 : 372} y={ret ? 366 : 236} ancla="i" op={tr(t, 6, 8)}>
          <Eti tam={28} color={ret ? '#B9FFD9' : '#C9CED8'}>{d.previo}</Eti>
        </T>
      )}
      {ret && <div style={{position: 'absolute', left: X - 34, top: Y + 30, width: 10, height: AL - 60, borderRadius: 5, background: PAL.verde[0], opacity: tr(t, 8, 8)}} />}
      {d.pregunta && p(1) < 6 && (
        <div style={{position: 'absolute', left: X, top: Y, width: AN, height: AL, display: 'flex', alignItems: 'center', opacity: tr(t, 6, 8) * (1 - tr(p(1), -4, 8))}}>
          <div style={{font: `600 ${ret ? 96 : 124}px/1.1 'M Serif'`, color: TINTA, letterSpacing: -2, transform: `translateY(${(1 - sal(tr(t, 6, 16))) * 40}px)`}}>{d.pregunta}</div>
        </div>
      )}
      <div style={{position: 'absolute', left: X, top: Y, width: AN, height: AL, display: 'flex', alignItems: 'center', opacity: d.pregunta ? tr(p(1), 0, 6) : 1}}>
        <div key={act} style={{font: `700 ${tam}px/1.2 'D Sans'`, color: TINTA, letterSpacing: -tam * 0.012}}>
          <Palabras texto={partes[act]} u={p(act + 1) < 0 ? 0 : u} />
        </div>
      </div>
      {ret ? (
        <T x={X + 4} y={930} ancla="i" op={tr(t, 8, 8)}>
          <Sans tam={30} peso={600} color="#D5DBE6">{d.cargo}{d.cuando ? ' · ' + d.cuando : ''}</Sans>
        </T>
      ) : (
        <div style={{position: 'absolute', left: 160, top: 850, display: 'flex', alignItems: 'center', gap: 28, opacity: tr(t, 4, 8)}}>
          <div style={{width: 112, height: 112, borderRadius: 56, background: grad('verde', 150), font: "700 50px/112px 'M Serif'", color: '#fff', textAlign: 'center', boxShadow: '0 12px 30px rgba(0,0,0,0.4)'}}>{inic}</div>
          <div>
            <div><Sans tam={46} peso={800}>{d.autor}</Sans></div>
            <div><Sans tam={28} peso={500} color={GRIS}>{d.cargo}{d.cuando ? ' · ' + d.cuando : ''}</Sans></div>
          </div>
        </div>
      )}
      {d.nota && p(partes.length + 1) >= 0 && (
        <div style={{position: 'absolute', left: X, top: ret ? 770 : 880, width: AN, opacity: tr(p(partes.length + 1), 0, 8)}}>
          <Serif tam={ret ? 54 : 42} it color="#FFD95A">{d.nota}</Serif>
        </div>
      )}
    </AbsoluteFill>
  );
};

/**
 * Cartela de capitulo por capas (cuando el guion le da `el`): foto real del capitulo
 * desenfocada y tenida con el color de la marca, el numero enorme detras, el objeto
 * del capitulo delante tapandolo, el titulo a la izquierda y algo desenfocado muy
 * cerca de camara. Todo entra en menos de medio segundo: algunas duran 1,5 s.
 */
const CapituloCapas: React.FC<EP> = ({d, t, p, dur, ctx}) => {
  const marca = useMarca();
  const trozos = String(d.titulo).split(/(\*[^*]+\*)/g).filter(Boolean);
  const cam = deriva(t, 0, Math.max(dur, 40), 70, 0.07);
  const num = String(d.num).padStart(2, '0');
  const tinte = marca.oscuro ?? '#5A1014';
  const hayClip = ((ctx as any)?.clips ?? []).length > 0;
  const es = marca.estilo ?? {};
  const franja = es.cartela === 'franja';
  const acento = es.tinta ?? '#FFE27A';
  return (
    <AbsoluteFill style={{overflow: 'hidden'}}>
      {hayClip ? <FondoReal ctx={ctx} t={t} dur={dur} blur={6} luz={0.62} /> : <Escenario />}
      {franja ? (
        <>
          <AbsoluteFill style={{background: `linear-gradient(90deg, ${tinte}CC 0%, ${tinte}66 60%, ${tinte}22 100%)`}} />
          {/* franja inclinada de color de marca que entra barriendo */}
          <div style={{position: 'absolute', top: -200, height: 1480, left: -420 + 1500 * io(tr(t, 0, 9)) - 1500, width: 1500, background: marca.color, transform: 'skewX(-12deg)', boxShadow: '30px 0 80px rgba(0,0,0,0.45)'}} />
          <div style={{position: 'absolute', top: -200, height: 1480, left: -420 + 1500 * io(tr(t, 2, 9)) - 1500 + 1500, width: 26, background: acento, transform: 'skewX(-12deg)'}} />
        </>
      ) : (
        <AbsoluteFill style={{background: `linear-gradient(90deg, ${tinte}F2 0%, ${tinte}D9 38%, ${tinte}73 70%, ${tinte}40 100%)`}} />
      )}
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0.35) 0%, rgba(0,0,0,0) 30%, rgba(0,0,0,0) 65%, rgba(0,0,0,0.55) 100%)'}} />
      {/* el numero, detras del objeto */}
      <div style={{position: 'absolute', left: (d.nx ?? 1360) - cam.x * 0.4, top: 520, width: 0, height: 0}}>
        <div style={{position: 'absolute', transform: `translate(-50%, -50%) scale(${(0.86 + 0.14 * sal(tr(t, 0, 12))) * (1 + cam.s * 0.4)})`, opacity: tr(t, 0, 5), font: "700 800px/1 'M Serif'", letterSpacing: -40, whiteSpace: 'nowrap', ...(franja ? {color: acento} : es.cartela === 'contorno' ? {color: 'rgba(255,255,255,0.06)', WebkitTextStroke: `7px ${acento}`} : {backgroundImage: 'linear-gradient(180deg, #FFF3C4 0%, #FFD95A 55%, #F2A20B 100%)', WebkitBackgroundClip: 'text', backgroundClip: 'text', color: 'transparent'}), filter: 'drop-shadow(0 30px 60px rgba(0,0,0,0.45))'}}>{num}</div>
      </div>
      {d.el && <Im src={d.el} x={d.ex ?? 1360} y={d.ey ?? 1150} w={d.ew ?? 600} t={t - 2} de="aba" z={1} rot={d.erot ?? 0} cam={cam} />}
      {/* texto */}
      <div style={{position: 'absolute', left: 120, top: 300, width: 860}}>
        <div style={{display: 'flex', alignItems: 'center', gap: 18, opacity: tr(t, 0, 5)}}>
          <div style={{height: 6, width: 90 * io(tr(t, 0, 10)), borderRadius: 3, background: acento}} />
          <Eti tam={30} color="rgba(255,255,255,0.92)">Capítulo {d.num}</Eti>
        </div>
        <div style={{marginTop: 26, font: "600 120px/1.02 'M Serif'", color: '#fff', letterSpacing: es.mayus ? 1 : -2.5, textTransform: es.mayus ? 'uppercase' : undefined, textShadow: '0 10px 40px rgba(0,0,0,0.45)'}}>
          {trozos.map((x, i) => (
            <span key={i} style={{display: 'inline-block', marginRight: 26, opacity: tr(t, 1 + i * 3, 5), transform: `translateY(${(1 - sal(tr(t, 1 + i * 3, 10))) * 46}px)`, color: x.startsWith('*') ? acento : '#fff'}}>
              {x.startsWith('*') ? x.slice(1, -1) : x}
            </span>
          ))}
        </div>
        {d.sub && (
          <div style={{marginTop: 30, maxWidth: 620, opacity: tr(p(1), 0, 6), transform: `translateY(${(1 - sal(tr(p(1), 0, 10))) * 20}px)`}}>
            <Sans tam={36} peso={600} color="rgba(255,255,255,0.9)">{d.sub}</Sans>
          </div>
        )}
      </div>
      {/* muy cerca de camara, desenfocado */}
      {d.el2 && <Im src={d.el2} x={d.e2x ?? 1820} y={d.e2y ?? 1230} w={d.e2w ?? 620} t={t} de="nada" z={1.8} blur={11} luz={0.75} rot={d.e2rot ?? -12} cam={cam} />}
    </AbsoluteFill>
  );
};

const Capitulo: React.FC<EP> = (ep) => {
  const {d, t, p} = ep;
  const marca = useMarca();
  if (d.el) return <CapituloCapas {...ep} />;
  const trozos = String(d.titulo).split(/(\*[^*]+\*)/g).filter(Boolean);
  return (
    <AbsoluteFill>
      <Escenario tipo={marca.nombre === 'PRIMARK' ? 'cian' : marca.nombre === 'CHUPA CHUPS' ? 'rojo' : 'verde'} />
      <T x={330} y={540} op={tr(t, 0, 6)} s={0.7 + 0.3 * rebote(t / 14, 1.3)}>
        <span style={{font: "700 760px/1 'M Serif'", color: 'transparent', WebkitTextStroke: '5px rgba(255,255,255,0.32)'}}>{d.num}</span>
      </T>
      <T x={620} y={380} ancla="i" op={tr(t, 3, 6)}>
        <Eti tam={32} color="rgba(255,255,255,0.8)">Capítulo {d.num}</Eti>
      </T>
      <div style={{position: 'absolute', left: 620, top: 430, width: 1180, font: "600 104px/1.08 'M Serif'", color: '#fff', letterSpacing: -1.5, opacity: tr(t, 4, 7), transform: `translateY(${(1 - sal(tr(t, 4, 14))) * 40}px)`}}>
        {trozos.map((x, i) => (x.startsWith('*') ? <span key={i} style={{color: '#FFE27A'}}>{x.slice(1, -1)}</span> : <span key={i}>{x}</span>))}
      </div>
      {d.sub && (
        <div style={{position: 'absolute', left: 620, top: 760, width: 1100, opacity: tr(p(1), 0, 8)}}>
          <Sans tam={36} peso={500} color="rgba(255,255,255,0.86)">{d.sub}</Sans>
        </div>
      )}
      <div style={{position: 'absolute', left: 620, top: 720, height: 8, width: 240 * io(tr(t, 6, 16)), borderRadius: 4, background: '#FFE27A'}} />
    </AbsoluteFill>
  );
};

/** Metraje real a sangre, sin velo: un respiro entre animaciones. Cortes secos entre clips. */
const Broll: React.FC<EP & {e: Escena; f: number; fps: number}> = ({d, t, p, e, f, fps}) => {
  const clips: any[] = e.fondoClip ?? [];
  let k = 0;
  for (let j = 0; j < clips.length; j++) if (t >= clips[j].en) k = j;
  const c = clips[k];
  const fin = k + 1 < clips.length ? clips[k + 1].en : e.f1 - e.f0 + 12;
  const u = c01((t - c.en) / Math.max(1, fin - c.en));
  const fr: any[] = d.frases ?? [];
  let a = -1;
  fr.forEach((x, i) => {
    if (p(x.paso ?? i) >= 0) a = i;
  });
  return (
    <AbsoluteFill style={{background: FONDO, overflow: 'hidden'}}>
      <AbsoluteFill style={{transform: `scale(${1.04 + 0.05 * u})`, filter: 'saturate(1.08) contrast(1.05)'}}>
        <Metraje key={k} m={c} abs={e.f0 + c.en} dur={fin - c.en + 2} fps={fps} />
      </AbsoluteFill>
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(8,10,14,0.0) 45%, rgba(8,10,14,0.78) 100%)'}} />
      {d.anio && (
        <T x={960} y={470} op={tr(t, 2, 6)} s={0.8 + 0.2 * rebote(t / 12)}>
          <span style={{font: "500 520px/1 'M Serif'", color: '#fff', textShadow: '0 20px 80px rgba(0,0,0,0.5)', letterSpacing: -14}}>{d.anio}</span>
        </T>
      )}
      {a >= 0 && (
        <div key={a} style={{position: 'absolute', left: 120, right: 120, bottom: 110, textAlign: d.centro ? 'center' : 'left'}}>
          {fr[a].k && (
            <div style={{marginBottom: 14, opacity: tr(p(fr[a].paso ?? a), 0, 6)}}>
              <Chip2>{fr[a].k}</Chip2>
            </div>
          )}
          <div style={{font: `600 ${fr[a].tam ?? 84}px/1.1 'M Serif'`, color: '#fff', textShadow: '0 4px 30px rgba(0,0,0,0.6)', letterSpacing: -1, opacity: tr(p(fr[a].paso ?? a), 0, 5), transform: `translateY(${(1 - sal(tr(p(fr[a].paso ?? a), 0, 12))) * 30}px)`}}>
            {String(fr[a].t).split(/(\*[^*]+\*)/g).filter(Boolean).map((x: string, i: number) => (x.startsWith('*') ? <span key={i} style={{color: '#FFE27A'}}>{x.slice(1, -1)}</span> : <span key={i}>{x}</span>))}
          </div>
        </div>
      )}
    </AbsoluteFill>
  );
};
const Chip2: React.FC<{children: React.ReactNode}> = ({children}) => (
  <span style={{display: 'inline-block', font: "700 26px/1 'D Sans'", letterSpacing: 3.6, textTransform: 'uppercase', color: '#0B0C10', background: '#2BE38A', padding: '10px 16px 8px', borderRadius: 8}}>{children}</span>
);

/**
 * Transicion entre dos planos (solo en las cartelas y en los planos con `trans`): unas franjas de
 * color cruzan el cuadro y tapan el corte justo en su mitad.
 *   barrido  franjas inclinadas de izquierda a derecha
 *   cortina  paneles verticales que caen y se levantan
 *   zoom     destello y empuje desde el centro
 */
const Transiciones: React.FC<{spec: Spec; f: number; es: Estilo}> = ({spec, f, es}) => {
  const tipo = es.trans ?? 'corte';
  if (tipo === 'corte') return null;
  const cols = es.colores ?? [spec.marca.color, spec.marca.acento, '#0B0C10'];
  const L = 9; // fotogramas a cada lado del corte
  const e = spec.escenas.find((x, i) => i > 0 && (x.tipo === 'capitulo' || (x as any).trans) && Math.abs(f - x.f0) <= L);
  if (!e) return null;
  const u = (f - e.f0 + L) / (2 * L); // 0..1, el corte en 0,5
  if (tipo === 'zoom') {
    const a = 1 - Math.abs(u - 0.5) * 2;
    return <AbsoluteFill style={{background: `radial-gradient(circle at center, #fff ${Math.round(a * 30)}%, ${cols[0]}00 ${Math.round(20 + a * 80)}%)`, opacity: a, pointerEvents: 'none'}} />;
  }
  if (tipo === 'cortina') {
    return (
      <AbsoluteFill style={{pointerEvents: 'none'}}>
        {[0, 1, 2, 3, 4].map((k) => {
          const v = c01((u - k * 0.015) / 0.94);
          const y = v < 0.45 ? -100 + io(v / 0.45) * 100 : v < 0.55 ? 0 : io((v - 0.55) / 0.45) * 100;
          return <div key={k} style={{position: 'absolute', left: `${k * 20}%`, width: '20.2%', top: `${y}%`, height: '100%', background: cols[k % cols.length]}} />;
        })}
      </AbsoluteFill>
    );
  }
  return (
    <AbsoluteFill style={{pointerEvents: 'none', overflow: 'hidden'}}>
      {cols.map((c, k) => {
        const v = c01((u - k * 0.06) / 0.82);
        const x = -170 + io(v) * 340; // % del ancho
        return <div key={k} style={{position: 'absolute', top: '-20%', height: '140%', left: `${x - 10}%`, width: '120%', background: c, transform: 'skewX(-14deg)', boxShadow: '0 0 60px rgba(0,0,0,0.35)'}} />;
      })}
    </AbsoluteFill>
  );
};

/**
 * Un objeto del video (el avion, la maleta, la moto...) cruza la pantalla muy cerca de camara justo en el
 * corte, en un sentido u otro (siempre de frente: la imagen mira a la derecha), y tapa el salto: la escena siguiente aparece detras de el.
 */
const Cruce: React.FC<{spec: Spec; f: number; es: Estilo}> = ({spec, f, es}) => {
  const obs = es.objetos ?? [];
  if (!obs.length) return null;
  const cada = es.cadaObjeto ?? 2;
  const L = 11;
  const idx = spec.escenas.findIndex((x, i) => i > 0 && x.tipo !== 'capitulo' && !(x as any).trans && i % cada === 0 && Math.abs(f - x.f0) <= L);
  if (idx < 0) return null;
  const e = spec.escenas[idx];
  const u = (f - e.f0 + L) / (2 * L);
  const k = io(u);
  const src = obs[Math.floor(idx / cada) % obs.length];
  const dir = (Math.floor(idx / cada) % 2) ? 1 : -1;
  const x = dir < 0 ? 2500 - 3900 * k : -1400 + 3900 * k;
  const vel = Math.sin(Math.PI * u);
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <Img src={staticFile('vox/media/' + src + '.webp')} style={{position: 'absolute', left: x - 1300, top: 540, width: 2600, transform: `translateY(-50%) rotate(${dir * -8 * (u - 0.5)}deg) scaleX(${dir < 0 ? -1 : 1})`, filter: `blur(${(2 + 9 * vel).toFixed(1)}px) drop-shadow(0 40px 60px rgba(0,0,0,0.6))`}} />
    </AbsoluteFill>
  );
};

export const Animado: React.FC<{spec: Spec}> = ({spec}) => {
  const ok = useFuentes(spec?.marca?.estilo?.fuentes);
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  if (!ok || !spec?.escenas?.length) return <AbsoluteFill style={{background: FONDO}} />;
  const es: Estilo = spec.marca?.estilo ?? {};
  return (
    <MarcaCtx.Provider value={spec.marca}>
      <AbsoluteFill style={{background: FONDO, overflow: 'hidden', filter: es.filtro}}>
        <Defs />
        {spec.escenas.map((e, idx) => {
          const t = f - e.f0;
          const dur = e.f1 - e.f0;
          if (t < 0 || t >= dur) return null;
          const pasos = e.pasos ?? [0];
          const p = (k: number) => (pasos[k] !== undefined ? t - pasos[k] : k === 0 ? t : -1e6);
          const ep: EP = {d: e.d, t, dur, p, ancho: 1920, ctx: {f0: e.f0, f, fps, medios: e.medios ?? [], clips: e.fondoClip}};
          const C = e.tipo === 'anim' ? e.d.comp === 'libre' ? Libre : e.d.comp === 'lienzo' ? Lienzo : (REGISTROS[spec.tema ?? ''] ?? ESCENAS)[e.d.comp] : e.tipo === 'cita' ? Cita : e.tipo === 'capitulo' ? Capitulo : null;
          const claro = e.d?.claro;
          // empujon de entrada: el corte seco se nota menos y cada plano «aterriza»
          const g = es.golpe && idx > 0 && e.tipo !== 'capitulo' ? 1 - sal(c01(t / 7)) : 0;
          // transicion propia en cada corte (estilo.cortes, repartidas por planos)
          const L = 8;
          const cs = es.cortes ?? [];
          const tin = cs.length && idx > 0 ? cs[idx % cs.length] : 'corte';
          const tout = cs.length && idx + 1 < spec.escenas.length ? cs[(idx + 1) % cs.length] : 'corte';
          const a = tin !== 'corte' && t < L ? 1 - sal(c01(t / L)) : 0; // entra
          const b = tout !== 'corte' && t > dur - L ? io(c01((t - (dur - L)) / L)) : 0; // sale
          const efecto = (k: string, q: number, dir: number) =>
            k === 'whip' ? {tf: `translateX(${dir * q * 12}%) scale(${1 + 0.3 * q})`, fl: `blur(${(q * 18).toFixed(1)}px)`} :
            k === 'whipv' ? {tf: `translateY(${dir * q * 12}%) scale(${1 + 0.3 * q})`, fl: `blur(${(q * 16).toFixed(1)}px)`} :
            k === 'zoom' ? {tf: `scale(${dir > 0 ? 1 + 0.35 * q : 1 + 0.6 * q})`, fl: `blur(${(q * 12).toFixed(1)}px)`} :
            k === 'giro' ? {tf: `perspective(1600px) rotateY(${dir * q * 22}deg) scale(${1 + 0.25 * q})`, fl: `blur(${(q * 6).toFixed(1)}px)`} :
            k === 'flash' ? {tf: '', fl: `brightness(${(1 + q * 3).toFixed(2)})`} : {tf: '', fl: ''};
          const ea = a ? efecto(tin, a, 1) : {tf: '', fl: ''};
          const eb = b ? efecto(tout, b, -1) : {tf: '', fl: ''};
          const tfc = [g ? `scale(${1 + 0.045 * g})` : '', ea.tf, eb.tf].join(' ').trim();
          const flc = [g ? `blur(${(5 * g).toFixed(2)}px)` : '', ea.fl, eb.fl].join(' ').trim();
          return (
            <AbsoluteFill key={e.id} style={{background: FONDO, transform: tfc || undefined, filter: flc || undefined}}>
              <IdxCtx.Provider value={idx}>
                <FondoCtx.Provider value={e.tipo === 'anim' && e.fondoClip ? <FondoReal ctx={ep.ctx} t={t} dur={dur} blur={13} luz={0.3} /> : null}>
                  {e.tipo === 'broll' ? <Broll {...ep} e={e} f={f} fps={fps} /> : C ? <C {...ep} /> : null}
                </FondoCtx.Provider>
              </IdxCtx.Provider>
              {e.fuente && (
                <div style={{position: 'absolute', left: claro ? 60 : 46, bottom: claro ? 34 : 28, font: "500 18px 'D Sans'", letterSpacing: 2, textTransform: 'uppercase', color: claro ? 'rgba(20,30,50,0.55)' : 'rgba(255,255,255,0.6)', opacity: c01((t - 12) / 10), ...(claro ? {} : {background: 'rgba(8,9,12,0.55)', padding: '6px 14px', borderRadius: 9})}}>
                  Fuente: {e.fuente}
                </div>
              )}
            </AbsoluteFill>
          );
        })}
        <Transiciones spec={spec} f={f} es={es} />
        <Cruce spec={spec} f={f} es={es} />
        {es.cine && (
          <>
            <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: 92, background: '#000'}} />
            <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: 92, background: '#000'}} />
          </>
        )}
        <AbsoluteFill style={{background: `radial-gradient(ellipse at center, rgba(0,0,0,0) 62%, rgba(0,0,0,${es.vineta ?? 0.26}) 100%)`, pointerEvents: 'none'}} />
        {/* grano de pelicula, igual en todo el video: quita el aspecto de vector limpio */}
        <AbsoluteFill style={{overflow: 'hidden', mixBlendMode: 'overlay', opacity: es.grano ?? 0.17, pointerEvents: 'none'}}>
          <Img src={staticFile('vox/media/grano.jpg')} style={{position: 'absolute', width: 2400, height: 1400, left: -((Math.floor(f / 2) * 173) % 440), top: -((Math.floor(f / 2) * 97) % 300)}} />
        </AbsoluteFill>
      </AbsoluteFill>
    </MarcaCtx.Provider>
  );
};
export {A, Cifra};
