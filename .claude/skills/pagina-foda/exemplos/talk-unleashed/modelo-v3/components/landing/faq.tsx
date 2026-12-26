"use client";

import { Accordion as AccordionPrimitive } from "@base-ui/react/accordion";


const QA: [string, string][] = [
  ["Eu não sei criar um agente.", "Você não precisa saber. Escolhe o que quer (lotar uma aula, vender direto, agendar uma call), parte de um modelo pronto e conversa com o Agente Criador. Ele pergunta o que falta e devolve o agente desenhado."],
  ["Nunca usei IA. Consigo?", "A instalação é guiada pela conversa, e o Vigia fica do seu lado o tempo todo: algo estranho, manda um print."],
  ["Vai parecer robô?", "Robô manda o mesmo texto para todo mundo. O agente escuta o que a pessoa respondeu, muda o caminho, manda o seu áudio, e tem resposta pronta para “é IA ou humano?”, “quanto custa” e “quero parar”."],
  ["E se der erro?", "Antes de ligar, o Agente Criador roda dezenas de simulações. Depois de ligado, o Vigia olha cada conversa e socorre a que travou. E você vê tudo: o Oráculo mostra até as falhas."],
  ["Eu quero responder eu mesmo.", "Toda conversa está no Kanban. Um toque e você assume."],
  ["Já uso robô de direct ou automação. Por que trocar?", "Aqui você cria o agente falando, a mesma pessoa aparece em todas as etapas, o Oráculo mostra onde está a venda e o Vigia conserta o que trava."],
  ["Substitui o meu CRM?", "Para a conversa, sim: Kanban, ficha de cada pessoa, histórico e etiquetas. Se você já tem um CRM, a Talk Unleashed IA avisa ele."],
  ["Meus dados ficam com quem?", "Com você. Tudo fica nas suas contas; a gente não guarda nenhum dado dos seus contatos."],
  ["O que acontece depois de 1 ano?", "[pendente: regra de renovação]"],
  ["Funciona no Windows? Preciso deixar o computador ligado?", "[pendente]"],
  ["E a garantia?", "Garantia do primeiro agente: se em 7 dias o seu primeiro agente não estiver no ar, ou se não for para você, devolvemos tudo."],
];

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
