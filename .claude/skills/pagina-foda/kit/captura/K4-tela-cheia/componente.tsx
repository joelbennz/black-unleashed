"use client";
import * as React from "react";
import Image from "next/image";
import { CheckCircle2, Check, Loader2 } from "lucide-react";

export type CampoTelaCheia = {
  nome: string;
  rotulo: string;
  tipo?: "text" | "email" | "tel";
  placeholder?: string;
  autoComplete?: string;
};
export type TelaCheiaProps = {
  /** imagem do lado do argumento (ocupa o fundo da coluna). */
  imagem: string;
  alt?: string;
  titulo: string;
  texto?: string;
  /** provas/argumentos curtos com ✓. */
  argumentos?: string[];
  tituloFormulario?: string;
  campos: CampoTelaCheia[];
  textoBotao?: string;
  onSubmit?: (valores: Record<string, string>) => void | Promise<void>;
  mensagemSucesso?: string;
  className?: string;
};

/** K4 · tela cheia. Duas colunas: imagem + argumento à esquerda, formulário à direita. No celular o formulário vem primeiro. */
export function TelaCheia({
  imagem, alt = "", titulo, texto, argumentos, tituloFormulario, campos, textoBotao = "Enviar", onSubmit, mensagemSucesso = "Recebemos seus dados.", className = "",
}: TelaCheiaProps) {
  const id = React.useId();
  const [erros, setErros] = React.useState<Record<string, string>>({});
  const [estado, setEstado] = React.useState<"parado" | "enviando" | "ok">("parado");
  const [erroEnvio, setErroEnvio] = React.useState("");

  const enviar = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    const fd = new FormData(e.currentTarget);
    const v = Object.fromEntries(campos.map((c) => [c.nome, String(fd.get(c.nome) ?? "").trim()]));
    const novos: Record<string, string> = {};
    for (const c of campos) {
      if (!v[c.nome]) novos[c.nome] = "Preencha este campo.";
      else if (c.tipo === "email" && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v[c.nome])) novos[c.nome] = "Digite um e-mail válido.";
      else if (c.tipo === "tel" && v[c.nome].replace(/\D/g, "").length < 10) novos[c.nome] = "Digite o telefone com DDD.";
    }
    setErros(novos);
    setErroEnvio("");
    const primeiro = campos.find((c) => novos[c.nome]);
    if (primeiro) { document.getElementById(`${id}-${primeiro.nome}`)?.focus(); return; }
    setEstado("enviando");
    try { await onSubmit?.(v); setEstado("ok"); } catch { setEstado("parado"); setErroEnvio("Não foi possível enviar. Tente de novo."); }
  };

  return (
    <section className={`grid min-h-screen w-full grid-cols-1 bg-background text-foreground lg:grid-cols-2 ${className}`}>
      <div className="relative order-2 flex min-h-[28rem] items-end overflow-hidden lg:order-1">
        <Image src={imagem} alt={alt} fill sizes="(min-width: 1024px) 50vw, 100vw" className="object-cover" priority />
        <div aria-hidden className="absolute inset-0 bg-gradient-to-t from-background via-background/70 to-transparent" />
        <div className="relative w-full p-6 pb-10 sm:p-10 lg:p-14">
          <h2 className="text-balance text-3xl font-bold tracking-tight sm:text-4xl">{titulo}</h2>
          {texto && <p className="mt-3 max-w-md text-pretty text-lg text-muted-foreground">{texto}</p>}
          {argumentos && argumentos.length > 0 && (
            <ul className="m-0 mt-6 flex list-none flex-col gap-3 p-0">
              {argumentos.map((a, i) => (
                <li key={i} className="flex items-start gap-3">
                  <span aria-hidden className="mt-0.5 flex size-6 shrink-0 items-center justify-center rounded-full bg-accent text-accent-foreground"><Check className="size-4" /></span>
                  <span>{a}</span>
                </li>
              ))}
            </ul>
          )}
        </div>
      </div>

      <div className="order-1 flex items-center justify-center px-4 py-12 sm:px-8 lg:order-2 lg:px-14">
        <div className="w-full max-w-md">
          {estado === "ok" ? (
            <div role="status" className="flex flex-col items-center gap-3 text-center">
              <CheckCircle2 aria-hidden className="size-14 text-accent" />
              <p className="text-pretty text-xl font-semibold">{mensagemSucesso}</p>
            </div>
          ) : (
            <form onSubmit={enviar} noValidate className="flex flex-col gap-4">
              {tituloFormulario && <h2 className="text-2xl font-bold tracking-tight">{tituloFormulario}</h2>}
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
                      required
                      aria-invalid={!!err}
                      aria-describedby={err ? `${fid}-e` : undefined}
                      disabled={estado === "enviando"}
                      className={`h-12 rounded-md border bg-card px-3 text-base text-foreground placeholder:text-muted-foreground focus-visible:outline-2 focus-visible:outline-offset-1 focus-visible:outline-ring ${err ? "border-primary ring-2 ring-primary/40" : "border-border"}`}
                    />
                    {err && <p id={`${fid}-e`} role="alert" className="text-sm font-medium text-primary">{err}</p>}
                  </div>
                );
              })}
              {erroEnvio && <p role="alert" className="text-sm font-medium text-primary">{erroEnvio}</p>}
              <button type="submit" disabled={estado === "enviando"} className="mt-1 inline-flex h-12 items-center justify-center gap-2 rounded-md bg-primary px-6 text-base font-semibold text-primary-foreground hover:brightness-110 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-ring disabled:opacity-80">
                {estado === "enviando" && <Loader2 aria-hidden className="size-5 animate-spin motion-reduce:animate-none" />}
                {estado === "enviando" ? "Enviando..." : textoBotao}
              </button>
            </form>
          )}
        </div>
      </div>
    </section>
  );
}
export default TelaCheia;
