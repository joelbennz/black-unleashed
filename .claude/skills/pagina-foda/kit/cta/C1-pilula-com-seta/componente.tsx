"use client";
import * as React from "react";
import { ArrowRight } from "lucide-react";

export type PilulaComSetaProps = { texto: string; href: string; className?: string };

/** C1 · pílula com seta. No hover (ou foco) a seta desliza e o fundo escurece. */
export function PilulaComSeta({ texto, href, className = "" }: PilulaComSetaProps) {
  return (
    <a
      href={href}
      className={`group inline-flex items-center gap-3 rounded-full bg-primary px-7 py-4 text-base font-semibold text-primary-foreground transition-[filter,background-color] duration-300 hover:brightness-75 focus-visible:brightness-75 focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring motion-reduce:transition-none ${className}`}
    >
      {texto}
      <ArrowRight aria-hidden className="size-5 transition-transform duration-300 group-hover:translate-x-1.5 group-focus-visible:translate-x-1.5 motion-reduce:transition-none" />
    </a>
  );
}
export default PilulaComSeta;
