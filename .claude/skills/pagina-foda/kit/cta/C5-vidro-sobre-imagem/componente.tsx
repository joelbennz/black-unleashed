"use client";
import * as React from "react";
import Image from "next/image";

export type VidroSobreImagemProps = {
  imagem: string;
  titulo: string;
  texto: string;
  cta: { texto: string; href: string };
  alt?: string;
  className?: string;
};

/** C5 · vidro sobre imagem. Imagem de fundo e, por cima, um cartão de vidro fosco com título, uma linha e o botão. */
export function VidroSobreImagem({ imagem, titulo, texto, cta, alt = "", className = "" }: VidroSobreImagemProps) {
  return (
    <section className={`relative isolate flex items-center justify-center overflow-hidden bg-muted px-5 py-20 sm:py-32 ${className}`}>
      <Image src={imagem} alt={alt} fill sizes="100vw" className="-z-10 object-cover" />
      <div className="mx-auto w-full max-w-xl rounded-xl border border-foreground/20 bg-background/40 p-8 text-center text-foreground shadow-2xl backdrop-blur-xl backdrop-saturate-150 sm:p-12">
        <h2 className="text-balance text-3xl font-bold leading-tight tracking-tight sm:text-4xl">{titulo}</h2>
        <p className="mt-4 text-pretty text-base text-foreground/80 sm:text-lg">{texto}</p>
        <a
          href={cta.href}
          className="mt-8 inline-flex w-full items-center justify-center rounded-lg bg-primary px-7 py-3.5 text-base font-semibold text-primary-foreground transition hover:brightness-110 focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring sm:w-auto"
        >
          {cta.texto}
        </a>
      </div>
    </section>
  );
}
export default VidroSobreImagem;
