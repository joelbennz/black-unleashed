import { Cta } from "./brand";
import { C, DeckIcon, G, Node } from "./deck";
import { HeroOrbit } from "./diagrams";
import { RotWords } from "./fx";
import { SHOW_HERO_BUTTON } from "@/lib/config";
import { cn } from "@/lib/utils";

export type HeroVariant = "A" | "B" | "C";

const HEADLINES: Record<HeroVariant, React.ReactNode> = {
  A: (
    <>
      Você fala por <G>2&nbsp;minutos.</G>
      <br />O seu agente de vendas conversa com cada pessoa do seu Instagram e WhatsApp, o ano inteiro.
    </>
  ),
  B: (
    <>
      Assista eu criar um agente de vendas de IA com <G>um áudio de 2&nbsp;minutos</G>. Depois, crie o seu.
    </>
  ),
  C: (
    <>
      Assista eu criar, com <G>um áudio de menos de 2&nbsp;minutos</G>, um agente de vendas de IA que conversa no seu Instagram, no
      seu WhatsApp e até com quem nunca ouviu falar de você.
    </>
  ),
};

const SUBS: Record<HeroVariant, string> = {
  A: "✅ Mesmo que você nunca tenha usado IA, não saiba programar e não queira depender de técnico.",
  B: "Ele conversa com cada pessoa do seu Instagram e WhatsApp, responde na hora e leva até a compra. Mesmo que você nunca tenha usado IA.",
  C: "✅ Mesmo que você nunca tenha usado IA, não saiba programar e não queira depender de técnico.",
};

export function Sub({ text, className }: { text: string; className?: string }) {
  // O ✅ da copy vira só alinhamento: a sub fica centrada como a headline.
  const clean = text.startsWith("✅ ") ? text.slice(2) : text;
  return <p className={cn("relative z-10 mx-auto max-w-[40rem] text-center text-lg leading-relaxed text-ink-2 sm:text-xl", className)}>{clean}</p>;
}

export function Seals({ items, className }: { items: string[]; className?: string }) {
  return (
    <p className={cn("relative z-10 flex flex-wrap items-center justify-center gap-x-2 gap-y-1 text-sm text-dim", className)}>
      <DeckIcon name="lock" color={C.rose} className="size-4" />
      {items.map((s, i) => (
        <span key={s}>
          {s}
          {i < items.length - 1 && <span aria-hidden className="ml-2 text-faint">·</span>}
        </span>
      ))}
    </p>
  );
}

function Vsl() {
  return (
    <div className="relative isolate mx-auto w-full max-w-[340px] sm:max-w-[720px]">
      <HeroOrbit className="pointer-events-none absolute top-1/2 left-1/2 -z-10 w-[200%] max-w-none -translate-x-1/2 -translate-y-1/2 opacity-60 sm:w-[118%] sm:opacity-55" />
      <div className="lit relative aspect-[9/14] overflow-hidden p-2 sm:aspect-video" style={{ ["--lit" as string]: "#FF1A8C" }}>
        <div className="flex size-full flex-col items-center justify-center gap-5 rounded-[20px] bg-[radial-gradient(circle_at_50%_45%,#2a1230_0%,#0b0c12_70%)] text-center">
          <Node icon="play" color={C.white} size={84} ring ripple />
          <span className="text-sm font-bold tracking-[0.1em] text-dim">[VSL] · vertical no celular</span>
        </div>
      </div>
    </div>
  );
}

export function Hero({ variant = "A" }: { variant?: HeroVariant }) {
  return (
    <header className="relative overflow-hidden bg-[#050508]">
      <div aria-hidden className="pointer-events-none absolute inset-0 overflow-hidden">
        <span className="aurora -top-32 -left-40 size-[36rem] !opacity-30" style={{ background: "#FF1A8C" }} />
        <span className="aurora top-24 -right-40 size-[32rem] !opacity-30" style={{ background: "#8E3BD8", animationDelay: "-6s" }} />
        <span className="aurora -bottom-56 left-1/3 size-[28rem] !opacity-20" style={{ background: "#FF5A3C", animationDelay: "-11s" }} />
              </div>
      <div className="mx-auto max-w-[1200px] px-4 sm:px-6 lg:px-10">
        <div className="relative z-10 flex flex-col items-center gap-5 pt-24 pb-12 text-center sm:gap-6 sm:pt-32 sm:pb-16">
          <p className="glass flex items-center gap-2.5 rounded-full !border-orange/40 px-4 py-2 text-[12px] font-extrabold tracking-[0.16em] text-orange sm:text-[13px]">
            <DeckIcon name="volume" color={C.orange} className="size-5" />
            ASSISTA COM O SOM LIGADO
          </p>
          <h1
            className={cn(
              "relative z-10 max-w-[60rem] font-extrabold tracking-[-0.035em]",
              variant === "C"
                ? "text-[1.95rem] leading-[1.08] sm:text-[2.9rem] lg:text-[3.4rem]"
                : "text-[2.25rem] leading-[1.04] sm:text-[3.2rem] lg:text-[4rem]",
            )}
          >
            {HEADLINES[variant]}
          </h1>
          {variant !== "B" && <Sub text={SUBS[variant]} />}

          <p className="glass relative z-10 flex items-center gap-2.5 rounded-full px-5 py-2.5 text-[15px] font-bold text-ink-2 sm:text-base">
            <span aria-hidden className="size-2 animate-pulse rounded-full bg-mint" />
            Conversando agora no seu <RotWords words={["Instagram", "WhatsApp", "direct", "story"]} className="font-extrabold" />
          </p>

          <div className="relative w-full py-12 sm:py-20">
            <Vsl />
          </div>
          {variant === "B" && <Sub text={SUBS.B} className="-mt-4" />}

          {SHOW_HERO_BUTTON && <Cta className="shine z-10 w-full sm:w-auto" />}
          <Seals items={["Pagamento seguro", "Acesso imediato", "Garantia do primeiro agente"]} />
        </div>
      </div>
    </header>
  );
}
