"use client";

import { useEffect, useRef, useState } from "react";
import { Cta } from "./brand";
import { C, DeckIcon, type DeckIconName } from "./deck";
import { cn } from "@/lib/utils";
import { Confetti, type ConfettiHandle } from "./fx";

const reduced = () => typeof window !== "undefined" && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

/* ───────────── Topo de vidro + barra de progresso + botão que aparece ao rolar ───────────── */

export function TopBar() {
  const [solid, setSolid] = useState(false);
  const bar = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const on = () => {
      const h = document.documentElement;
      const max = h.scrollHeight - h.clientHeight;
      bar.current?.style.setProperty("--p", String(max > 0 ? h.scrollTop / max : 0));
      setSolid(h.scrollTop > 40);
    };
    on();
    addEventListener("scroll", on, { passive: true });
    return () => removeEventListener("scroll", on);
  }, []);
  return (
    <>
      <div ref={bar} aria-hidden className="progress" />
      <div
        className={cn(
          "fixed inset-x-0 top-0 z-60 flex items-center justify-between gap-3 px-4 py-3 transition-[background-color,box-shadow,backdrop-filter] duration-300 sm:px-8",
          solid && "glass-bar scroll-edge",
        )}
      >
        {/* eslint-disable-next-line @next/next/no-img-element */}
        <img src="/marca/logo-horizontal.svg" alt="Talk Unleashed" width={1588} height={619} className="h-8 w-auto sm:h-9" />
        <Cta
          className={cn(
            "min-h-11 px-5 py-2.5 text-[13px] transition-[opacity,transform] duration-300",
            "hidden sm:inline-flex",
            solid ? "opacity-100" : "pointer-events-none -translate-y-2 opacity-0",
          )}
        >
          QUERO MEU AGENTE
        </Cta>
      </div>
    </>
  );
}

/* ───────────── Efeitos gerais: entrada ao rolar, inclinação e brilho que segue o mouse ───────────── */

export function Effects() {
  useEffect(() => {
    document.documentElement.classList.add("js");
    const io = new IntersectionObserver(
      (es) => es.forEach((e) => e.isIntersecting && (e.target.classList.add("in"), io.unobserve(e.target))),
      { threshold: 0.12, rootMargin: "0px 0px -6% 0px" },
    );
    document.querySelectorAll(".rv").forEach((el) => io.observe(el));

    const fine = matchMedia("(hover: hover) and (pointer: fine)").matches;
    const offs: (() => void)[] = [];
    if (fine && !reduced()) {
      document.querySelectorAll<HTMLElement>(".tilt, .spot").forEach((el) => {
        const move = (e: PointerEvent) => {
          const r = el.getBoundingClientRect();
          const x = (e.clientX - r.left) / r.width;
          const y = (e.clientY - r.top) / r.height;
          el.style.setProperty("--mx", `${x * 100}%`);
          el.style.setProperty("--my", `${y * 100}%`);
          if (el.classList.contains("tilt")) {
            el.style.setProperty("--ry", `${(x - 0.5) * 6}deg`);
            el.style.setProperty("--rx", `${-(y - 0.5) * 6}deg`);
          }
        };
        const leave = () => {
          el.style.setProperty("--ry", "0deg");
          el.style.setProperty("--rx", "0deg");
        };
        el.addEventListener("pointermove", move);
        el.addEventListener("pointerleave", leave);
        offs.push(() => {
          el.removeEventListener("pointermove", move);
          el.removeEventListener("pointerleave", leave);
        });
      });
    }
    return () => {
      io.disconnect();
      offs.forEach((f) => f());
    };
  }, []);
  return null;
}

/* ───────────── Botão fixo no celular (some na oferta e no fechamento) ───────────── */

export function StickyCta() {
  const [show, setShow] = useState(false);
  useEffect(() => {
    const on = () => {
      const hero = document.querySelector("header");
      const hide = [...document.querySelectorAll("#oferta, #fechamento")].some((el) => {
        const r = el.getBoundingClientRect();
        return r.top < innerHeight * 0.85 && r.bottom > 0;
      });
      setShow(!!hero && scrollY > (hero as HTMLElement).offsetHeight * 0.8 && !hide);
    };
    on();
    addEventListener("scroll", on, { passive: true });
    return () => removeEventListener("scroll", on);
  }, []);
  return (
    <div
      className={cn(
        "fixed inset-x-0 bottom-0 z-50 px-4 pt-3 pb-[max(12px,env(safe-area-inset-bottom))] transition-[transform,opacity] duration-300 md:hidden",
        "glass-bar rounded-t-[24px]",
        show ? "translate-y-0 opacity-100" : "pointer-events-none translate-y-full opacity-0",
      )}
    >
      <Cta className="shine w-full min-h-13 py-3.5 text-[14px]" />
    </div>
  );
}

/* ───────────── Veja um agente nascer (simulação) ───────────── */

const SIM_STEPS: { icon: DeckIconName; t: string; d: string; c: string }[] = [
  { icon: "instagram", t: "Começa", d: "A pessoa comenta a palavra", c: C.rose },
  { icon: "chat", t: "Cumprimenta", d: "Responde na hora, com o seu jeito", c: C.orange },
  { icon: "search", t: "Descobre o que a pessoa precisa", d: "Escuta a resposta e muda o caminho", c: C.lilac },
  { icon: "wave", t: "Manda o seu áudio", d: "No momento certo da conversa", c: C.pink },
  { icon: "check", t: "Leva até o link", d: "Onde o agente termina", c: C.mint },
];
const SIM_PHRASE = "Quero lotar uma aula ao vivo. Quem comentar a palavra recebe o meu áudio e o link de inscrição.";

export function AgentSim() {
  const [phase, setPhase] = useState<"idle" | "talk" | "build" | "done">("idle");
  const [typed, setTyped] = useState("");
  const [lit, setLit] = useState(0);
  const [pct, setPct] = useState(0);
  const timers = useRef<number[]>([]);
  const confetti = useRef<ConfettiHandle>(null);
  const clear = () => {
    timers.current.forEach((t) => clearTimeout(t));
    timers.current = [];
  };
  useEffect(() => clear, []);

  const run = () => {
    clear();
    if (reduced()) {
      setTyped(SIM_PHRASE);
      setLit(SIM_STEPS.length);
      setPct(100);
      setPhase("done");
      return;
    }
    setPhase("talk");
    setTyped("");
    setLit(0);
    setPct(0);
    for (let k = 1; k <= SIM_PHRASE.length; k += 2) timers.current.push(window.setTimeout(() => setTyped(SIM_PHRASE.slice(0, k + 1)), k * 30));
    const t0 = SIM_PHRASE.length * 30 + 300;
    timers.current.push(window.setTimeout(() => setPhase("build"), t0));
    SIM_STEPS.forEach((_, i) => timers.current.push(window.setTimeout(() => setLit(i + 1), t0 + 300 + i * 550)));
    const t1 = t0 + 300 + SIM_STEPS.length * 550;
    for (let p = 4; p <= 100; p += 4) timers.current.push(window.setTimeout(() => setPct(p), t1 + p * 14));
    timers.current.push(
      window.setTimeout(() => {
        setPhase("done");
        confetti.current?.fire();
      }, t1 + 1500),
    );
  };

  return (
    <div className="glass glass-feature relative grid gap-6 rounded-[28px] p-5 sm:p-8 lg:grid-cols-[1fr_1.05fr] lg:gap-10">
      <Confetti ref={confetti} />
      <div className="flex flex-col items-center gap-5 text-center lg:items-start lg:text-left">
        <h3 className="text-2xl font-extrabold sm:text-3xl">Veja um agente nascer.</h3>
        <p className="text-ink-2">Toque no microfone. É uma simulação do que acontece quando você manda o áudio.</p>
        <div className="flex w-full items-center gap-4">
          <button
            type="button"
            onClick={run}
            aria-label={phase === "done" ? "Ver de novo" : "Gravar o áudio (simulação)"}
            className={cn(
              "relative grid size-16 shrink-0 cursor-pointer place-items-center rounded-full bg-[linear-gradient(135deg,#FF5A3C,#FF1A8C)] shadow-[0_10px_30px_-6px_rgba(255,26,140,.7)] transition-transform hover:scale-105 active:scale-95",
              phase === "talk" && "animate-pulse",
            )}
          >
            <DeckIcon name="mic" color="#fff" className="size-8" />
            {phase === "idle" && <span aria-hidden className="ripple absolute inset-0 rounded-full border-2 border-pink" />}
          </button>
          <div aria-hidden className="flex h-12 flex-1 items-center gap-[3px]">
            {Array.from({ length: 34 }, (_, i) => (
              <span
                key={i}
                className="flex-1 rounded-full bg-[linear-gradient(#FFAB49,#FF1A8C)] transition-[height] duration-150"
                style={{ height: phase === "talk" ? `${18 + ((i * 37) % 70)}%` : "12%", animation: phase === "talk" ? `node-breathe ${0.5 + (i % 5) * 0.12}s ease-in-out infinite` : undefined }}
              />
            ))}
          </div>
        </div>
        <p aria-live="polite" className="min-h-[4.5rem] w-full rounded-2xl border border-line-2 bg-panel/70 px-4 py-3 text-left text-[15px] leading-relaxed text-ink-2">
          {typed || <span className="text-faint">Toque no microfone para começar…</span>}
          {phase === "talk" && <span className="ml-0.5 inline-block h-4 w-0.5 translate-y-0.5 animate-pulse bg-pink" />}
        </p>
      </div>

      <div className="rounded-[22px] border border-line-2 bg-[#0b0c12]/70 p-4 sm:p-5">
        <p className="mb-4 text-xs font-extrabold tracking-[0.16em] text-blush">O MAPA DO AGENTE</p>
        <ol className="flex flex-col">
          {SIM_STEPS.map((s, i) => {
            const on = lit > i;
            return (
              <li key={s.t} className="relative flex gap-3 pb-4 last:pb-0">
                {i < SIM_STEPS.length - 1 && (
                  <span aria-hidden className={cn("absolute top-11 left-[19px] h-[calc(100%-36px)] w-0.5 transition-colors duration-500", on ? "bg-[linear-gradient(#FF1A8C,#8E3BD8)]" : "bg-line-2")} />
                )}
                <span
                  className="grid size-10 shrink-0 place-items-center rounded-full border-2 transition-[background-color,border-color,box-shadow] duration-500"
                  style={{ borderColor: on ? s.c : "#4A2A44", background: on ? "#1C1420" : "#14121F", boxShadow: on ? `0 0 22px -4px ${s.c}` : "none" }}
                >
                  <DeckIcon name={s.icon} color={on ? s.c : "#8f88a3"} className="size-5" />
                </span>
                <div className={cn("transition-opacity duration-500", on ? "opacity-100" : "opacity-70")}>
                  <p className="font-extrabold">{s.t}</p>
                  <p className="text-sm text-dim">{s.d}</p>
                </div>
              </li>
            );
          })}
        </ol>
        <div className="mt-4 flex items-center gap-3 text-sm text-dim">
          <span className="shrink-0">Ensaio antes de ligar</span>
          <span className="h-2 flex-1 overflow-hidden rounded-full bg-line-2">
            <span className="block h-full rounded-full bg-[linear-gradient(90deg,#3DDC97,#6E87FF)] transition-[width] duration-200" style={{ width: `${pct}%` }} />
          </span>
          <span className="w-10 text-right font-bold tabular text-ink">{pct}%</span>
        </div>
        {phase === "done" && (
          <p className="mt-3 flex items-center gap-2 text-sm font-bold text-mint">
            <DeckIcon name="check" color={C.mint} className="size-5" /> No ar. Toque no microfone para ver de novo.
          </p>
        )}
      </div>
    </div>
  );
}

/* ───────────── Dor: marque o que acontece com você ───────────── */

export function PainCheck({ groups }: { groups: { label: string; icon: DeckIconName; color: string; items: string[] }[] }) {
  const total = groups.reduce((n, g) => n + g.items.length, 0);
  const [on, setOn] = useState<Set<string>>(new Set());
  const n = on.size;
  const msg =
    n === 0
      ? "Toque nos itens que acontecem com você. Nada é enviado: é só para você enxergar o tamanho do buraco."
      : n < 4
        ? "Alguns pontos já aparecem. Cada um deles é uma conversa que não aconteceu."
        : n < 7
          ? "A venda está vazando em vários pontos ao mesmo tempo."
          : "Quase tudo aqui é conversa que acabou não acontecendo.";
  return (
    <>
      <div className="mt-12 grid gap-4 md:grid-cols-3">
        {groups.map((g) => (
          <div key={g.label} className="glass spot glow-card flex flex-col gap-4 rounded-[28px] p-5 sm:p-6" style={{ ["--c" as string]: g.color }}>
            <h3 className="flex items-center justify-center gap-3 text-sm font-extrabold tracking-[0.16em] md:justify-start" style={{ color: g.color }}>
              <DeckIcon name={g.icon} color={g.color} className="size-6" />
              {g.label}
            </h3>
            <ul className="flex flex-col gap-2.5">
              {g.items.map((t) => {
                const checked = on.has(t);
                return (
                  <li key={t}>
                    <button
                      type="button"
                      aria-pressed={checked}
                      onClick={() =>
                        setOn((s) => {
                          const x = new Set(s);
                          if (x.has(t)) x.delete(t);
                          else x.add(t);
                          return x;
                        })
                      }
                      className={cn(
                        "flex w-full cursor-pointer items-start gap-3 rounded-2xl border px-3.5 py-3 text-left leading-relaxed transition-[background-color,border-color,color] duration-200",
                        checked ? "border-coral/60 bg-coral/12 text-ink" : "border-transparent text-ink-2 hover:bg-white/5",
                      )}
                    >
                      <span
                        aria-hidden
                        className={cn(
                          "mt-0.5 grid size-5 shrink-0 place-items-center rounded-md border-2 transition-colors",
                          checked ? "border-coral bg-coral text-white" : "border-faint",
                        )}
                      >
                        {checked && (
                          <svg viewBox="0 0 24 24" className="size-3.5" fill="none" stroke="currentColor" strokeWidth="3.5" strokeLinecap="round" strokeLinejoin="round">
                            <path d="M5 12.5l4.5 4.5L19 7.5" />
                          </svg>
                        )}
                      </span>
                      <span>{t}</span>
                    </button>
                  </li>
                );
              })}
            </ul>
          </div>
        ))}
      </div>
      <div className="glass mx-auto mt-6 flex max-w-[52rem] flex-col items-center gap-3 rounded-[24px] p-5 text-center sm:flex-row sm:gap-6 sm:text-left">
        <p className="text-5xl font-extrabold tabular">
          <span className="grad-word">{n}</span>
          <span className="text-2xl text-faint">/{total}</span>
        </p>
        <div className="flex-1">
          <span aria-hidden className="mb-2 block h-2 overflow-hidden rounded-full bg-line-2">
            <span className="block h-full rounded-full bg-[linear-gradient(90deg,#FFAB49,#FF1A8C)] transition-[width] duration-500" style={{ width: `${(n / total) * 100}%` }} />
          </span>
          <p aria-live="polite" className="text-sm text-ink-2">
            {msg}
          </p>
        </div>
      </div>
    </>
  );
}

/* ───────────── Faça a conta com os seus números ───────────── */

const fmt = new Intl.NumberFormat("pt-BR");

export function Calculator() {
  const [v, setV] = useState({ p: 300, e: 40, c: 5, t: 497 });
  const fields: { k: keyof typeof v; label: string; min: number; max: number; step: number; show: (x: number) => string }[] = [
    { k: "p", label: "Pessoas que te chamam por mês", min: 20, max: 3000, step: 10, show: (x) => fmt.format(x) },
    { k: "e", label: "Das que esfriam esperando resposta", min: 5, max: 90, step: 1, show: (x) => `${x}%` },
    { k: "c", label: "De cada 100 conversadas, quantas compram", min: 1, max: 30, step: 1, show: (x) => String(x) },
    { k: "t", label: "Valor médio da venda", min: 47, max: 5000, step: 10, show: (x) => `R$ ${fmt.format(x)}` },
  ];
  const cold = Math.round((v.p * v.e) / 100);
  const lost = Math.round(((cold * v.c) / 100) * v.t);
  return (
    <div className="glass glass-feature mx-auto mt-6 grid max-w-[52rem] overflow-hidden rounded-[28px] md:grid-cols-[1.15fr_0.85fr]">
      <div className="flex flex-col gap-5 p-5 sm:p-8">
        <div className="text-center md:text-left">
          <h3 className="text-xl font-extrabold sm:text-2xl">Faça a conta com os seus números</h3>
          <p className="mt-1 text-sm text-dim">Ajuste os controles. É uma simulação com os números que você coloca aqui.</p>
        </div>
        {fields.map((f) => (
          <label key={f.k} className="flex flex-col gap-2.5">
            <span className="flex items-baseline justify-between gap-3 text-[15px]">
              <span className="text-ink-2">{f.label}</span>
              <b className="tabular text-orange">{f.show(v[f.k])}</b>
            </span>
            <input
              type="range"
              className="range"
              min={f.min}
              max={f.max}
              step={f.step}
              value={v[f.k]}
              onChange={(e) => setV((o) => ({ ...o, [f.k]: Number(e.target.value) }))}
              style={{ ["--p" as string]: `${((v[f.k] - f.min) / (f.max - f.min)) * 100}%` }}
            />
          </label>
        ))}
      </div>
      <div className="flex flex-col items-center justify-center gap-3 border-t border-white/10 bg-[linear-gradient(150deg,rgba(255,90,60,.16),rgba(142,59,216,.22))] p-6 text-center md:border-t-0 md:border-l">
        <p className="text-sm font-bold text-ink-2">Por mês, sem conversa</p>
        <p aria-live="polite" className="grad-word text-[2.8rem] leading-none font-extrabold tabular sm:text-5xl">
          R$ {fmt.format(lost)}
        </p>
        <p className="flex items-center gap-2 text-sm text-ink-2">
          <DeckIcon name="people" color={C.rose} className="size-5" />
          {fmt.format(cold)} pessoas esfriando
        </p>
      </div>
    </div>
  );
}

/* ───────────── Abas dos três agentes (celular) ───────────── */

export function CrewTabs({ tabs }: { tabs: { id: string; label: string; icon: DeckIconName; color: string; content: React.ReactNode }[] }) {
  const [k, setK] = useState(0);
  const refs = useRef<(HTMLButtonElement | null)[]>([]);
  const go = (i: number) => {
    setK(i);
    refs.current[i]?.focus();
  };
  return (
    <div>
      <div role="tablist" aria-label="Os três agentes" className="glass-bar sticky top-[68px] z-40 border border-white/12 mx-auto mb-8 flex max-w-max gap-1 rounded-full p-1.5">
        {tabs.map((t, i) => (
          <button
            key={t.id}
            ref={(el) => {
              refs.current[i] = el;
            }}
            role="tab"
            type="button"
            id={`tab-${t.id}`}
            aria-selected={k === i}
            aria-controls={`panel-${t.id}`}
            tabIndex={k === i ? 0 : -1}
            onClick={() => setK(i)}
            onKeyDown={(e) => {
              if (e.key === "ArrowRight") go((i + 1) % tabs.length);
              if (e.key === "ArrowLeft") go((i + tabs.length - 1) % tabs.length);
            }}
            className={cn(
              "flex min-h-11 cursor-pointer items-center gap-2 rounded-full px-3.5 py-2.5 text-[14px] font-extrabold whitespace-nowrap transition-colors duration-300 sm:px-5 sm:text-[15px]",
              k === i ? "text-white" : "text-dim hover:text-ink",
            )}
            style={k === i ? { background: t.color, boxShadow: `0 8px 24px -8px ${t.color}` } : undefined}
          >
            <DeckIcon name={t.icon} color={k === i ? "#fff" : t.color} className="size-5" />
            {t.label}
          </button>
        ))}
      </div>
      {tabs.map((t, i) => (
        <div key={t.id} role="tabpanel" id={`panel-${t.id}`} aria-labelledby={`tab-${t.id}`} hidden={k !== i}>
          {t.content}
        </div>
      ))}
    </div>
  );
}

/* ───────────── É para você / Não é para você ───────────── */

export function FitToggle({ yes, no }: { yes: string[]; no: string[] }) {
  const [side, setSide] = useState<"yes" | "no">("yes");
  const list = side === "yes" ? yes : no;
  return (
    <div className="mx-auto max-w-[44rem]">
      <div className="glass relative mx-auto mb-8 grid max-w-[30rem] grid-cols-2 rounded-full p-1.5">
        <span
          aria-hidden
          className="absolute top-1.5 bottom-1.5 left-1.5 w-[calc(50%-6px)] rounded-full transition-[transform,background] duration-500 ease-[cubic-bezier(.4,1.4,.5,1)]"
          style={{
            transform: side === "yes" ? "translateX(0)" : "translateX(100%)",
            background: side === "yes" ? "linear-gradient(95deg,#2bbf7f,#3DDC97)" : "linear-gradient(95deg,#ff5a3c,#ff1a8c)",
          }}
        />
        {(["yes", "no"] as const).map((s) => (
          <button
            key={s}
            type="button"
            aria-pressed={side === s}
            onClick={() => setSide(s)}
            className={cn("relative z-10 cursor-pointer rounded-full px-3 py-3 text-[15px] font-extrabold transition-colors", side === s ? "text-[#0b0c12]" : "text-dim")}
          >
            {s === "yes" ? "É para você se:" : "Não é para você se:"}
          </button>
        ))}
      </div>
      <ul key={side} className="flex flex-col gap-3">
        {list.map((t, i) => (
          <li
            key={t}
            className="glass flex animate-in items-start gap-3 rounded-[20px] p-4 text-lg leading-relaxed fade-in slide-in-from-bottom-2 sm:p-5"
            style={{ animationDelay: `${i * 60}ms`, animationFillMode: "both" }}
          >
            <DeckIcon name={side === "yes" ? "check" : "x"} color={side === "yes" ? C.mint : "#FF5A3C"} className="mt-0.5 size-6" />
            <span>{t}</span>
          </li>
        ))}
      </ul>
    </div>
  );
}

/* ───────────── Conversa de exemplo no celular ───────────── */

type Msg = { k: "u" | "a" | "au" | "t"; t?: string };
const CHAT: Msg[] = [
  { k: "u", t: "QUERO" },
  { k: "t" },
  { k: "a", t: "Oi! Vi que você comentou. Me conta: o que você quer vender hoje?" },
  { k: "u", t: "Uma mentoria" },
  { k: "t" },
  { k: "au" },
  { k: "t" },
  { k: "a", t: "Esse é o link para você dar o próximo passo." },
];

export function PhoneChat() {
  const [shown, setShown] = useState<Msg[]>([]);
  const box = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const el = box.current;
    if (!el) return;
    if (reduced()) {
      setShown(CHAT.filter((m) => m.k !== "t"));
      return;
    }
    let i = 0;
    let t: number | undefined;
    const step = () => {
      if (i >= CHAT.length) {
        t = window.setTimeout(() => {
          i = 0;
          setShown([]);
          step();
        }, 3400);
        return;
      }
      const m = CHAT[i++];
      setShown((s) => [...s.filter((x) => x.k !== "t"), m]);
      t = window.setTimeout(step, m.k === "t" ? 1100 : m.k === "u" ? 900 : 1500);
    };
    const io = new IntersectionObserver(
      ([e]) => {
        if (e.isIntersecting) {
          if (t === undefined) step();
        } else {
          clearTimeout(t);
          t = undefined;
          i = 0;
          setShown([]);
        }
      },
      { threshold: 0.3 },
    );
    io.observe(el);
    return () => {
      io.disconnect();
      clearTimeout(t);
    };
  }, []);
  return (
    <div ref={box} className="relative mx-auto w-[272px]">
      <div className="rounded-[42px] border-[3px] border-white/15 bg-[#0b0c12] p-3 shadow-[0_40px_80px_-30px_rgba(255,26,140,.45),inset_0_1px_0_rgba(255,255,255,.12)]">
        <div className="mx-auto mb-3 h-5 w-24 rounded-full bg-black" />
        <div className="flex items-center gap-2 border-b border-white/10 px-2 pb-3">
          <span className="grid size-8 place-items-center rounded-full bg-[linear-gradient(135deg,#FF5A3C,#FF1A8C)]">
            <DeckIcon name="robot" color="#fff" className="size-5" />
          </span>
          <span className="text-sm font-extrabold">Agente do JP</span>
        </div>
        <div aria-hidden className="flex h-[300px] flex-col justify-end gap-2 overflow-hidden px-1 pt-3 text-[13px] leading-snug">
          {shown.map((m, i) =>
            m.k === "t" ? (
              <span key={i} className="typing flex gap-1 self-start rounded-2xl rounded-bl-md bg-white/8 px-3 py-2.5">
                <i />
                <i />
                <i />
              </span>
            ) : m.k === "au" ? (
              <span key={i} className="flex animate-in items-center gap-2 self-start rounded-2xl rounded-bl-md bg-white/10 px-3 py-2 fade-in slide-in-from-bottom-1">
                <DeckIcon name="play" color="#fff" className="size-4" />
                <span className="flex h-4 items-center gap-[2px]">
                  {Array.from({ length: 14 }, (_, k) => (
                    <i key={k} className="w-[3px] rounded-full bg-rose" style={{ height: `${30 + ((k * 41) % 70)}%` }} />
                  ))}
                </span>
                <span className="text-[11px] text-dim">0:12</span>
              </span>
            ) : (
              <span
                key={i}
                className={cn(
                  "max-w-[85%] animate-in rounded-2xl px-3 py-2 fade-in slide-in-from-bottom-1",
                  m.k === "u" ? "self-end rounded-br-md bg-[linear-gradient(135deg,#8E3BD8,#FF1A8C)] text-white" : "self-start rounded-bl-md bg-white/10",
                )}
              >
                {m.t}
              </span>
            ),
          )}
        </div>
      </div>
      <span className="absolute -bottom-3 left-1/2 -translate-x-1/2 rounded-full border border-white/15 bg-[#14121f] px-3 py-1 text-[12px] font-extrabold tracking-[0.12em] text-dim">
        EXEMPLO ILUSTRATIVO
      </span>
    </div>
  );
}

/* ───────────── Anel da garantia que se completa ───────────── */

export function GuaranteeRing() {
  const ref = useRef<SVGCircleElement>(null);
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    if (reduced()) {
      el.style.strokeDashoffset = "0";
      return;
    }
    const io = new IntersectionObserver(([e]) => {
      if (e.isIntersecting) {
        el.style.strokeDashoffset = "0";
        io.disconnect();
      }
    }, { threshold: 0.4 });
    io.observe(el);
    return () => io.disconnect();
  }, []);
  const L = 2 * Math.PI * 92;
  return (
    <div className="relative mx-auto grid size-56 place-items-center sm:size-64">
      <span aria-hidden className="node-glow absolute -inset-10 rounded-full bg-[radial-gradient(circle,#3DDC9744_0%,transparent_62%)]" />
      <svg viewBox="0 0 200 200" className="absolute inset-0 size-full -rotate-90" aria-hidden>
        <defs>
          <linearGradient id="gring" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stopColor="#3DDC97" />
            <stop offset="0.5" stopColor="#FFAB49" />
            <stop offset="1" stopColor="#FF1A8C" />
          </linearGradient>
        </defs>
        <circle cx="100" cy="100" r="92" stroke="rgba(255,255,255,.1)" strokeWidth="9" fill="none" />
        <circle
          ref={ref}
          cx="100"
          cy="100"
          r="92"
          stroke="url(#gring)"
          strokeWidth="9"
          strokeLinecap="round"
          fill="none"
          strokeDasharray={L}
          strokeDashoffset={L}
          style={{ transition: "stroke-dashoffset 1.8s cubic-bezier(.2,.7,.2,1)" }}
        />
      </svg>
      <div className="relative flex flex-col items-center">
        <DeckIcon name="shield" color={C.mint} className="size-10" />
        <span className="text-7xl leading-none font-extrabold tabular">7</span>
        <span className="mt-1 text-sm font-extrabold tracking-[0.2em] text-ink-2">DIAS</span>
      </div>
    </div>
  );
}
