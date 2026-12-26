"use client";
import * as React from "react";
import { ArrowUpRight, Mail, MessageCircle } from "lucide-react";

export type VamosConversarProps = {
  titulo: string;
  email: string;
  /** número com DDI e DDD, só dígitos ou formatado (ex.: 5511999999999) */
  whatsapp: string;
  /** mensagem inicial do WhatsApp (opcional) */
  mensagem?: string;
  textoWhatsapp?: string;
  className?: string;
};

/** C4 · vamos conversar. Duas colunas: frase grande à esquerda; e-mail e botão de WhatsApp à direita. */
export function VamosConversar({ titulo, email, whatsapp, mensagem, textoWhatsapp = "Chamar no WhatsApp", className = "" }: VamosConversarProps) {
  const numero = whatsapp.replace(/\D/g, "");
  const link = `https://wa.me/${numero}${mensagem ? `?text=${encodeURIComponent(mensagem)}` : ""}`;
  return (
    <section className={`bg-background px-5 py-16 text-foreground sm:py-24 ${className}`}>
      <div className="mx-auto grid max-w-6xl items-center gap-10 rounded-xl border border-border bg-card p-8 sm:p-12 lg:grid-cols-[1.3fr_1fr] lg:gap-16">
        <h2 className="text-balance text-[clamp(2.25rem,6vw,4.5rem)] font-bold leading-[1.02] tracking-tight">{titulo}</h2>
        <div className="flex flex-col gap-4">
          <a
            href={`mailto:${email}`}
            className="group flex items-center justify-between gap-3 rounded-lg border border-border px-5 py-4 transition hover:bg-muted focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring"
          >
            <span className="flex min-w-0 items-center gap-3">
              <Mail aria-hidden className="size-5 shrink-0 text-muted-foreground" />
              <span className="min-w-0 break-words text-base font-medium sm:text-lg">{email}</span>
            </span>
            <ArrowUpRight aria-hidden className="size-5 shrink-0 text-muted-foreground transition-transform group-hover:-translate-y-0.5 group-hover:translate-x-0.5 group-focus-visible:-translate-y-0.5 group-focus-visible:translate-x-0.5 motion-reduce:transition-none" />
          </a>
          <a
            href={link}
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex items-center justify-center gap-3 rounded-lg bg-primary px-6 py-4 text-base font-semibold text-primary-foreground transition hover:brightness-110 focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring"
          >
            <MessageCircle aria-hidden className="size-5" />
            {textoWhatsapp}
          </a>
        </div>
      </div>
    </section>
  );
}
export default VamosConversar;
