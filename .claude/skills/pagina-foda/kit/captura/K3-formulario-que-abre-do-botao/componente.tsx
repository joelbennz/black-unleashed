"use client";
import * as React from "react";
import { AnimatePresence, motion, useReducedMotion } from "motion/react";
import { X } from "lucide-react";

export type CampoJanela = {
  nome: string;
  rotulo: string;
  tipo?: "text" | "email" | "tel";
  placeholder?: string;
  autoComplete?: string;
};
export type FormularioDoBotaoProps = {
  textoBotao: string;
  titulo: string;
  campos: CampoJanela[];
  textoEnviar?: string;
  /** recebe os valores por `nome`. A janela fecha ao enviar. */
  onSubmit?: (valores: Record<string, string>) => void | Promise<void>;
  /** aviso exibido no lugar do botão depois de enviado. */
  mensagemEnviado?: string;
  /** alinhamento da janela em relação ao botão. Padrão "centro". */
  alinhar?: "inicio" | "centro" | "fim";
  /** abre para "baixo" (padrão) ou "cima". */
  direcao?: "baixo" | "cima";
  className?: string;
};

const alin = { inicio: "left-0", centro: "left-1/2 -translate-x-1/2", fim: "right-0" } as const;
const origem = { inicio: "left", centro: "center", fim: "right" } as const;

/** K3 · formulário que abre do botão. O botão se expande numa janela pequena, ancorada nele, com o formulário. Fecha ao enviar, com Esc, no X ou ao tocar fora. */
export function FormularioDoBotao({
  textoBotao, titulo, campos, textoEnviar = "Enviar", onSubmit, mensagemEnviado, alinhar = "centro", direcao = "baixo", className = "",
}: FormularioDoBotaoProps) {
  const id = React.useId();
  const reduzir = useReducedMotion();
  const [aberto, setAberto] = React.useState(false);
  const [enviado, setEnviado] = React.useState(false);
  const [enviando, setEnviando] = React.useState(false);
  const [erro, setErro] = React.useState("");
  const raiz = React.useRef<HTMLDivElement>(null);
  const botao = React.useRef<HTMLButtonElement>(null);
  const janela = React.useRef<HTMLDivElement>(null);

  const fechar = React.useCallback(() => { setAberto(false); setErro(""); botao.current?.focus(); }, []);

  React.useEffect(() => {
    if (!aberto) return;
    const fora = (e: PointerEvent) => { if (raiz.current && !raiz.current.contains(e.target as Node)) fechar(); };
    const esc = (e: KeyboardEvent) => { if (e.key === "Escape") fechar(); };
    document.addEventListener("pointerdown", fora);
    document.addEventListener("keydown", esc);
    janela.current?.querySelector<HTMLElement>("input")?.focus();
    return () => { document.removeEventListener("pointerdown", fora); document.removeEventListener("keydown", esc); };
  }, [aberto, fechar]);

  const enviar = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    const fd = new FormData(e.currentTarget);
    const valores = Object.fromEntries(campos.map((c) => [c.nome, String(fd.get(c.nome) ?? "").trim()]));
    setEnviando(true);
    setErro("");
    try { await onSubmit?.(valores); setEnviado(true); setAberto(false); botao.current?.focus(); }
    catch { setErro("Não foi possível enviar. Tente de novo."); }
    finally { setEnviando(false); }
  };

  const ini = reduzir ? { opacity: 1 } : { opacity: 0, scale: 0.35 };
  const topo = direcao === "baixo" ? "top-0" : "bottom-0";

  return (
    <div ref={raiz} className={`relative inline-block ${className}`}>
      {enviado && mensagemEnviado && !aberto ? (
        <p role="status" className="inline-flex h-12 items-center rounded-full border border-border bg-card px-6 font-medium text-card-foreground">{mensagemEnviado}</p>
      ) : (
        <button
          ref={botao}
          type="button"
          aria-haspopup="dialog"
          aria-expanded={aberto}
          aria-controls={`${id}-j`}
          onClick={() => setAberto(true)}
          className={`inline-flex h-12 items-center justify-center rounded-full bg-primary px-7 text-base font-semibold text-primary-foreground transition-[filter,opacity] hover:brightness-110 focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring ${aberto ? "opacity-0" : ""}`}
        >
          {textoBotao}
        </button>
      )}

      <AnimatePresence>
        {aberto && (
          <div className={`absolute z-40 w-[min(22rem,calc(100vw-2rem))] ${topo} ${alin[alinhar]}`}>
            <motion.div
              ref={janela}
              id={`${id}-j`}
              role="dialog"
              aria-labelledby={`${id}-t`}
              initial={ini}
              animate={{ opacity: 1, scale: 1 }}
              exit={reduzir ? { opacity: 0 } : { opacity: 0, scale: 0.5 }}
              transition={{ duration: reduzir ? 0 : 0.22, ease: "easeOut" }}
              style={{ transformOrigin: `${origem[alinhar]} ${direcao === "baixo" ? "top" : "bottom"}` }}
              className="rounded-xl border border-border bg-card p-5 text-card-foreground shadow-2xl shadow-primary/20"
            >
              <div className="mb-4 flex items-start justify-between gap-3">
                <h2 id={`${id}-t`} className="text-lg font-bold leading-snug">{titulo}</h2>
                <button type="button" onClick={fechar} aria-label="Fechar" className="-m-1 rounded-md p-1 text-muted-foreground hover:text-foreground focus-visible:outline-2 focus-visible:outline-ring">
                  <X aria-hidden className="size-5" />
                </button>
              </div>
              <form onSubmit={enviar} className="flex flex-col gap-3">
                {campos.map((c) => (
                  <div key={c.nome} className="flex flex-col gap-1">
                    <label htmlFor={`${id}-${c.nome}`} className="text-sm font-medium">{c.rotulo}</label>
                    <input
                      id={`${id}-${c.nome}`}
                      name={c.nome}
                      type={c.tipo ?? "text"}
                      inputMode={c.tipo === "tel" ? "tel" : c.tipo === "email" ? "email" : undefined}
                      autoComplete={c.autoComplete}
                      placeholder={c.placeholder}
                      required
                      className="h-11 rounded-md border border-border bg-background px-3 text-base text-foreground placeholder:text-muted-foreground focus-visible:outline-2 focus-visible:outline-offset-1 focus-visible:outline-ring"
                    />
                  </div>
                ))}
                {erro && <p role="alert" className="text-sm font-medium text-primary">{erro}</p>}
                <button type="submit" disabled={enviando} className="mt-1 h-11 rounded-md bg-primary px-5 font-semibold text-primary-foreground hover:brightness-110 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring disabled:opacity-70">
                  {enviando ? "Enviando..." : textoEnviar}
                </button>
              </form>
            </motion.div>
          </div>
        )}
      </AnimatePresence>
    </div>
  );
}
export default FormularioDoBotao;
