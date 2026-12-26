"use client";
import * as React from "react";
import { AnimatePresence, motion, useReducedMotion } from "motion/react";
import { ArrowLeft, CalendarCheck } from "lucide-react";

export type DadosAgendamento = { data: Date; dataISO: string; hora: string; nome: string; telefone: string };
export type AgendamentoProps = {
  /** primeiro dia da faixa. Padrão: hoje. */
  inicio?: Date;
  /** quantos dias mostrar. Padrão 7. */
  dias?: number;
  /** horários de cada dia ("09:00"). Padrão: lista fixa da manhã e da tarde. */
  horarios?: string[];
  /** horários ocupados, "AAAA-MM-DD HH:MM". */
  ocupados?: string[];
  /** se true, domingos não aparecem como disponíveis. Padrão true. */
  pularDomingos?: boolean;
  /** nome do serviço, mostrado no resumo. */
  servico?: string;
  titulo?: string;
  onConfirmar?: (dados: DadosAgendamento) => void | Promise<void>;
  className?: string;
};

const PADRAO = ["09:00", "10:00", "11:00", "14:00", "15:00", "16:00", "17:00"];
const iso = (d: Date) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
const semana = new Intl.DateTimeFormat("pt-BR", { weekday: "short" });
const fmtLonga = new Intl.DateTimeFormat("pt-BR", { weekday: "long", day: "numeric", month: "long" });
const longa = { format: (d: Date) => { const t = fmtLonga.format(d); return t.charAt(0).toUpperCase() + t.slice(1); } };

/** K5 · agendamento. Dia (faixa de 7 dias), hora (botões), depois nome e telefone; confirmação com resumo. */
export function Agendamento({
  inicio, dias = 7, horarios = PADRAO, ocupados = [], pularDomingos = true, servico, titulo, onConfirmar, className = "",
}: AgendamentoProps) {
  const id = React.useId();
  const reduzir = useReducedMotion();
  const [base] = React.useState(() => { const d = inicio ? new Date(inicio) : new Date(); d.setHours(0, 0, 0, 0); return d; });
  const lista = React.useMemo(() => Array.from({ length: dias }, (_, k) => { const d = new Date(base); d.setDate(d.getDate() + k); return d; }), [base, dias]);
  const [dia, setDia] = React.useState<Date | null>(null);
  const [hora, setHora] = React.useState<string | null>(null);
  const [passo, setPasso] = React.useState<"hora" | "dados" | "ok">("hora");
  const [erros, setErros] = React.useState<{ nome?: string; telefone?: string }>({});
  const [enviando, setEnviando] = React.useState(false);
  const [erroEnvio, setErroEnvio] = React.useState("");
  const [dados, setDados] = React.useState({ nome: "", telefone: "" });
  const tit = React.useRef<HTMLHeadingElement>(null);
  const montou = React.useRef(false);

  React.useEffect(() => { if (!montou.current) { montou.current = true; return; } if (passo === "ok") tit.current?.focus(); }, [passo]);

  const indisponivel = (d: Date) => pularDomingos && d.getDay() === 0;
  const livres = dia ? horarios.filter((h) => !ocupados.includes(`${iso(dia)} ${h}`)) : [];

  const confirmar = async (e: React.FormEvent) => {
    e.preventDefault();
    const n: { nome?: string; telefone?: string } = {};
    if (dados.nome.trim().length < 2) n.nome = "Digite seu nome.";
    if (dados.telefone.replace(/\D/g, "").length < 10) n.telefone = "Digite o telefone com DDD.";
    setErros(n);
    if (n.nome) { document.getElementById(`${id}-nome`)?.focus(); return; }
    if (n.telefone) { document.getElementById(`${id}-tel`)?.focus(); return; }
    setEnviando(true); setErroEnvio("");
    try {
      await onConfirmar?.({ data: dia!, dataISO: iso(dia!), hora: hora!, nome: dados.nome.trim(), telefone: dados.telefone.trim() });
      setPasso("ok");
    } catch { setErroEnvio("Não foi possível confirmar. Tente de novo."); }
    finally { setEnviando(false); }
  };

  const anim = reduzir
    ? { initial: false as const, transition: { duration: 0 } }
    : { initial: { opacity: 0, y: 10 }, animate: { opacity: 1, y: 0 }, exit: { opacity: 0 }, transition: { duration: 0.2 } };

  const botaoPrim = "inline-flex h-12 w-full items-center justify-center rounded-md bg-primary px-6 text-base font-semibold text-primary-foreground hover:brightness-110 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring disabled:opacity-70";

  return (
    <div className={`mx-auto w-full max-w-xl rounded-xl border border-border bg-card p-5 text-card-foreground sm:p-8 ${className}`}>
      <AnimatePresence mode="wait" initial={false}>
        {passo === "ok" ? (
          <motion.div key="ok" {...anim} role="status" className="flex flex-col items-center gap-3 text-center">
            <CalendarCheck aria-hidden className="size-12 text-accent" />
            <h2 ref={tit} tabIndex={-1} className="text-2xl font-bold outline-none">Agendamento confirmado</h2>
            <dl className="m-0 w-full divide-y divide-border rounded-lg border border-border text-left">
              {servico && <Linha t="Serviço" v={servico} />}
              <Linha t="Dia" v={longa.format(dia!)} />
              <Linha t="Hora" v={hora!} />
              <Linha t="Nome" v={dados.nome} />
              <Linha t="Telefone" v={dados.telefone} />
            </dl>
          </motion.div>
        ) : passo === "dados" ? (
          <motion.form key="dados" {...anim} onSubmit={confirmar} noValidate className="flex flex-col gap-4">
            <button type="button" onClick={() => setPasso("hora")} className="inline-flex w-fit items-center gap-1.5 text-sm font-medium text-muted-foreground hover:text-foreground focus-visible:outline-2 focus-visible:outline-ring">
              <ArrowLeft aria-hidden className="size-4" /> Trocar dia ou hora
            </button>
            <p className="rounded-lg bg-muted px-4 py-3 font-medium">
              {longa.format(dia!)}, às {hora}
            </p>
            <div className="flex flex-col gap-1.5">
              <label htmlFor={`${id}-nome`} className="text-sm font-medium">Nome</label>
              <input id={`${id}-nome`} autoComplete="name" value={dados.nome} aria-invalid={!!erros.nome} aria-describedby={erros.nome ? `${id}-en` : undefined}
                onChange={(e) => setDados((d) => ({ ...d, nome: e.target.value }))}
                className={`h-12 rounded-md border bg-background px-3 text-base focus-visible:outline-2 focus-visible:outline-offset-1 focus-visible:outline-ring ${erros.nome ? "border-primary ring-2 ring-primary/40" : "border-border"}`} />
              {erros.nome && <p id={`${id}-en`} role="alert" className="text-sm font-medium text-primary">{erros.nome}</p>}
            </div>
            <div className="flex flex-col gap-1.5">
              <label htmlFor={`${id}-tel`} className="text-sm font-medium">Telefone</label>
              <input id={`${id}-tel`} type="tel" inputMode="tel" autoComplete="tel" value={dados.telefone} aria-invalid={!!erros.telefone} aria-describedby={erros.telefone ? `${id}-et` : undefined}
                onChange={(e) => setDados((d) => ({ ...d, telefone: e.target.value }))}
                className={`h-12 rounded-md border bg-background px-3 text-base focus-visible:outline-2 focus-visible:outline-offset-1 focus-visible:outline-ring ${erros.telefone ? "border-primary ring-2 ring-primary/40" : "border-border"}`} />
              {erros.telefone && <p id={`${id}-et`} role="alert" className="text-sm font-medium text-primary">{erros.telefone}</p>}
            </div>
            {erroEnvio && <p role="alert" className="text-sm font-medium text-primary">{erroEnvio}</p>}
            <button type="submit" disabled={enviando} className={botaoPrim}>{enviando ? "Confirmando..." : "Confirmar agendamento"}</button>
          </motion.form>
        ) : (
          <motion.div key="hora" {...anim}>
            {titulo && <h2 className="mb-5 text-2xl font-bold tracking-tight">{titulo}</h2>}
            <h3 className="mb-3 text-sm font-semibold text-muted-foreground">1. Escolha o dia</h3>
            <div role="group" aria-label="Dias disponíveis" className="-mx-1 flex gap-2 overflow-x-auto px-1 pb-2">
              {lista.map((d) => {
                const off = indisponivel(d);
                const sel = dia && iso(dia) === iso(d);
                return (
                  <button key={iso(d)} type="button" disabled={off} aria-pressed={!!sel}
                    aria-label={longa.format(d)}
                    onClick={() => { setDia(d); setHora(null); }}
                    className={`flex min-w-14 shrink-0 flex-col items-center rounded-lg border px-3 py-2.5 transition-colors focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring disabled:cursor-not-allowed disabled:opacity-40 ${sel ? "border-primary bg-primary text-primary-foreground" : "border-border bg-background hover:bg-muted"}`}>
                    <span className="text-xs uppercase">{semana.format(d).replace(".", "")}</span>
                    <span className="text-xl font-bold">{d.getDate()}</span>
                  </button>
                );
              })}
            </div>

            <h3 className="mb-3 mt-6 text-sm font-semibold text-muted-foreground">2. Escolha a hora</h3>
            {!dia ? (
              <p className="text-sm text-muted-foreground">Escolha um dia para ver os horários.</p>
            ) : livres.length === 0 ? (
              <p role="status" className="text-sm text-muted-foreground">Sem horários neste dia. Escolha outro.</p>
            ) : (
              <div role="group" aria-label="Horários disponíveis" className="grid grid-cols-3 gap-2 sm:grid-cols-4">
                {livres.map((h) => (
                  <button key={h} type="button" aria-pressed={hora === h} onClick={() => setHora(h)}
                    className={`h-11 rounded-md border text-base font-medium transition-colors focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring ${hora === h ? "border-primary bg-primary text-primary-foreground" : "border-border bg-background hover:bg-muted"}`}>
                    {h}
                  </button>
                ))}
              </div>
            )}
            <button type="button" disabled={!dia || !hora} onClick={() => setPasso("dados")} className={`${botaoPrim} mt-6`}>Continuar</button>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
}

function Linha({ t, v }: { t: string; v: string }) {
  return (
    <div className="flex justify-between gap-4 px-4 py-2.5">
      <dt className="text-muted-foreground">{t}</dt>
      <dd className="m-0 break-words text-right font-medium">{v}</dd>
    </div>
  );
}
export default Agendamento;
