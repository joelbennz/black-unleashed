import { C, DeckIcon, type DeckIconName } from "./deck";

const ITEMS: [string, DeckIconName, string][] = [
  ["Instagram", "instagram", C.rose],
  ["WhatsApp", "whatsapp", C.green],
  ["Compra que travou", "cart", C.blue],
  ["Quem não te conhece", "search", C.lilac],
  ["Clientes", "people", C.orange],
  ["Você fala", "mic", C.orange],
  ["O agente nasce", "robot", C.pink],
];

/** Faixa que corre entre o topo e a primeira dobra. */
export function Marquee() {
  const row = ITEMS.map(([t, ic, c]) => (
    <span key={t} className="flex items-center gap-3 px-6 text-[15px] font-semibold whitespace-nowrap text-ink-2 sm:text-base">
      <DeckIcon name={ic} color={c} className="size-5" />
      {t}
      <span aria-hidden className="ml-6 size-1.5 rounded-full bg-pink" />
    </span>
  ));
  return (
    <div aria-hidden className="relative z-10 overflow-hidden border-y border-white/10 bg-[#050508] py-4">
      <div className="marquee">
        {row}
        {row}
      </div>
    </div>
  );
}
