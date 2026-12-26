"use client";
import * as React from "react";
import { AnimatePresence, motion, useReducedMotion } from "motion/react";

export type PerguntaChat = { pergunta: string; resposta: string };
export type EstiloChatProps = {
  titulo?: string;
  subtitulo?: string;
  itens: PerguntaChat[];
  /** nome de quem responde (aparece pequeno acima da resposta). */
  atendente?: string;
  /** tempo dos três pontinhos, em ms. Padrão 900. */
  tempoDigitando?: number;
  className?: string;
};

type Estado = "fechada" | "digitando" | "respondida";

/** F3 · estilo chat. Cada pergunta é um balão do cliente (direita); ao clicar, três pontinhos e a resposta chega como balão do lado oposto. */
export function EstiloChat({ titulo, subtitulo, itens, atendente, tempoDigitando = 900, className = "" }: EstiloChatProps) {
  const reduzir = useReducedMotion();
  const [estados, setEstados] = React.useState<Estado[]>(() => itens.map(() => "fechada"));
  const timers = React.useRef<Record<number, ReturnType<typeof setTimeout>>>({});

  React.useEffect(() => () => { Object.values(timers.current).forEach(clearTimeout); }, []);

  const set = (i: number, s: Estado) => setEstados((e) => e.map((x, j) => (j === i ? s : x)));

  const clicar = (i: number) => {
    const s = estados[i];
    if (s !== "fechada") { clearTimeout(timers.current[i]); set(i, "fechada"); return; }
    if (reduzir || tempoDigitando <= 0) { set(i, "respondida"); return; }
    set(i, "digitando");
    timers.current[i] = setTimeout(() => set(i, "respondida"), tempoDigitando);
  };

  const anim = reduzir
    ? { initial: false as const, transition: { duration: 0 } }
    : { initial: { opacity: 0, y: 10, scale: 0.96 }, animate: { opacity: 1, y: 0, scale: 1 }, exit: { opacity: 0, scale: 0.96 }, transition: { duration: 0.25 } };

  return (
    <section className={`mx-auto w-full max-w-2xl px-4 py-16 sm:px-6 ${className}`}>
      {(titulo || subtitulo) && (
        <header className="mb-8 text-center">
          {titulo && <h2 className="text-balance text-3xl font-bold tracking-tight sm:text-4xl">{titulo}</h2>}
          {subtitulo && <p className="mx-auto mt-3 max-w-xl text-pretty text-muted-foreground">{subtitulo}</p>}
        </header>
      )}
      <ul className="m-0 flex list-none flex-col gap-5 p-0">
        {itens.map((it, i) => {
          const s = estados[i];
          return (
            <li key={i} className="flex flex-col gap-2">
              <button
                aria-expanded={s !== "fechada"}
                onClick={() => clicar(i)}
                className="ml-auto max-w-[85%] rounded-xl rounded-br-sm bg-primary px-4 py-3 text-left text-primary-foreground transition-[filter] hover:brightness-110 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring"
              >
                {it.pergunta}
              </button>
              <div aria-live="polite" className="mr-auto max-w-[90%]">
                <AnimatePresence mode="wait" initial={false}>
                  {s === "digitando" && (
                    <motion.div key="d" {...anim} role="status" className="flex w-16 items-center justify-center gap-1 rounded-xl rounded-bl-sm bg-muted px-4 py-3.5">
                      <span className="sr-only">Digitando</span>
                      {[0, 1, 2].map((k) => (
                        <motion.span
                          key={k}
                          aria-hidden
                          className="size-2 rounded-full bg-muted-foreground"
                          animate={reduzir ? undefined : { opacity: [0.3, 1, 0.3], y: [0, -3, 0] }}
                          transition={{ duration: 0.9, repeat: Infinity, delay: k * 0.15 }}
                        />
                      ))}
                    </motion.div>
                  )}
                  {s === "respondida" && (
                    <motion.div key="r" {...anim} className="rounded-xl rounded-bl-sm border border-border bg-card px-4 py-3 text-card-foreground">
                      {atendente && <p className="mb-1 text-xs font-semibold text-accent">{atendente}</p>}
                      <p className="text-pretty">{it.resposta}</p>
                    </motion.div>
                  )}
                </AnimatePresence>
              </div>
            </li>
          );
        })}
      </ul>
    </section>
  );
}
export default EstiloChat;
