"use client";
import * as React from "react";
import Image from "next/image";
import { Play } from "lucide-react";

export type VideoEFraseProps = {
  /** Endereço do vídeo do depoimento. */
  video: string;
  /** Imagem de capa (obrigatória). */
  poster: string;
  posterAlt?: string;
  /** Frase principal, em destaque. */
  frase: string;
  nome: string;
  papel?: string;
  /** Nome acessível do botão de tocar. Padrão "Assistir ao depoimento". */
  rotuloTocar?: string;
  className?: string;
};

/** D6 · vídeo e frase. O vídeo só carrega e toca ao clicar (com som); a frase fica em destaque do outro lado. */
export function VideoEFrase({ video, poster, posterAlt = "", frase, nome, papel, rotuloTocar = "Assistir ao depoimento", className = "" }: VideoEFraseProps) {
  const ref = React.useRef<HTMLVideoElement>(null);
  const [iniciado, setIniciado] = React.useState(false);

  const tocar = () => {
    const v = ref.current;
    if (!v) return;
    setIniciado(true);
    v.muted = false;
    v.controls = true;
    v.play().catch(() => {});
  };

  return (
    <section className={`mx-auto grid w-full max-w-6xl items-center gap-8 px-4 md:grid-cols-[1.2fr_1fr] md:gap-14 ${className}`}>
      <div className="relative aspect-video w-full overflow-hidden rounded-xl border border-border bg-muted">
        <video
          ref={ref}
          src={video}
          poster={poster}
          muted
          playsInline
          preload="none"
          className="absolute inset-0 size-full object-cover"
          onEnded={() => { setIniciado(false); if (ref.current) ref.current.controls = false; }}
        />
        {!iniciado ? (
          <>
            <Image src={poster} alt={posterAlt} fill sizes="(min-width: 768px) 60vw, 100vw" className="object-cover" />
            <button
              type="button"
              onClick={tocar}
              aria-label={rotuloTocar}
              className="group absolute inset-0 flex items-center justify-center bg-background/20 transition-colors hover:bg-background/10 focus-visible:outline-2 focus-visible:-outline-offset-4 focus-visible:outline-ring"
            >
              <span className="flex size-20 items-center justify-center rounded-full bg-primary text-primary-foreground shadow-lg transition-transform group-hover:scale-110 group-focus-visible:scale-110 motion-reduce:transition-none">
                <Play aria-hidden className="ml-1 size-8" fill="currentColor" />
              </span>
            </button>
          </>
        ) : null}
      </div>
      <figure>
        <blockquote className="text-2xl font-semibold leading-snug md:text-4xl">
          <span aria-hidden className="mr-1 text-primary">“</span>{frase}<span aria-hidden className="ml-1 text-primary">”</span>
        </blockquote>
        <figcaption className="mt-6">
          <span className="block font-semibold">{nome}</span>
          {papel ? <span className="block text-sm text-muted-foreground">{papel}</span> : null}
        </figcaption>
      </figure>
    </section>
  );
}
export default VideoEFrase;
