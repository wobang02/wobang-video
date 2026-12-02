import React from 'react';
import {
  AbsoluteFill, Audio, Easing, Img, Sequence, continueRender, delayRender, interpolate, staticFile, useCurrentFrame,
} from 'remotion';
import {HIGHLIGHT, PAL, PIXEL_FONT, SANS_FONT, color} from './palette';
import type {Key, Line, Obj, Scene, Timeline} from './types';

// Everything is laid out on the 270x480 pixel-art canvas and scaled x4 to 1080x1920.
const LW = 270, LH = 480, SCALE = 4;
const BOX = {x: 10, y: 300, w: 228, h: 66};   // dialogue box, clear of Shorts/Reels UI

const fontHandle = delayRender('fonts');
Promise.all(
  [[PIXEL_FONT, 'brand/fonts/Galmuri11-Bold.woff2'], [SANS_FONT, 'brand/fonts/Pretendard-ExtraBold.woff2']].map(
    ([family, src]) => new FontFace(family, `url(${staticFile(src)})`).load().then((f) => document.fonts.add(f)),
  ),
).then(() => continueRender(fontHandle), (err) => { throw err; });

const pixelated: React.CSSProperties = {imageRendering: 'pixelated'};

/** Value of `prop` at frame f from keyframes (ease in-out), falling back to the object's static value. */
function val(o: Obj, prop: keyof Key, f: number, dflt: number): number {
  const ks = o.keys.filter((k) => k[prop] !== undefined);
  const base = (o[prop as keyof Obj] as number | undefined) ?? dflt;
  if (!ks.length) return base;
  if (ks.length === 1 || f <= ks[0].f) return ks[0][prop] as number;
  return interpolate(f, ks.map((k) => k.f), ks.map((k) => k[prop] as number), {
    easing: Easing.inOut(Easing.cubic), extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
  });
}

const ObjView: React.FC<{o: Obj; f: number}> = ({o, f}) => {
  let x = val(o, 'x', f, 0), y = val(o, 'y', f, 0);
  let s = val(o, 'scale', f, 1), op = val(o, 'opacity', f, 1);
  const rot = val(o, 'rot', f, 0);
  if (o.orbit) {
    const a = (o.orbit.start ?? 0) + (2 * Math.PI * f) / (o.orbit.sec * 30);
    x = o.orbit.cx + o.orbit.r * Math.cos(a);
    y = o.orbit.cy + o.orbit.r * Math.sin(a);
  }
  if (o.loop === 'float') y += Math.sin(f / 18) * 2;
  if (o.loop === 'bob') y -= Math.abs(Math.sin(f / 5)) * 4;
  if (o.loop === 'pulse') s *= 1 + 0.06 * Math.sin(f / 5);
  if (o.loop === 'twinkle') op *= 0.55 + 0.45 * Math.abs(Math.sin(f / 9 + x));
  x = Math.round(x); y = Math.round(y);   // snap to the pixel grid
  if (op <= 0.001) return null;
  const place: React.CSSProperties = {
    position: 'absolute', left: x, top: y, opacity: op,
    transform: `translate(-50%, -50%) scale(${s}) rotate(${rot}deg)`,
  };

  if (o.type === 'line') {
    const p = val(o, 'p', f, 1);
    const x2 = (o.x1 ?? 0) + ((o.x2 ?? 0) - (o.x1 ?? 0)) * p, y2 = (o.y1 ?? 0) + ((o.y2 ?? 0) - (o.y1 ?? 0)) * p;
    return (
      <svg width={LW} height={LH} style={{position: 'absolute', left: 0, top: 0, opacity: op}}>
        <line x1={o.x1} y1={o.y1} x2={x2} y2={y2} stroke={color(o.color)} strokeWidth={o.width ?? 2}
          strokeDasharray="4 3" shapeRendering="crispEdges" />
      </svg>
    );
  }
  if (o.type === 'text') {
    return (
      <div style={{...place, whiteSpace: 'pre', textAlign: 'center', color: color(o.color), fontSize: o.size ?? 12,
        fontFamily: o.font === 'sans' ? SANS_FONT : PIXEL_FONT, lineHeight: 1.2,
        textShadow: `1px 1px 0 ${PAL.K}, -1px 1px 0 ${PAL.K}, 1px -1px 0 ${PAL.K}, -1px -1px 0 ${PAL.K}`}}>
        {o.text}
      </div>
    );
  }
  let src = o.src ?? '';
  if (o.type === 'hero') {
    const pose = o.pose ?? 'idle';
    src = `brand/hero_${pose}.png`;
    if (pose === 'idle' && f % 90 > 84) src = 'brand/hero_blink.png';
    if (pose === 'walk') {
      src = Math.floor(f / 5) % 2 ? 'brand/hero_walk.png' : 'brand/hero_idle.png';
      place.top = y - (Math.floor(f / 5) % 2);
    }
  }
  return <Img src={staticFile(src)} style={{...place, ...pixelated}} />;
};

/** Renders `text`, colouring every occurrence of the highlight words; chars beyond `shown` are invisible. */
const Rich: React.FC<{text: string; hl: string[]; shown: number}> = ({text, hl, shown}) => {
  const isHl = new Array(text.length).fill(false);
  for (const w of hl) for (let i = text.indexOf(w); i >= 0; i = text.indexOf(w, i + 1)) isHl.fill(true, i, i + w.length);
  return (
    <>
      {[...text].map((ch, i) =>
        ch === '\n' ? <br key={i} /> : (
          <span key={i} style={{color: isHl[i] ? HIGHLIGHT : PAL.W, opacity: i < shown ? 1 : 0}}>{ch}</span>
        ),
      )}
    </>
  );
};

const Dialogue: React.FC<{line: Line; f: number}> = ({line, f}) => {
  const shown = Math.floor(interpolate(f, [0, 12], [0, line.text.length], {extrapolateRight: 'clamp'}));
  return (
    <div style={{position: 'absolute', left: BOX.x, top: BOX.y, width: BOX.w, height: BOX.h, background: PAL.K,
      border: `2px solid ${PAL.W}`, outline: `2px solid ${PAL.K}`, boxShadow: `inset 0 0 0 1px ${PAL.g}`, boxSizing: 'border-box',
      display: 'flex', alignItems: 'center', justifyContent: 'center', padding: '0 8px'}}>
      <div style={{position: 'absolute', left: 6, top: -9, background: PAL.y, color: PAL.K, fontFamily: PIXEL_FONT,
        fontSize: 8, padding: '1px 4px', border: `1px solid ${PAL.K}`}}>누리</div>
      <div style={{fontFamily: SANS_FONT, fontSize: 14, lineHeight: 1.35, textAlign: 'center', wordBreak: 'keep-all'}}>
        <Rich text={line.text} hl={line.hl} shown={shown} />
      </div>
      {shown >= line.text.length && Math.floor(f / 10) % 2 === 0 && (
        <div style={{position: 'absolute', right: 6, bottom: 3, color: PAL.y, fontFamily: PIXEL_FONT, fontSize: 7}}>▼</div>
      )}
    </div>
  );
};

const Hud: React.FC<{f: number; total: number}> = ({f, total}) => (
  <>
    <div style={{position: 'absolute', left: 10, top: 24, background: PAL.K, color: PAL.W, fontFamily: PIXEL_FONT,
      fontSize: 9, padding: '2px 5px', border: `1px solid ${PAL.y}`}}>교과서 너머</div>
    <div style={{position: 'absolute', right: 10, top: 25, display: 'flex', alignItems: 'center', gap: 3,
      fontFamily: PIXEL_FONT, fontSize: 7, color: PAL.y}}>
      EXP
      <div style={{width: 60, height: 7, background: PAL.K, border: `1px solid ${PAL.W}`}}>
        <div style={{width: `${(100 * f) / total}%`, height: '100%', background: PAL.y}} />
      </div>
    </div>
  </>
);

/** Pixel stripe wipe at the start of a scene. */
const Wipe: React.FC<{f: number}> = ({f}) => {
  if (f > 14) return null;
  return (
    <>
      {Array.from({length: 8}, (_, i) => {
        const w = LW * (1 - Math.min(1, Math.max(0, (f - i * 0.8) / 6)));
        return <div key={i} style={{position: 'absolute', top: i * 60, left: i % 2 ? LW - w : 0, width: Math.round(w),
          height: 60, background: PAL.K}} />;
      })}
    </>
  );
};

const Ending: React.FC<{f: number; knowledge: string; lineFrom: number}> = ({f, knowledge, lineFrom}) => {
  const pop = interpolate(f, [4, 12, 16], [0, 1.2, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const card = interpolate(f, [16, 24], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const outro = interpolate(f, [lineFrom, lineFrom + 8], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const glow = `1px 1px 0 ${PAL.K}, -1px 1px 0 ${PAL.K}, 1px -1px 0 ${PAL.K}, -1px -1px 0 ${PAL.K}, 0 3px 0 ${PAL.r}`;
  return (
    <>
      <AbsoluteFill style={{background: PAL.K, opacity: 0.6}} />
      {[[40, 90], [228, 110], [60, 220], [214, 240], [135, 70]].map(([x, y], i) => (
        <ObjView key={i} f={f + i * 7} o={{type: 'sprite', src: 'brand/icon_spark.png', x, y, scale: 2, loop: 'twinkle', keys: []}} />
      ))}
      <ObjView f={f} o={{type: 'sprite', src: 'brand/icon_star.png', x: 135, y: 92, scale: 3 * pop, loop: 'float', keys: []}} />
      <div style={{position: 'absolute', left: 0, width: LW, top: 118, textAlign: 'center', fontFamily: PIXEL_FONT,
        fontSize: 24, color: PAL.y, textShadow: glow, transform: `scale(${pop})`}}>KNOWLEDGE +1</div>
      <div style={{position: 'absolute', left: 30, width: 210, top: 158, opacity: card, background: PAL.N,
        border: `2px solid ${PAL.y}`, padding: '5px 8px', boxSizing: 'border-box', textAlign: 'center'}}>
        <div style={{fontFamily: PIXEL_FONT, fontSize: 7, color: PAL.c}}>획득한 지식</div>
        <div style={{fontFamily: SANS_FONT, fontSize: 12, color: PAL.W, wordBreak: 'keep-all', whiteSpace: 'pre-line'}}>{knowledge}</div>
      </div>
      <ObjView f={f} o={{type: 'hero', pose: 'cheer', x: 135, y: 250, scale: 3, loop: 'bob', keys: []}} />
      <div style={{position: 'absolute', left: 0, width: LW, top: 312, textAlign: 'center', fontFamily: PIXEL_FONT,
        fontSize: 17, color: PAL.W, textShadow: glow, opacity: outro, transform: `translateY(${(1 - outro) * 6}px)`}}>
        오늘도 교과서 너머로!
      </div>
    </>
  );
};

export const Short: React.FC<Timeline> = (t) => {
  const frame = useCurrentFrame();
  const speaking = (f: number) => t.lines.some((l) => f >= l.from && f < l.from + l.speechDur);
  const bgmVolume = (f: number) => {
    // duck under narration with ~8-frame ramps, fade out at the end
    let d = 99;
    for (const l of t.lines) d = Math.min(d, Math.max(0, l.from - f, f - (l.from + l.speechDur)));
    const v = speaking(f) ? 0.05 : interpolate(d, [0, 8], [0.05, 0.12], {extrapolateRight: 'clamp'});
    return v * interpolate(f, [t.durationInFrames - 30, t.durationInFrames], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  };
  const line = t.lines.find((l) => frame >= l.from && frame < l.from + l.dur);
  const ending = t.scenes.find((s) => s.id === 'ending');

  return (
    <AbsoluteFill style={{background: PAL.K}}>
      <div style={{position: 'absolute', width: LW, height: LH, transform: `scale(${SCALE})`, transformOrigin: '0 0', overflow: 'hidden'}}>
        {t.scenes.map((s: Scene) => (
          <Sequence key={s.id} from={s.from} durationInFrames={s.dur} layout="none">
            <SceneView s={s} />
            {s.id === 'ending' && <EndingAt s={s} t={t} />}
          </Sequence>
        ))}
        <Hud f={frame} total={t.durationInFrames} />
        {line && line.scene !== 'ending' && <Dialogue line={line} f={frame - line.from} />}
        {t.scenes.map((s) => s.from > 0 && frame >= s.from && <Wipe key={s.id} f={frame - s.from} />)}
      </div>

      {t.lines.map((l, i) => (
        <Sequence key={i} from={l.from} layout="none"><Audio src={staticFile(l.audio)} /></Sequence>
      ))}
      <Audio src={staticFile('brand/audio/bgm.wav')} volume={bgmVolume} loop />
      <Sequence from={0} durationInFrames={20} layout="none"><Audio src={staticFile('brand/audio/blip.wav')} volume={0.3} /></Sequence>
      {t.scenes.filter((s) => s.from > 0 && s.id !== 'ending').map((s) => (
        <Sequence key={s.id} from={s.from} durationInFrames={15} layout="none"><Audio src={staticFile('brand/audio/whoosh.wav')} volume={0.2} /></Sequence>
      ))}
      {ending && (
        <Sequence from={ending.from} layout="none"><Audio src={staticFile('brand/audio/powerup.wav')} volume={0.35} /></Sequence>
      )}
      {t.scenes.flatMap((s) => s.sfx).map((x, i) => (
        <Sequence key={`sfx${i}`} from={x.from} layout="none"><Audio src={staticFile(x.src)} volume={x.volume} /></Sequence>
      ))}
    </AbsoluteFill>
  );
};

const SceneView: React.FC<{s: Scene}> = ({s}) => {
  const f = useCurrentFrame();
  return (
    <>
      {s.bg && <Img src={staticFile(s.bg)} style={{position: 'absolute', left: 0, top: 0, ...pixelated}} />}
      {s.objects.map((o, i) => <ObjView key={i} o={o} f={f} />)}
    </>
  );
};

const EndingAt: React.FC<{s: Scene; t: Timeline}> = ({s, t}) => {
  const f = useCurrentFrame();
  const l = t.lines.find((x) => x.scene === 'ending');
  return <Ending f={f} knowledge={t.knowledge} lineFrom={l ? l.from - s.from : 0} />;
};
