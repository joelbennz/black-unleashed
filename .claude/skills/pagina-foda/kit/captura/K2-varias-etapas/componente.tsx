"use client";
import * as React from "react";
import { AnimatePresence, motion, useReducedMotion } from "motion/react";
import { ArrowLeft, ArrowRight, CheckCircle2, Loader2 } from "lucide-react";

export type OpcaoEtapa = string | { valor: string; rotulo: string };
export type EtapaQuiz = {
  id: string;
  pergunta: string;
  descricao?: string;
  /** "opcoes" = múltipla escolha (uma resposta); os demais são campo de texto. Padrão "opcoes". */
  tipo?: "opcoes" | "texto" | "email" | "tel";
  opcoes?: OpcaoEtapa[];
  placeholder?: string;
  /** padrão true */
  obrigatoria?: boolean;
};
export type VariasEtapasProps = {
  etapas: EtapaQuiz[];
  /** chamado no envio final com as respostas por `id`. */
  onConcluir?: (respostas: Record<string, string>) => void | Promise<void>;
  tituloResumo?: string;
  textoEnviar?: string;
  tituloFinal?: string;
  mensagemFinal?: string;
  className?: string;
};

const norm = (o: OpcaoEtapa) => (typeof o === "string" ? { valor: o, rotulo: o } : o);

function erroDe(e: EtapaQuiz, v: string): string {
  const t = v.trim();
  if (!t) return e.obrigatoria === false ? "" : e.tipo && e.tipo !== "opcoes" ? "Preencha este campo." : "Escolha uma opção.";
  if (e.tipo === "email" && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(t)) return "Digite um e-mail válido.";
  if (e.tipo === "tel" && t.replace(/\D/g, "").length < 10) return "Digite o telefone com DDD.";
  return "";
}

/** K2 · várias etapas. Uma pergunta por tela, barra de progresso, voltar/avançar e resumo no fim. Para quiz e diagnóstico. */
export function VariasEtapas({
  etapas, onConcluir, tituloResumo = "Confira suas respostas", textoEnviar = "Enviar", tituloFinal = "Pronto!", mensagemFinal = "Recebemos suas respostas.", className = "",
}: VariasEtapasProps) {
  const id = React.useId();
  const reduzir = useReducedMotion();
  const [i, setI] = React.useState(0);
  const [dir, setDir] = React.useState(1);
  const [resp, setResp] = React.useState<Record<string, string>>({});
  const [erro, setErro] = React.useState("");
  const [estado, setEstado] = React.useState<"parado" | "enviando" | "ok">("parado");
  const titulo = React.useRef<HTMLHeadingElement>(null);
  const montou = React.useRef(false);

  const resumo = i >= etapas.length;
  const e = etapas[i];
  const total = etapas.length;
  const pct = estado === "ok" ? 100 : Math.round((Math.min(i, total) / total) * 100);

  React.useEffect(() => {
    if (!montou.current) { montou.current = true; return; }
    titulo.current?.focus();
  }, [i, estado]);

  const ir = (n: number) => { setDir(n > i ? 1 : -1); setErro(""); setI(n); };
  const avancar = () => {
    const m = erroDe(e, resp[e.id] ?? "");
    if (m) { setErro(m); return; }
    ir(i + 1);
  };
  const enviar = async () => {
    setEstado("enviando");
    try { await onConcluir?.(resp); setEstado("ok"); } catch { setEstado("parado"); setErro("Não foi possível enviar. Tente de novo."); }
  };

  const anim = reduzir
    ? { initial: false as const, transition: { duration: 0 } }
    : { initial: { opacity: 0, x: 28 * dir }, animate: { opacity: 1, x: 0 }, exit: { opacity: 0, x: -28 * dir }, transition: { duration: 0.22 } };

  const botao = "inline-flex h-12 items-center justify-center gap-2 rounded-md px-6 text-base font-semibold focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring";

  return (
    <div className={`mx-auto w-full max-w-xl rounded-xl border border-border bg-card p-5 text-card-foreground sm:p-8 ${className}`}>
      <div
        role="progressbar"
        aria-label="Progresso"
        aria-valuemin={0}
        aria-valuemax={100}
        aria-valuenow={pct}
        aria-valuetext={estado === "ok" ? "Concluído" : resumo ? "Resumo" : `Etapa ${i + 1} de ${total}`}
        className="mb-6 h-2 w-full overflow-hidden rounded-full bg-muted"
      >
        <div className="h-full rounded-full bg-primary transition-[width] duration-300 motion-reduce:transition-none" style={{ width: `${pct}%` }} />
      </div>

      <AnimatePresence mode="wait" initial={false}>
        {estado === "ok" ? (
          <motion.div key="fim" {...anim} role="status" className="flex flex-col items-center gap-3 py-6 text-center">
            <CheckCircle2 aria-hidden className="size-12 text-accent" />
            <h2 ref={titulo} tabIndex={-1} className="text-2xl font-bold outline-none">{tituloFinal}</h2>
            <p className="text-pretty text-muted-foreground">{mensagemFinal}</p>
          </motion.div>
        ) : resumo ? (
          <motion.div key="resumo" {...anim}>
            <h2 ref={titulo} tabIndex={-1} className="text-2xl font-bold tracking-tight outline-none">{tituloResumo}</h2>
            <dl className="mt-5 divide-y divide-border rounded-lg border border-border">
              {etapas.map((x, k) => {
                const v = resp[x.id];
                const rot = x.tipo && x.tipo !== "opcoes" ? v : x.opcoes?.map(norm).find((o) => o.valor === v)?.rotulo ?? v;
                return (
                  <div key={x.id} className="flex items-start justify-between gap-3 px-4 py-3">
                    <div className="min-w-0">
                      <dt className="text-sm text-muted-foreground">{x.pergunta}</dt>
                      <dd className="m-0 break-words font-medium">{rot || "-"}</dd>
                    </div>
                    <button type="button" onClick={() => ir(k)} className="shrink-0 text-sm font-medium text-primary underline underline-offset-4 focus-visible:outline-2 focus-visible:outline-ring">
                      Editar<span className="sr-only">: {x.pergunta}</span>
                    </button>
                  </div>
                );
              })}
            </dl>
            {erro && <p role="alert" className="mt-3 text-sm font-medium text-primary">{erro}</p>}
            <div className="mt-6 flex justify-between gap-3">
              <button type="button" onClick={() => ir(total - 1)} className={`${botao} border border-border bg-background`}>
                <ArrowLeft aria-hidden className="size-5" /> Voltar
              </button>
              <button type="button" onClick={enviar} disabled={estado === "enviando"} className={`${botao} bg-primary text-primary-foreground disabled:opacity-80`}>
                {estado === "enviando" && <Loader2 aria-hidden className="size-5 animate-spin motion-reduce:animate-none" />}
                {textoEnviar}
              </button>
            </div>
          </motion.div>
        ) : (
          <motion.div key={e.id} {...anim}>
            <p className="text-sm font-medium text-muted-foreground">Pergunta {i + 1} de {total}</p>
            <form onSubmit={(ev) => { ev.preventDefault(); avancar(); }} noValidate>
              <fieldset className="m-0 min-w-0 border-0 p-0">
                <legend className="w-full">
                  <h2 ref={titulo} tabIndex={-1} className="mt-1 text-balance text-2xl font-bold tracking-tight outline-none">{e.pergunta}</h2>
                  {e.descricao && <span className="mt-2 block text-pretty text-muted-foreground">{e.descricao}</span>}
                </legend>
                <div className="mt-5">
                  {!e.tipo || e.tipo === "opcoes" ? (
                    <div className="flex flex-col gap-2.5">
                      {e.opcoes?.map(norm).map((o) => {
                        const sel = resp[e.id] === o.valor;
                        return (
                          <label key={o.valor} className={`flex min-h-12 cursor-pointer items-center gap-3 rounded-md border px-4 py-3 transition-colors has-[:focus-visible]:outline-2 has-[:focus-visible]:outline-offset-2 has-[:focus-visible]:outline-ring ${sel ? "border-primary bg-primary/10" : "border-border bg-background hover:bg-muted"}`}>
                            <input
                              type="radio"
                              name={`${id}-${e.id}`}
                              value={o.valor}
                              checked={sel}
                              onChange={() => { setResp((r) => ({ ...r, [e.id]: o.valor })); setErro(""); }}
                              className="size-4 accent-[var(--primary)]"
                            />
                            <span>{o.rotulo}</span>
                          </label>
                        );
                      })}
                    </div>
                  ) : (
                    <input
                      type={e.tipo === "texto" ? "text" : e.tipo}
                      inputMode={e.tipo === "tel" ? "tel" : e.tipo === "email" ? "email" : undefined}
                      aria-label={e.pergunta}
                      aria-invalid={!!erro}
                      aria-describedby={erro ? `${id}-erro` : undefined}
                      placeholder={e.placeholder}
                      value={resp[e.id] ?? ""}
                      onChange={(ev) => { setResp((r) => ({ ...r, [e.id]: ev.target.value })); setErro(""); }}
                      className="h-12 w-full rounded-md border border-border bg-background px-3 text-base text-foreground placeholder:text-muted-foreground focus-visible:outline-2 focus-visible:outline-offset-1 focus-visible:outline-ring"
                    />
                  )}
                </div>
              </fieldset>
              {erro && <p id={`${id}-erro`} role="alert" className="mt-3 text-sm font-medium text-primary">{erro}</p>}
              <div className="mt-6 flex justify-between gap-3">
                <button type="button" onClick={() => ir(i - 1)} disabled={i === 0} className={`${botao} border border-border bg-background disabled:invisible`}>
                  <ArrowLeft aria-hidden className="size-5" /> Voltar
                </button>
                <button type="submit" className={`${botao} bg-primary text-primary-foreground`}>
                  {i === total - 1 ? "Ver resumo" : "Avançar"} <ArrowRight aria-hidden className="size-5" />
                </button>
              </div>
            </form>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
}
export default VariasEtapas;
