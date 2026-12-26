"use client";

import { QA } from "@/lib/faq-data";

import { Accordion as AccordionPrimitive } from "@base-ui/react/accordion";



export function Faq() {
  return (
    <AccordionPrimitive.Root className="flex flex-col gap-3">
      {QA.map(([q, a]) => (
        <AccordionPrimitive.Item key={q} className="rounded-[22px] border border-line bg-panel/80 px-5 transition-colors data-[open]:border-pink/60 data-[open]:bg-panel-2 sm:px-6">
          <AccordionPrimitive.Header>
            <AccordionPrimitive.Trigger className="group flex w-full cursor-pointer items-start justify-between gap-6 py-5 text-left text-lg font-extrabold transition-colors hover:text-white sm:text-xl">
              {q}
              <span className="mt-0.5 grid size-8 shrink-0 place-items-center rounded-full border border-line-2 text-ink-2 transition-[transform,background-color,color] duration-300 ease-out group-hover:border-ink group-data-[panel-open]:rotate-45 group-data-[panel-open]:border-pink group-data-[panel-open]:bg-pink group-data-[panel-open]:text-white">
                <svg viewBox="0 0 24 24" aria-hidden className="size-4" fill="none" stroke="currentColor" strokeWidth="2.6" strokeLinecap="round"><path d="M12 5v14M5 12h14" /></svg>
              </span>
            </AccordionPrimitive.Trigger>
          </AccordionPrimitive.Header>
          <AccordionPrimitive.Panel keepMounted className="h-[var(--accordion-panel-height)] overflow-hidden transition-[height] duration-300 ease-out data-[ending-style]:h-0 data-[starting-style]:h-0">
            <p className="max-w-[60ch] pr-10 pb-6 text-lg leading-relaxed text-ink-2">{a}</p>
          </AccordionPrimitive.Panel>
        </AccordionPrimitive.Item>
      ))}
    </AccordionPrimitive.Root>
  );
}
