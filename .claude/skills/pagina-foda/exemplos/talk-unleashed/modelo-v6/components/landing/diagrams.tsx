import { useId } from "react";
import { C, IconPaths, type DeckIconName } from "./deck";

/*
 * Diagramas vivos no idioma da apresentação: anéis tracejados que giram,
 * pontos de luz que correm pelas linhas e nós que respiram. Tudo em SVG
 * (SMIL), parado por <MotionGuard> quando o aparelho pede menos movimento.
 */

const FONT = "var(--font-hanken), Arial, sans-serif";

function Glows({ id }: { id: string }) {
  return (
    <defs>
      <radialGradient id={`${id}-gp`}>
        <stop offset="0" stopColor="#FF1A8C" stopOpacity="0.6" />
        <stop offset="1" stopColor="#FF1A8C" stopOpacity="0" />
      </radialGradient>
      <radialGradient id={`${id}-go`}>
        <stop offset="0" stopColor="#FFAB49" stopOpacity="0.5" />
        <stop offset="1" stopColor="#FFAB49" stopOpacity="0" />
      </radialGradient>
      <radialGradient id={`${id}-gv`}>
        <stop offset="0" stopColor="#B05CFF" stopOpacity="0.5" />
        <stop offset="1" stopColor="#B05CFF" stopOpacity="0" />
      </radialGradient>
      <linearGradient id={`${id}-l`} x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stopColor="#FFAB49" />
        <stop offset="0.45" stopColor="#FF1A8C" />
        <stop offset="1" stopColor="#4A5BE0" />
      </linearGradient>
    </defs>
  );
}

/** Um nó desenhado dentro do SVG, centrado em (x, y). */
function SvgNode({
  x,
  y,
  r,
  icon,
  color,
  gid,
  ring,
  glow = "gp",
  delay = 0,
  iconColor,
}: {
  x: number;
  y: number;
  r: number;
  icon: DeckIconName;
  color: string;
  gid: string;
  ring?: boolean;
  glow?: "gp" | "go" | "gv";
  delay?: number;
  iconColor?: string;
}) {
  // O ícone ocupa ~60% do diâmetro: respira dentro do círculo.
  const s = (r * 0.7) / 24;
  return (
    <g>
      <circle cx={x} cy={y} r={r * 1.75} fill={`url(#${gid}-${glow})`}>
        <animate attributeName="opacity" values="0.35;0.9;0.35" dur="3s" begin={`${-delay}s`} repeatCount="indefinite" />
      </circle>
      <circle cx={x} cy={y} r={r} fill={ring ? "#1C1420" : "#14121F"} stroke={ring ? `url(#${gid}-l)` : "#4A2A44"} strokeWidth={ring ? 4 : 3} />
      <g
        transform={`translate(${x - 24 * s},${y - 24 * s}) scale(${s})`}
        fill="none"
        stroke={iconColor ?? color}
        strokeWidth={2.8}
        strokeLinecap="round"
        strokeLinejoin="round"
      >
        <IconPaths name={icon} fill={iconColor ?? color} />
      </g>
    </g>
  );
}

/** Pontos de luz correndo de A até B, como no deck. */
function Flow({ from, to, color, dur = 2.4, count = 2, offset = 0 }: { from: [number, number]; to: [number, number]; color: string; dur?: number; count?: number; offset?: number }) {
  const path = `M${from[0]},${from[1]} L${to[0]},${to[1]}`;
  return (
    <>
      {Array.from({ length: count }, (_, i) => {
        const b = `${-(offset + (i * dur) / count)}s`;
        return (
          <circle key={i} r="6" fill={color} opacity="0">
            <animateMotion path={path} dur={`${dur}s`} begin={b} repeatCount="indefinite" />
            <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.12;0.85;1" dur={`${dur}s`} begin={b} repeatCount="indefinite" />
          </circle>
        );
      })}
    </>
  );
}

function DashLine({ from, to, color = "#4A2A44" }: { from: [number, number]; to: [number, number]; color?: string }) {
  return (
    <line x1={from[0]} y1={from[1]} x2={to[0]} y2={to[1]} stroke={color} strokeWidth="3" strokeDasharray="8 10">
      <animate attributeName="stroke-dashoffset" from="0" to="-36" dur="1.4s" repeatCount="indefinite" />
    </line>
  );
}

/* ───────────────────────── Órbita do hero ───────────────────────── */

const ORBIT_ICONS: { icon: DeckIconName; color: string }[] = [
  { icon: "instagram", color: C.rose },
  { icon: "whatsapp", color: C.green },
  { icon: "cart", color: C.blue },
  { icon: "search", color: C.lilac },
  { icon: "people", color: C.rose },
  { icon: "chat", color: C.orange },
  { icon: "brain", color: C.blue },
];

/** Os anéis do ecossistema girando em volta do vídeo, com os canais em órbita. */
export function HeroOrbit({ className }: { className?: string }) {
  const id = useId().replace(/:/g, "");
  const ring = (r: number) => `M${500 - r},500 a${r},${r} 0 1,0 ${2 * r},0 a${r},${r} 0 1,0 ${-2 * r},0`;
  const rings = [
    { r: 270, color: C.orange, dash: "6 12", dur: 30, dir: 1, dots: 3, dotDur: 7 },
    { r: 370, color: C.pink, dash: "10 15", dur: 50, dir: -1, dots: 4, dotDur: 11 },
    { r: 470, color: C.blue, dash: "14 18", dur: 70, dir: 1, dots: 5, dotDur: 17 },
  ];
  return (
    <svg viewBox="0 0 1000 1000" aria-hidden className={className} fill="none">
      <Glows id={id} />
      <circle cx="500" cy="500" r="300" fill={`url(#${id}-gp)`}>
        <animate attributeName="r" values="250;330;250" dur="4s" repeatCount="indefinite" />
      </circle>
      {rings.map((g) => (
        <g key={g.r}>
          <circle cx="500" cy="500" r={g.r} stroke={g.color} strokeOpacity="0.5" strokeWidth="2" strokeDasharray={g.dash}>
            <animateTransform attributeName="transform" type="rotate" from="0 500 500" to={`${g.dir * 360} 500 500`} dur={`${g.dur}s`} repeatCount="indefinite" />
          </circle>
          {Array.from({ length: g.dots }, (_, i) => (
            <circle key={i} r="5" fill={g.color}>
              <animateMotion path={ring(g.r)} dur={`${g.dotDur}s`} begin={`${-(i * g.dotDur) / g.dots}s`} repeatCount="indefinite" />
            </circle>
          ))}
        </g>
      ))}
      {ORBIT_ICONS.map((o, i) => (
        <g key={o.icon}>
          <animateMotion path={ring(370)} dur="44s" begin={`${-(i * 44) / ORBIT_ICONS.length}s`} repeatCount="indefinite" />
          <circle r="44" fill="#1C1420" stroke={o.color} strokeWidth="3" />
          <g transform="translate(-13.5,-13.5) scale(0.5625)" fill="none" stroke={o.color} strokeWidth="2.8" strokeLinecap="round" strokeLinejoin="round">
            <IconPaths name={o.icon} fill={o.color} />
          </g>
        </g>
      ))}
    </svg>
  );
}

/* ───────────────────────── Hub: um centro, vários agentes ───────────────────────── */

/** Quebra rótulos longos em duas linhas, no espaço mais perto do meio. */
function splitLabel(label: string): string[] {
  if (label.length <= 14) return [label];
  const mid = label.length / 2;
  let best = -1;
  for (let i = 0; i < label.length; i++) if (label[i] === " " && (best < 0 || Math.abs(i - mid) < Math.abs(best - mid))) best = i;
  return best < 0 ? [label] : [label.slice(0, best), label.slice(best + 1)];
}

export type Satellite = { icon: DeckIconName; label: string; color: string; angle: number };

/**
 * Um nó no centro e satélites em volta, ligados por linhas tracejadas.
 * `flow="out"`: a luz sai do centro (um áudio vira vários agentes).
 * `flow="in"`: a luz chega ao centro (todos falando com a mesma pessoa).
 */
export function Hub({
  center,
  centerColor = C.white,
  satellites,
  flow = "out",
  label,
  className,
  big = false,
}: {
  big?: boolean;
  center: DeckIconName;
  centerColor?: string;
  satellites: Satellite[];
  flow?: "out" | "in";
  label: string;
  className?: string;
}) {
  const id = useId().replace(/:/g, "");
  const cx = 360;
  const cy = 330;
  const R = big ? 215 : 230;
  const sr = big ? 64 : 44;
  const cr = big ? 88 : 70;
  const fs = big ? 36 : 30;
  const pts = satellites.map((s) => {
    const a = (s.angle * Math.PI) / 180;
    return [cx + R * Math.cos(a), cy + R * Math.sin(a)] as [number, number];
  });
  return (
    <svg viewBox="-40 -20 800 760" role="img" aria-label={label} className={className} fill="none">
      <Glows id={id} />
      {pts.map((p, i) => (
        <DashLine key={i} from={[cx, cy]} to={p} />
      ))}
      {pts.map((p, i) => (
        <Flow key={i} from={flow === "out" ? [cx, cy] : p} to={flow === "out" ? p : [cx, cy]} color={satellites[i].color} offset={i * 0.37} dur={2.6} />
      ))}
      <circle cx={cx} cy={cy} r="96" stroke={C.rose} strokeWidth="2" fill="none">
        <animate attributeName="r" values={`${cr};${cr + 50}`} dur="2.4s" repeatCount="indefinite" />
        <animate attributeName="opacity" values="0.7;0" dur="2.4s" repeatCount="indefinite" />
      </circle>
      <SvgNode x={cx} y={cy} r={cr} icon={center} color={C.pink} iconColor={centerColor} gid={id} ring />
      {satellites.map((s, i) => (
        <g key={s.label}>
          <SvgNode x={pts[i][0]} y={pts[i][1]} r={sr} icon={s.icon} color={s.color} gid={id} delay={i * 0.5} glow={i % 2 ? "go" : "gp"} />
          <text
            x={pts[i][0]}
            y={pts[i][1] + (Math.sin((s.angle * Math.PI) / 180) < -0.3 ? -(sr + 22) : sr + 42)}
            textAnchor="middle"
            fill="#F4F5FA"
            fontFamily={FONT}
            fontSize={fs}
            fontWeight="800"
          >
            {splitLabel(s.label).map((line, k, all) => (
              <tspan key={line} x={pts[i][0]} dy={k === 0 ? (Math.sin((s.angle * Math.PI) / 180) < -0.3 ? -(all.length - 1) * (fs + 4) : 0) : fs + 4}>
                {line}
              </tspan>
            ))}
          </text>
        </g>
      ))}
    </svg>
  );
}

/* ───────────────────────── Fluxo: você fala, o agente nasce ───────────────────────── */

const STEPS: { icon: DeckIconName; color: string; label: string; ring?: boolean }[] = [
  { icon: "mic", color: C.orange, label: "Você fala" },
  { icon: "robot", color: C.pink, label: "o agente nasce", ring: true },
  { icon: "chat", color: C.rose, label: "ele conversa" },
  { icon: "brain", color: C.blue, label: "mais inteligente" },
];

/** "Você fala, o agente nasce, ele conversa, e tudo fica mais inteligente." */
export function HowFlow({ className }: { className?: string }) {
  const id = useId().replace(/:/g, "");
  const xs = [110, 370, 630, 890];
  const y = 120;
  return (
    <>
      <svg viewBox="0 0 1000 260" role="img" aria-label="Você fala, o agente nasce, ele conversa, e tudo fica mais inteligente" className={`hidden sm:block ${className ?? ""}`} fill="none">
        <Glows id={id} />
        {xs.slice(0, -1).map((x, i) => (
          <g key={x}>
            <DashLine from={[x + 60, y]} to={[xs[i + 1] - 60, y]} />
            <Flow from={[x + 60, y]} to={[xs[i + 1] - 60, y]} color={STEPS[i].color} offset={i * 0.6} />
          </g>
        ))}
        {STEPS.map((s, i) => (
          <g key={s.label}>
            <SvgNode x={xs[i]} y={y} r={s.ring ? 62 : 50} icon={s.icon} color={s.color} gid={id} ring={s.ring} iconColor={s.ring ? C.white : undefined} delay={i * 0.6} />
            <text x={xs[i]} y={y + 112} textAnchor="middle" fill="#F4F5FA" fontFamily={FONT} fontSize="26" fontWeight="800">
              {s.label}
            </text>
          </g>
        ))}
      </svg>
      <HowCycle className={`mx-auto max-w-[420px] sm:hidden ${className ?? ""}`} />
    </>
  );
}

/* ───────────────────────── Os três agentes em órbita ───────────────────────── */

export function Trio({ className }: { className?: string }) {
  const id = useId().replace(/:/g, "");
  const c: [number, number] = [400, 330];
  const tags = [
    { x: 400, y: 64, color: C.orange, name: "O AGENTE CRIADOR", n: "1" },
    { x: 610, y: 560, color: C.pink, name: "O VIGIA", n: "2" },
    { x: 190, y: 560, color: C.blue, name: "O ORÁCULO", n: "3" },
  ];
  const ring = (r: number) => `M${c[0] - r},${c[1]} a${r},${r} 0 1,0 ${2 * r},0 a${r},${r} 0 1,0 ${-2 * r},0`;
  return (
    <svg viewBox="-10 0 820 640" role="img" aria-label="O Agente Criador, o Vigia e o Oráculo em volta da Talk Unleashed" className={className} fill="none">
      <Glows id={id} />
      <circle cx={c[0]} cy={c[1]} r="190" fill={`url(#${id}-gp)`}>
        <animate attributeName="r" values="170;220;170" dur="5s" repeatCount="indefinite" />
      </circle>
      {[150, 215].map((r, i) => (
        <g key={r}>
          <circle cx={c[0]} cy={c[1]} r={r} stroke={i ? C.blue : C.pink} strokeOpacity="0.45" strokeWidth="2" strokeDasharray={i ? "14 18" : "8 12"}>
            <animateTransform attributeName="transform" type="rotate" from={`0 ${c[0]} ${c[1]}`} to={`${i ? -360 : 360} ${c[0]} ${c[1]}`} dur={`${i ? 60 : 36}s`} repeatCount="indefinite" />
          </circle>
          {Array.from({ length: 4 }, (_, k) => (
            <circle key={k} r="4.5" fill={[C.orange, C.pink, C.blue, "#FFFFFF"][k]}>
              <animateMotion path={ring(r)} dur={`${i ? 19 : 11}s`} begin={`${-k * (i ? 4.75 : 2.75)}s`} repeatCount="indefinite" />
            </circle>
          ))}
        </g>
      ))}
      {tags.map((t, i) => (
        <g key={t.name}>
          <DashLine from={c} to={[t.x, t.y]} color={t.color} />
          <Flow from={c} to={[t.x, t.y]} color={t.color} offset={i * 0.8} />
        </g>
      ))}
      <image href="/marca/icone.svg" x={c[0] - 62} y={c[1] - 58} width="124" height="116" />
      {tags.map((t) => (
        <g key={t.n}>
          <rect x={t.x - (t.n === "1" ? 200 : 180)} y={t.y - 56} width={t.n === "1" ? 400 : 360} height="112" rx="26" fill="#1C1420" stroke={t.color} strokeWidth="3" />
          <text x={t.x} y={t.y - 12} textAnchor="middle" fill={t.color} fontFamily={FONT} fontSize="24" fontWeight="800" letterSpacing="4">
            {`AGENTE ${t.n}`}
          </text>
          <text x={t.x} y={t.y + 32} textAnchor="middle" fill="#F4F5FA" fontFamily={FONT} fontSize="36" fontWeight="800">
            {t.name}
          </text>
        </g>
      ))}
    </svg>
  );
}

/* ───────────────────────── Dois caminhos ───────────────────────── */

export function Crossroads({ className }: { className?: string }) {
  const id = useId().replace(/:/g, "");
  const left = "M500 300 C 500 190, 190 230, 190 30";
  const right = "M500 300 C 500 190, 810 230, 810 30";
  return (
    <svg viewBox="0 0 1000 420" aria-hidden className={className} fill="none">
      <Glows id={id} />
      <path d={left} stroke="#8F88A3" strokeOpacity="0.5" strokeWidth="4" strokeDasharray="12 14">
        <animate attributeName="stroke-dashoffset" from="0" to="-52" dur="2.4s" repeatCount="indefinite" />
      </path>
      <path d={right} stroke={C.pink} strokeWidth="5" strokeDasharray="14 14">
        <animate attributeName="stroke-dashoffset" from="0" to="-56" dur="1.4s" repeatCount="indefinite" />
      </path>
      {[0, 1, 2].map((k) => (
        <circle key={k} r="8" fill={C.pink}>
          <animateMotion path={right} dur="3s" begin={`${-k}s`} repeatCount="indefinite" />
        </circle>
      ))}
      <circle cx="500" cy="330" r="62" stroke={C.rose} strokeWidth="2">
        <animate attributeName="r" values="62;100" dur="2.4s" repeatCount="indefinite" />
        <animate attributeName="opacity" values="0.7;0" dur="2.4s" repeatCount="indefinite" />
      </circle>
      <SvgNode x={500} y={330} r={62} icon="person" color={C.pink} iconColor={C.white} gid={id} ring />
    </svg>
  );
}

/* ───────────────────────── Ciclo (celular): você fala → … → mais inteligente ───────────────────────── */

export function HowCycle({ className }: { className?: string }) {
  const id = useId().replace(/:/g, "");
  const c: [number, number] = [230, 240];
  const R = 140;
  const pos: [number, number][] = [
    [c[0], c[1] - R],
    [c[0] + R, c[1]],
    [c[0], c[1] + R],
    [c[0] - R, c[1]],
  ];
  const ring = `M${c[0]},${c[1] - R} a${R},${R} 0 1,1 0,${2 * R} a${R},${R} 0 1,1 0,${-2 * R}`;
  return (
    <svg viewBox="0 0 460 470" role="img" aria-label="Você fala, o agente nasce, ele conversa, e tudo fica mais inteligente" className={className} fill="none">
      <Glows id={id} />
      <circle cx={c[0]} cy={c[1]} r="110" fill={`url(#${id}-gp)`}>
        <animate attributeName="r" values="90;125;90" dur="4s" repeatCount="indefinite" />
      </circle>
      <circle cx={c[0]} cy={c[1]} r={R} stroke="#4A2A44" strokeWidth="3" strokeDasharray="8 10">
        <animateTransform attributeName="transform" type="rotate" from={`0 ${c[0]} ${c[1]}`} to={`360 ${c[0]} ${c[1]}`} dur="24s" repeatCount="indefinite" />
      </circle>
      {[C.orange, C.pink, C.rose, C.blue].map((col, k) => (
        <circle key={k} r="6" fill={col}>
          <animateMotion path={ring} dur="8s" begin={`${-k * 2}s`} repeatCount="indefinite" />
        </circle>
      ))}
      <image href="/marca/icone.svg" x={c[0] - 46} y={c[1] - 43} width="92" height="86" />
      {STEPS.map((s, i) => (
        <g key={s.label}>
          <SvgNode x={pos[i][0]} y={pos[i][1]} r={s.ring ? 44 : 38} icon={s.icon} color={s.color} gid={id} ring={s.ring} iconColor={s.ring ? C.white : undefined} delay={i * 0.6} />
          <text x={pos[i][0]} y={pos[i][1] + (i === 0 ? -56 : i === 2 ? 70 : 66)} textAnchor="middle" fill="#F4F5FA" fontFamily={FONT} fontSize="23" fontWeight="800">
            {s.label}
          </text>
        </g>
      ))}
    </svg>
  );
}

/* ───────────────────────── O Agente Criador: do áudio ao Mapa ───────────────────────── */

export function CreatorAnim({ className }: { className?: string }) {
  const id = useId().replace(/:/g, "");
  const box = (x: number, y: number, icon: DeckIconName, color: string, k: number) => (
    <g key={`${x}-${y}`}>
      <rect x={x - 62} y={y - 30} width="124" height="60" rx="18" fill="#1C1420" stroke={color} strokeWidth="2.5">
        <animate attributeName="stroke-opacity" values="0.35;1;0.35" dur="3.6s" begin={`${k * 0.6}s`} repeatCount="indefinite" />
      </rect>
      <g transform={`translate(${x - 44},${y - 13}) scale(0.54)`} fill="none" stroke={color} strokeWidth="2.8" strokeLinecap="round" strokeLinejoin="round">
        <IconPaths name={icon} fill={color} />
      </g>
      <rect x={x - 8} y={y - 8} width="58" height="7" rx="3.5" fill={color} opacity="0.55" />
      <rect x={x - 8} y={y + 4} width="40" height="6" rx="3" fill="#4A2A44" />
    </g>
  );
  const seg = (a: [number, number], b: [number, number], col: string, o: number) => (
    <g key={`${a}-${b}`}>
      <DashLine from={a} to={b} />
      <Flow from={a} to={b} color={col} dur={1.6} count={1} offset={o} />
    </g>
  );
  return (
    <svg viewBox="0 0 520 520" role="img" aria-label="O Agente Criador transforma o seu áudio no Mapa do agente: etapas ligadas, testadas antes de ir para o ar" className={className} fill="none">
      <Glows id={id} />
      <circle cx="300" cy="270" r="210" fill={`url(#${id}-go)`} opacity="0.5" />
      {[0, 1, 2].map((k) => (
        <circle key={k} cx="92" cy="96" r="46" stroke={C.orange} strokeWidth="2">
          <animate attributeName="r" values="46;96" dur="2.4s" begin={`${-k * 0.8}s`} repeatCount="indefinite" />
          <animate attributeName="opacity" values="0.7;0" dur="2.4s" begin={`${-k * 0.8}s`} repeatCount="indefinite" />
        </circle>
      ))}
      <SvgNode x={92} y={96} r={46} icon="mic" color={C.orange} gid={id} ring glow="go" />
      {seg([140, 96], [236, 96], C.orange, 0)}
      {seg([300, 126], [300, 184], C.rose, 0.3)}
      {seg([300, 244], [300, 302], C.lilac, 0.6)}
      <path d="M300 332 C 300 372, 190 362, 190 404" stroke="#4A2A44" strokeWidth="3" strokeDasharray="8 10" />
      <path d="M300 332 C 300 372, 410 362, 410 404" stroke="#4A2A44" strokeWidth="3" strokeDasharray="8 10" />
      {[0, 1].map((k) => (
        <circle key={k} r="6" fill={k ? C.mint : C.blue}>
          <animateMotion path={k ? "M300 332 C 300 372, 410 362, 410 404" : "M300 332 C 300 372, 190 362, 190 404"} dur="1.8s" begin={`${-k * 0.9}s`} repeatCount="indefinite" />
        </circle>
      ))}
      {box(300, 96, "chat", C.orange, 0)}
      {box(300, 214, "person", C.rose, 1)}
      {box(300, 332, "wave", C.lilac, 2)}
      {box(190, 434, "cart", C.blue, 3)}
      {box(410, 434, "check", C.mint, 4)}
      {[
        [372, 160],
        [228, 276],
        [470, 392],
      ].map(([x, y], k) => (
        <g key={k} transform={`translate(${x - 14},${y - 14}) scale(0.6)`} fill="none" stroke="#FFFFFF" strokeWidth="2.8" strokeLinejoin="round">
          <IconPaths name="sparkle" fill="#FFFFFF" />
          <animate attributeName="opacity" values="0;1;0" dur="2.4s" begin={`${k * 0.8}s`} repeatCount="indefinite" />
        </g>
      ))}
    </svg>
  );
}

/* ───────────────────────── O Vigia: radar que socorre a conversa ───────────────────────── */

export function WatcherAnim({ className }: { className?: string }) {
  const id = useId().replace(/:/g, "");
  const c = 260;
  const dur = 4.8;
  const blips: [number, number][] = [
    [-60, 120],
    [-10, 190],
    [35, 95],
    [80, 170],
    [140, 130],
    [200, 200],
    [250, 80],
    [300, 160],
  ];
  return (
    <svg viewBox="0 0 520 520" role="img" aria-label="O Vigia varre cada conversa como um radar e socorre a que travou" className={className} fill="none">
      <Glows id={id} />
      <defs>
        <linearGradient id={`${id}-sw`} x1="0" y1="0" x2="1" y2="0">
          <stop offset="0" stopColor={C.pink} stopOpacity="0" />
          <stop offset="1" stopColor={C.pink} stopOpacity="0.45" />
        </linearGradient>
      </defs>
      <circle cx={c} cy={c} r="230" fill={`url(#${id}-gp)`} opacity="0.45" />
      {[80, 155, 230].map((r, i) => (
        <circle key={r} cx={c} cy={c} r={r} stroke={i === 2 ? C.pink : "#4A2A44"} strokeOpacity={i === 2 ? 0.5 : 1} strokeWidth="2" strokeDasharray={i === 2 ? "10 14" : "6 10"}>
          {i === 2 && <animateTransform attributeName="transform" type="rotate" from={`0 ${c} ${c}`} to={`-360 ${c} ${c}`} dur="60s" repeatCount="indefinite" />}
        </circle>
      ))}
      <g>
        <animateTransform attributeName="transform" type="rotate" from={`0 ${c} ${c}`} to={`360 ${c} ${c}`} dur={`${dur}s`} repeatCount="indefinite" />
        <path d={`M${c} ${c} L${c + 230} ${c} A230 230 0 0 0 ${c + 230 * Math.cos(-0.7)} ${c + 230 * Math.sin(-0.7)} Z`} fill={`url(#${id}-sw)`} />
        <line x1={c} y1={c} x2={c + 230} y2={c} stroke={C.rose} strokeWidth="3" />
      </g>
      {blips.map(([deg, r], k) => {
        const a = (deg * Math.PI) / 180;
        const x = c + r * Math.cos(a);
        const y = c + r * Math.sin(a);
        const begin = `${(((deg + 360) % 360) / 360) * dur}s`;
        const rescue = k === 4;
        return (
          <g key={k}>
            <circle cx={x} cy={y} r={rescue ? 13 : 8} fill={rescue ? "#FF5A3C" : C.rose} opacity="0.35">
              <animate attributeName="opacity" values="1;0.3;0.3" keyTimes="0;0.5;1" dur={`${dur}s`} begin={begin} repeatCount="indefinite" />
              {rescue && <animate attributeName="fill" values="#FF5A3C;#FF5A3C;#3DDC97;#3DDC97" keyTimes="0;0.45;0.5;1" dur={`${dur * 2}s`} begin={begin} repeatCount="indefinite" />}
            </circle>
            {rescue && (
              <circle cx={x} cy={y} r="13" stroke={C.mint} strokeWidth="2">
                <animate attributeName="r" values="13;40" dur="2.4s" repeatCount="indefinite" />
                <animate attributeName="opacity" values="0.8;0" dur="2.4s" repeatCount="indefinite" />
              </circle>
            )}
          </g>
        );
      })}
      <SvgNode x={c} y={c} r={58} icon="shield" color={C.pink} iconColor={C.white} gid={id} ring />
    </svg>
  );
}

/* ───────────────────────── O Oráculo: o cérebro que cruza tudo ───────────────────────── */

export function OracleAnim({ className }: { className?: string }) {
  const id = useId().replace(/:/g, "");
  const c = 260;
  const R = 185;
  const sats: { icon: DeckIconName; color: string; deg: number }[] = [
    { icon: "instagram", color: C.rose, deg: -90 },
    { icon: "chat", color: C.orange, deg: -30 },
    { icon: "whatsapp", color: C.green, deg: 30 },
    { icon: "cart", color: "#FF5A3C", deg: 90 },
    { icon: "person", color: C.lilac, deg: 150 },
    { icon: "trend", color: C.mint, deg: 210 },
  ];
  const ring = (r: number) => `M${c - r},${c} a${r},${r} 0 1,0 ${2 * r},0 a${r},${r} 0 1,0 ${-2 * r},0`;
  return (
    <svg viewBox="0 0 520 520" role="img" aria-label="O Oráculo cruza as conversas, o Instagram, os contatos e as compras e aponta onde está a venda" className={className} fill="none">
      <Glows id={id} />
      <circle cx={c} cy={c} r="150" fill={`url(#${id}-gv)`}>
        <animate attributeName="r" values="130;175;130" dur="5s" repeatCount="indefinite" />
      </circle>
      <circle cx={c} cy={c} r={R} stroke={C.blue} strokeOpacity="0.45" strokeWidth="2" strokeDasharray="14 18">
        <animateTransform attributeName="transform" type="rotate" from={`0 ${c} ${c}`} to={`360 ${c} ${c}`} dur="50s" repeatCount="indefinite" />
      </circle>
      <circle cx={c} cy={c} r="112" stroke={C.lilac} strokeOpacity="0.4" strokeWidth="2" strokeDasharray="6 10">
        <animateTransform attributeName="transform" type="rotate" from={`0 ${c} ${c}`} to={`-360 ${c} ${c}`} dur="30s" repeatCount="indefinite" />
      </circle>
      {[0, 1, 2].map((k) => (
        <circle key={k} r="4.5" fill="#FFFFFF">
          <animateMotion path={ring(112)} dur="9s" begin={`${-k * 3}s`} repeatCount="indefinite" />
        </circle>
      ))}
      {sats.map((s, i) => {
        const a = (s.deg * Math.PI) / 180;
        const p: [number, number] = [c + R * Math.cos(a), c + R * Math.sin(a)];
        return (
          <g key={s.icon}>
            <DashLine from={p} to={[c, c]} />
            <Flow from={p} to={[c, c]} color={s.color} offset={i * 0.4} dur={2.2} />
          </g>
        );
      })}
      {sats.map((s, i) => {
        const a = (s.deg * Math.PI) / 180;
        const x = c + R * Math.cos(a);
        const y = c + R * Math.sin(a);
        return (
          <g key={`n${s.icon}`}>
            {s.icon === "cart" && (
              <circle cx={x} cy={y} r="38" stroke="#FF5A3C" strokeWidth="2.5">
                <animate attributeName="r" values="38;66" dur="2s" repeatCount="indefinite" />
                <animate attributeName="opacity" values="0.9;0" dur="2s" repeatCount="indefinite" />
              </circle>
            )}
            <SvgNode x={x} y={y} r={38} icon={s.icon} color={s.color} gid={id} delay={i * 0.5} glow={i % 2 ? "go" : "gp"} />
          </g>
        );
      })}
      <SvgNode x={c} y={c} r={66} icon="brain" color={C.blue} iconColor={C.white} gid={id} ring glow="gv" />
    </svg>
  );
}

/* ───────────────────────── Bônus 1: a arquitetura do Fractal ───────────────────────── */

export function FractalArt({ className }: { className?: string }) {
  const id = useId().replace(/:/g, "");
  const c: [number, number] = [200, 200];
  const ring1: { icon: DeckIconName; color: string; deg: number }[] = [
    { icon: "search", color: C.lilac, deg: -90 },
    { icon: "instagram", color: C.rose, deg: 0 },
    { icon: "mail", color: C.orange, deg: 90 },
    { icon: "cart", color: C.blue, deg: 180 },
  ];
  const at = (deg: number, r: number): [number, number] => [c[0] + r * Math.cos((deg * Math.PI) / 180), c[1] + r * Math.sin((deg * Math.PI) / 180)];
  return (
    <svg viewBox="0 0 400 400" aria-hidden className={className} fill="none">
      <Glows id={id} />
      <circle cx={c[0]} cy={c[1]} r="150" fill={`url(#${id}-go)`}>
        <animate attributeName="r" values="130;170;130" dur="5s" repeatCount="indefinite" />
      </circle>
      {[175, 118].map((r, i) => (
        <circle key={r} cx={c[0]} cy={c[1]} r={r} stroke={i ? C.pink : C.orange} strokeOpacity="0.45" strokeWidth="2" strokeDasharray={i ? "6 10" : "12 16"}>
          <animateTransform attributeName="transform" type="rotate" from={`0 ${c[0]} ${c[1]}`} to={`${i ? -360 : 360} ${c[0]} ${c[1]}`} dur={`${i ? 28 : 46}s`} repeatCount="indefinite" />
        </circle>
      ))}
      {ring1.map((n, i) => {
        const p = at(n.deg, 118);
        return (
          <g key={n.icon}>
            <DashLine from={c} to={p} />
            <Flow from={c} to={p} color={n.color} offset={i * 0.5} dur={2} />
            {[-28, 28].map((d, k) => {
              const q = at(n.deg + d, 175);
              return (
                <g key={k}>
                  <line x1={p[0]} y1={p[1]} x2={q[0]} y2={q[1]} stroke={n.color} strokeOpacity="0.5" strokeWidth="2" strokeDasharray="4 6" />
                  <circle cx={q[0]} cy={q[1]} r="9" fill="#1C1420" stroke={n.color} strokeWidth="2.5">
                    <animate attributeName="r" values="7;11;7" dur="2.6s" begin={`${-(i + k) * 0.4}s`} repeatCount="indefinite" />
                  </circle>
                </g>
              );
            })}
          </g>
        );
      })}
      {ring1.map((n, i) => {
        const p = at(n.deg, 118);
        return <SvgNode key={`n${n.icon}`} x={p[0]} y={p[1]} r={30} icon={n.icon} color={n.color} gid={id} delay={i * 0.6} />;
      })}
      <circle cx={c[0]} cy={c[1]} r="54" stroke={C.orange} strokeWidth="2">
        <animate attributeName="r" values="54;90" dur="2.4s" repeatCount="indefinite" />
        <animate attributeName="opacity" values="0.7;0" dur="2.4s" repeatCount="indefinite" />
      </circle>
      <SvgNode x={c[0]} y={c[1]} r={54} icon="map" color={C.orange} iconColor={C.white} gid={id} ring glow="go" />
    </svg>
  );
}

/* ───────────────────────── Bônus 2: novidades chegando o ano todo ───────────────────────── */

export function NewsArt({ className }: { className?: string }) {
  const id = useId().replace(/:/g, "");
  const c: [number, number] = [200, 200];
  const items: { icon: DeckIconName; color: string }[] = [
    { icon: "robot", color: C.orange },
    { icon: "trend", color: C.mint },
    { icon: "chat", color: C.rose },
    { icon: "instagram", color: C.lilac },
    { icon: "whatsapp", color: C.green },
    { icon: "brain", color: C.blue },
  ];
  const R = 150;
  const ring = `M${c[0] - R},${c[1]} a${R},${R} 0 1,0 ${2 * R},0 a${R},${R} 0 1,0 ${-2 * R},0`;
  return (
    <svg viewBox="0 0 400 400" aria-hidden className={className} fill="none">
      <Glows id={id} />
      <circle cx={c[0]} cy={c[1]} r="140" fill={`url(#${id}-gp)`}>
        <animate attributeName="r" values="120;165;120" dur="4s" repeatCount="indefinite" />
      </circle>
      <circle cx={c[0]} cy={c[1]} r={R} stroke={C.pink} strokeOpacity="0.45" strokeWidth="2" strokeDasharray="10 14">
        <animateTransform attributeName="transform" type="rotate" from={`0 ${c[0]} ${c[1]}`} to={`360 ${c[0]} ${c[1]}`} dur="40s" repeatCount="indefinite" />
      </circle>
      {Array.from({ length: 12 }, (_, k) => {
        const a = (k * 30 * Math.PI) / 180;
        return (
          <line key={k} x1={c[0] + 66 * Math.cos(a)} y1={c[1] + 66 * Math.sin(a)} x2={c[0] + 100 * Math.cos(a)} y2={c[1] + 100 * Math.sin(a)} stroke={k % 2 ? C.orange : C.pink} strokeWidth="3" strokeLinecap="round">
            <animate attributeName="opacity" values="0.15;1;0.15" dur="2.4s" begin={`${-k * 0.2}s`} repeatCount="indefinite" />
          </line>
        );
      })}
      {items.map((it, i) => (
        <g key={it.icon}>
          <animateMotion path={ring} dur="24s" begin={`${-(i * 24) / items.length}s`} repeatCount="indefinite" />
          <circle r="26" fill="#1C1420" stroke={it.color} strokeWidth="2.5" />
          <g transform="translate(-11,-11) scale(0.46)" fill="none" stroke={it.color} strokeWidth="2.8" strokeLinecap="round" strokeLinejoin="round">
            <IconPaths name={it.icon} fill={it.color} />
          </g>
        </g>
      ))}
      <circle cx={c[0]} cy={c[1]} r="56" fill="#1C1420" stroke={`url(#${id}-l)`} strokeWidth="4" />
      <g transform={`translate(${c[0] - 30},${c[1] - 30}) scale(1.25)`} fill="none" stroke="#FFFFFF" strokeWidth="2.6" strokeLinejoin="round">
        <IconPaths name="sparkle" fill="#FFFFFF" />
        <animateTransform attributeName="transform" type="scale" additive="sum" values="1;1.08;1" dur="2.4s" repeatCount="indefinite" />
      </g>
    </svg>
  );
}
