import { cn } from "@/lib/utils";
import { CHECKOUT_URL } from "@/lib/config";

export function Logo({ className }: { className?: string }) {
  // Arquivo oficial exportado (nunca redigitado).
  // eslint-disable-next-line @next/next/no-img-element
  return <img src="/marca/logo-horizontal.svg" alt="Talk Unleashed" width={1588} height={619} className={className} />;
}

/** O botão de compra: o degradê quente do deck, com brilho rosa. */
export function Cta({
  children = "QUERO CRIAR O MEU PRIMEIRO AGENTE",
  className,
  href = CHECKOUT_URL,
}: {
  children?: React.ReactNode;
  className?: string;
  href?: string;
}) {
  return (
    <a
      href={href}
      className={cn(
        "group relative inline-flex min-h-15 items-center justify-center rounded-full bg-[linear-gradient(90deg,#FFAB49_0%,#FF5A3C_35%,#FF1A8C_100%)] px-6 py-4 text-center text-[15px] leading-tight font-extrabold tracking-[0.04em] text-[#14050d] sm:px-9 sm:text-base",
        "shadow-[0_12px_40px_-8px_rgba(255,26,140,0.6)] transition-[transform,box-shadow,filter] duration-200 ease-out hover:-translate-y-0.5 hover:shadow-[0_18px_50px_-8px_rgba(255,26,140,0.75)] hover:brightness-110 active:translate-y-0",
        className,
      )}
    >
      {children}
    </a>
  );
}

export function SecondaryCta({ children, href, className }: { children: React.ReactNode; href: string; className?: string }) {
  return (
    <a
      href={href}
      className={cn(
        "lit inline-flex min-h-15 items-center justify-center px-6 py-4 text-center text-[15px] leading-tight font-extrabold tracking-[0.04em] text-ink transition-[transform,filter] duration-200 hover:-translate-y-0.5 hover:brightness-125 sm:px-8 sm:text-base",
        className,
      )}
    >
      {children}
    </a>
  );
}
