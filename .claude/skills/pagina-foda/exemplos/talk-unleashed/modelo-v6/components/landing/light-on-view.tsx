"use client";

import { useEffect } from "react";

/** Acende o card que passa pela faixa do meio da tela (o "hover" do celular). */
export function LightOnView() {
  useEffect(() => {
    const cards = document.querySelectorAll<HTMLElement>(".glow-card");
    const io = new IntersectionObserver(
      (entries) => entries.forEach((e) => (e.target as HTMLElement).setAttribute("data-lit", String(e.isIntersecting))),
      { rootMargin: "-38% 0px -38% 0px" },
    );
    cards.forEach((c) => io.observe(c));
    return () => io.disconnect();
  }, []);
  return null;
}
