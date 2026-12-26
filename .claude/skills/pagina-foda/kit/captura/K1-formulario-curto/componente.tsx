"use client";
import * as React from "react";
import { useReducedMotion } from "motion/react";
import { CheckCircle2, Loader2 } from "lucide-react";

export type CampoCurto = {
  nome: string;
  rotulo: string;
  tipo?: "text" | "email" | "tel";
  placeholder?: string;
  /** padrão true */
  obrigatorio?: boolean;
  autoComplete?: string;
};
export type FormularioCurtoProps = {
  campos: CampoCurto[];
  /** recebe os valores por `nome`. Se lançar erro (ou rejeitar), mostra `mensagemErroEnvio`. */
  onSubmit?: (valores: Record<string, string>) => void | Promise<void>;
  titulo?: string;
  textoBotao?: string;
  textoEnviando?: string;
  tituloSucesso?: string;
  mensagemSucesso?: string;
  mensagemErroEnvio?: string;
  className?: string;
};

function validar(c: CampoCurto, v: string): string {
  const t = v.trim();
  if (!t) return c.obrigatorio === false ? "" : "Preencha este campo.";
  if (c.tipo === "email" && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(t)) return "Digite um e-mail válido.";
  if (c.tipo === "tel" && t.replace(/\D/g, "").length < 10) return "Digite o telefone com DDD.";
  return "";
}

function confete(canvas: HTMLCanvasElement, cores: string[]) {
  const ctx = canvas.getContext("2d");
  if (!ctx) return;
  const dpr = Math.min(window.devicePixelRatio || 1, 2);
  const w = (canvas.width = canvas.clientWidth * dpr);
  const h = (canvas.height = canvas.clientHeight * dpr);
  const pecas = Array.from({ length: 90 }, () => ({
    x: w / 2 + (Math.random() - 0.5) * w * 0.2,
    y: h * 0.45,
    vx: (Math.random() - 0.5) * 16 * dpr,
    vy: (-Math.random() * 14 - 6) * dpr,
    r: Math.random() * Math.PI,
    vr: (Math.random() - 0.5) * 0.4,
    l: (6 + Math.random() * 6) * dpr,
    a: (3 + Math.random() * 4) * dpr,
    cor: cores[Math.floor(Math.random() * cores.length)],
  }));
  const ini = performance.now();
  const dur = 1800;
  const passo = (agora: number) => {
    const t = agora - ini;
    ctx.clearRect(0, 0, w, h);
    const fade = t > dur - 500 ? Math.max(0, (dur - t) / 500) : 1;
    for (const p of pecas) {
      p.vy += 0.45 * dpr;
      p.vx *= 0.99;
      p.x += p.vx;
      p.y += p.vy;
      p.r += p.vr;
      ctx.save();
      ctx.globalAlpha = fade;
      ctx.translate(p.x, p.y);
      ctx.rotate(p.r);
      ctx.fillStyle = p.cor;
      ctx.fillRect(-p.l / 2, -p.a / 2, p.l, p.a);
      ctx.restore();
    }
    if (t < dur) requestAnimationFrame(passo);
    else ctx.clearRect(0, 0, w, h);
  };
  requestAnimationFrame(passo);
}

/** K1 · formulário curto. 2 ou 3 campos, erro por campo, estado de envio e, ao enviar, chuva de confete curta (canvas próprio) + mensagem de sucesso. */
export function FormularioCurto({
  campos, onSubmit, titulo, textoBotao = "Enviar", textoEnviando = "Enviando...",
  tituloSucesso = "Tudo certo!", mensagemSucesso = "Recebemos seus dados.", mensagemErroEnvio = "Não foi possível enviar. Tente de novo.", className = "",
}: FormularioCurtoProps) {
  const id = React.useId();
  const reduzir = useReducedMotion();
  const [valores, setValores] = React.useState<Record<string, string>>({});
  const [erros, setErros] = React.useState<Record<string, string>>({});
  const [estado, setEstado] = React.useState<"parado" | "enviando" | "ok">("parado");
  const [erroEnvio, setErroEnvio] = React.useState("");
  const canvas = React.useRef<HTMLCanvasElement>(null);
  const sonda = React.useRef<HTMLDivElement>(null);

  const enviar = async (e: React.FormEvent) => {
    e.preventDefault();
    const novos: Record<string, string> = {};
    for (const c of campos) { const m = validar(c, valores[c.nome] ?? ""); if (m) novos[c.nome] = m; }
    setErros(novos);
    setErroEnvio("");
    const primeiro = campos.find((c) => novos[c.nome]);
    if (primeiro) { document.getElementById(`${id}-${primeiro.nome}`)?.focus(); return; }
    setEstado("enviando");
    try {
      await onSubmit?.(Object.fromEntries(campos.map((c) => [c.nome, (valores[c.nome] ?? "").trim()])));
      setEstado("ok");
      if (!reduzir && canvas.current && sonda.current) {
        const cores = Array.from(sonda.current.children).map((el) => getComputedStyle(el).backgroundColor);
        confete(canvas.current, cores);
      }
    } catch {
      setEstado("parado");
      setErroEnvio(mensagemErroEnvio);
    }
  };

  return (
    <div className={`relative mx-auto w-full max-w-md rounded-xl border border-border bg-card p-6 text-card-foreground sm:p-8 ${className}`}>
      {/* sonda de cores do tema para o confete */}
      <div ref={sonda} aria-hidden className="hidden">
        <i className="bg-primary" /><i className="bg-accent" /><i className="bg-foreground" /><i className="bg-muted-foreground" />
      </div>
      {estado === "ok" ? (
        <div role="status" className="flex flex-col items-center gap-3 py-6 text-center">
          <CheckCircle2 aria-hidden className="size-12 text-accent" />
          <p className="text-2xl font-bold">{tituloSucesso}</p>
          <p className="text-pretty text-muted-foreground">{mensagemSucesso}</p>
        </div>
      ) : (
        <form onSubmit={enviar} noValidate className="flex flex-col gap-4">
          {titulo && <h2 className="text-2xl font-bold tracking-tight">{titulo}</h2>}
          {campos.map((c) => {
            const err = erros[c.nome];
            const fid = `${id}-${c.nome}`;
            return (
              <div key={c.nome} className="flex flex-col gap-1.5">
                <label htmlFor={fid} className="text-sm font-medium">{c.rotulo}</label>
                <input
                  id={fid}
                  name={c.nome}
                  type={c.tipo ?? "text"}
                  inputMode={c.tipo === "tel" ? "tel" : c.tipo === "email" ? "email" : undefined}
                  autoComplete={c.autoComplete}
                  placeholder={c.placeholder}
                  required={c.obrigatorio !== false}
                  aria-invalid={!!err}
                  aria-describedby={err ? `${fid}-e` : undefined}
                  disabled={estado === "enviando"}
                  value={valores[c.nome] ?? ""}
                  onChange={(ev) => { setValores((v) => ({ ...v, [c.nome]: ev.target.value })); if (err) setErros((x) => ({ ...x, [c.nome]: "" })); }}
                  className={`h-12 rounded-md border bg-background px-3 text-base text-foreground placeholder:text-muted-foreground focus-visible:outline-2 focus-visible:outline-offset-1 focus-visible:outline-ring disabled:opacity-60 ${err ? "border-primary ring-2 ring-primary/40" : "border-border"}`}
                />
                {err && <p id={`${fid}-e`} role="alert" className="text-sm font-medium text-primary">{err}</p>}
              </div>
            );
          })}
          {erroEnvio && <p role="alert" className="rounded-md border border-primary bg-primary/10 px-3 py-2 text-sm font-medium">{erroEnvio}</p>}
          <button
            type="submit"
            disabled={estado === "enviando"}
            className="mt-1 inline-flex h-12 items-center justify-center gap-2 rounded-md bg-primary px-6 text-base font-semibold text-primary-foreground transition-[filter] hover:brightness-110 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring disabled:cursor-wait disabled:opacity-80"
          >
            {estado === "enviando" && <Loader2 aria-hidden className="size-5 animate-spin motion-reduce:animate-none" />}
            {estado === "enviando" ? textoEnviando : textoBotao}
          </button>
        </form>
      )}
      <canvas ref={canvas} aria-hidden className="pointer-events-none fixed inset-0 z-50 size-full" />
    </div>
  );
}
export default FormularioCurto;
