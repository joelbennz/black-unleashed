"use client";

/*
 * Efeitos da biblioteca de animações (padrao/animacoes), adaptados para React.
 * Origem: biblioteca de Augusto Fonteboa · rotWords (17), scramble (15), odometer (18), confetti (29), net (28).
 */

import { forwardRef, useEffect, useImperativeHandle, useRef, useState } from "react";
import { cn } from "@/lib/utils";

const reduced = () => typeof window !== "undefined" && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

/** Dispara uma vez quando o elemento entra na tela. */
function useOnEnter(ref: React.RefObject<Element | null>, run: () => void, threshold = 0.4) {
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const io = new IntersectionObserver(([e]) => {
      if (e.isIntersecting) {
        run();
        io.disconnect();
      }
    }, { threshold });
    io.observe(el);
    return () => io.disconnect();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);
}

/* ───────────── 17 · Palavras que se alternam ───────────── */

export function RotWords({ words, className }: { words: string[]; className?: string }) {
  const [i, setI] = useState(0);
  const [anim, setAnim] = useState(true);
  useEffect(() => {
    if (reduced()) return;
    const t = setInterval(() => {
      setAnim(true);
      setI((x) => x + 1);
    }, 2000);
    return () => clearInterval(t);
  }, []);
  useEffect(() => {
    if (i === words.length) {
      const t = setTimeout(() => {
        setAnim(false);
        setI(0);
      }, 570);
      return () => clearTimeout(t);
    }
  }, [i, words.length]);
  const list = [...words, words[0]];
  return (
    <span className={cn("inline-flex h-[1.25em] overflow-hidden text-left align-bottom", className)}>
      <span className="sr-only">{words.join(", ")}</span>
      <span
        aria-hidden
        className="flex flex-col will-change-transform"
        style={{ transform: `translateY(${-i * 1.25}em)`, transition: anim ? "transform .55s cubic-bezier(.22,1,.36,1)" : "none" }}
      >
        {list.map((w, k) => (
          <span key={k} className="grad-word block h-[1.25em] leading-[1.25em] whitespace-nowrap">
            {w}
          </span>
        ))}
      </span>
    </span>
  );
}

/* ───────────── 15 · Embaralhar letras ───────────── */

export function Scramble({ text, className }: { text: string; className?: string }) {
  const ref = useRef<HTMLSpanElement>(null);
  const [out, setOut] = useState(text);
  useOnEnter(ref, () => {
    if (reduced()) return;
    const pool = "ABCDEFGHIJKLMNOPQRSTUVWXYZ#%&/*+";
    const t0 = performance.now();
    const step = (t: number) => {
      const locked = Math.floor((t - t0) / 110);
      let s = "";
      for (let i = 0; i < text.length; i++) s += text[i] === " " || text[i] === "." ? text[i] : i < locked ? text[i] : pool[(Math.random() * pool.length) | 0];
      setOut(s);
      if (locked <= text.length) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  });
  return (
    <span ref={ref} className={cn("whitespace-nowrap", className)}>
      <span className="sr-only">{text}</span>
      <span aria-hidden>{out}</span>
    </span>
  );
}

/* ───────────── 18 · Odômetro ───────────── */

export function Odometer({ value, className }: { value: string; className?: string }) {
  const ref = useRef<HTMLSpanElement>(null);
  const [go, setGo] = useState(false);
  // Só começa quando o número já está bem dentro da tela, para a pessoa ver a fita girar.
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    if (reduced()) {
      setGo(true);
      return;
    }
    const io = new IntersectionObserver(
      ([e]) => {
        if (e.isIntersecting) {
          setTimeout(() => setGo(true), 250);
          io.disconnect();
        }
      },
      { rootMargin: "0px 0px -30% 0px", threshold: 1 },
    );
    io.observe(el);
    return () => io.disconnect();
  }, []);
  const digits = value.split("");
  const LAPS = 3; // a fita dá algumas voltas antes de parar
  return (
    <span ref={ref} className={cn("inline-flex", className)}>
      <span className="sr-only">{value}</span>
      {digits.map((d, i) =>
        /\d/.test(d) ? (
          <span key={i} aria-hidden className="inline-block h-[1em] w-[0.6em] overflow-hidden leading-[1em]">
            <span
              className="flex flex-col"
              style={{
                transform: `translateY(${go ? -(Number(d) + 10 * (LAPS - 1)) : 0}em)`,
                transition: reduced() ? "none" : `transform ${2 + i * 0.35}s cubic-bezier(.16,1,.3,1) ${i * 0.12}s`,
              }}
            >
              {Array.from({ length: 10 * LAPS }, (_, n) => (
                <span key={n} className="block h-[1em] text-center">
                  {n % 10}
                </span>
              ))}
            </span>
          </span>
        ) : (
          <span key={i} aria-hidden>
            {d}
          </span>
        ),
      )}
    </span>
  );
}

/* ───────────── 29 · Confete ───────────── */

export type ConfettiHandle = { fire: () => void };

export const Confetti = forwardRef<ConfettiHandle, { className?: string }>(function Confetti({ className }, ref) {
  const cv = useRef<HTMLCanvasElement>(null);
  useImperativeHandle(ref, () => ({
    fire() {
      const c = cv.current;
      if (!c || reduced()) return;
      const r = c.getBoundingClientRect();
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      c.width = r.width * dpr;
      c.height = r.height * dpr;
      const ctx = c.getContext("2d")!;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const cores = ["#FFAB49", "#FF5A3C", "#FF1A8C", "#8E3BD8", "#4A5BE0", "#3DDC97"];
      let bits = Array.from({ length: 140 }, () => ({
        x: r.width / 2,
        y: r.height * 0.55,
        vx: (Math.random() - 0.5) * 14,
        vy: Math.random() * -12 - 3,
        r: Math.random() * Math.PI,
        vr: (Math.random() - 0.5) * 0.3,
        w: 5 + Math.random() * 6,
        h: 3 + Math.random() * 4,
        c: cores[(Math.random() * cores.length) | 0],
      }));
      const step = () => {
        ctx.clearRect(0, 0, r.width, r.height);
        bits = bits.filter((b) => b.y < r.height + 40);
        for (const b of bits) {
          b.vy += 0.32;
          b.vx *= 0.992;
          b.x += b.vx;
          b.y += b.vy;
          b.r += b.vr;
          ctx.save();
          ctx.translate(b.x, b.y);
          ctx.rotate(b.r);
          ctx.fillStyle = b.c;
          ctx.fillRect(-b.w / 2, -b.h / 2, b.w, b.h);
          ctx.restore();
        }
        if (bits.length) requestAnimationFrame(step);
        else ctx.clearRect(0, 0, r.width, r.height); // para sozinho
      };
      requestAnimationFrame(step);
    },
  }));
  return <canvas ref={cv} aria-hidden className={cn("pointer-events-none absolute inset-0 z-20 size-full", className)} />;
});

/* ───────────── 28 · Partículas conectadas ───────────── */

export function NetBackground({ className, color = "#C98BFF" }: { className?: string; color?: string }) {
  const cv = useRef<HTMLCanvasElement>(null);
  useEffect(() => {
    const c = cv.current;
    if (!c || reduced()) return;
    const ctx = c.getContext("2d")!;
    let w = 0;
    let h = 0;
    const fit = () => {
      const r = c.getBoundingClientRect();
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      w = r.width;
      h = r.height;
      c.width = w * dpr;
      c.height = h * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };
    fit();
    addEventListener("resize", fit);
    let mx = -999;
    let my = -999;
    const host = c.parentElement!;
    const move = (e: PointerEvent) => {
      const r = c.getBoundingClientRect();
      mx = e.clientX - r.left;
      my = e.clientY - r.top;
    };
    const leave = () => {
      mx = my = -999;
    };
    host.addEventListener("pointermove", move);
    host.addEventListener("pointerleave", leave);
    const N = w < 500 ? 30 : 48;
    const ps = Array.from({ length: N }, () => ({ x: Math.random() * w, y: Math.random() * h, vx: (Math.random() - 0.5) * 0.4, vy: (Math.random() - 0.5) * 0.4 }));
    let raf = 0;
    let on = false;
    const frame = () => {
      ctx.clearRect(0, 0, w, h);
      for (const p of ps) {
        p.x += p.vx;
        p.y += p.vy;
        if (p.x < 0 || p.x > w) p.vx *= -1;
        if (p.y < 0 || p.y > h) p.vy *= -1;
        if (Math.hypot(p.x - mx, p.y - my) < 110) {
          p.x += (mx - p.x) * 0.01;
          p.y += (my - p.y) * 0.01;
        }
      }
      for (let i = 0; i < N; i++) {
        for (let j = i + 1; j < N; j++) {
          const dx = ps[i].x - ps[j].x;
          const dy = ps[i].y - ps[j].y;
          const d2 = dx * dx + dy * dy;
          if (d2 < 9000) {
            ctx.strokeStyle = `rgba(201,139,255,${(1 - d2 / 9000) * 0.35})`;
            ctx.lineWidth = 1;
            ctx.beginPath();
            ctx.moveTo(ps[i].x, ps[i].y);
            ctx.lineTo(ps[j].x, ps[j].y);
            ctx.stroke();
          }
        }
        ctx.fillStyle = color;
        ctx.beginPath();
        ctx.arc(ps[i].x, ps[i].y, 1.8, 0, 6.284);
        ctx.fill();
      }
      raf = requestAnimationFrame(frame);
    };
    // Só desenha enquanto está visível.
    const io = new IntersectionObserver(([e]) => {
      if (e.isIntersecting && !on) {
        on = true;
        raf = requestAnimationFrame(frame);
      } else if (!e.isIntersecting && on) {
        on = false;
        cancelAnimationFrame(raf);
      }
    }, { threshold: 0.04 });
    io.observe(c);
    return () => {
      io.disconnect();
      cancelAnimationFrame(raf);
      removeEventListener("resize", fit);
      host.removeEventListener("pointermove", move);
      host.removeEventListener("pointerleave", leave);
    };
  }, [color]);
  return <canvas ref={cv} aria-hidden className={cn("pointer-events-none absolute inset-0 size-full", className)} />;
}
