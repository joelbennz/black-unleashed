import { QA } from "@/lib/faq-data";
import { SITE, SITE_URL } from "@/lib/site";

/** Dados estruturados para o Google e para buscadores de IA (schema.org). */
export function JsonLd() {
  const faqs = QA.filter(([, a]) => !a.startsWith("[pendente"));
  const graph = {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "Organization",
        "@id": `${SITE_URL}/#org`,
        name: SITE.brand,
        url: SITE_URL,
        logo: `${SITE_URL}/marca/icone.svg`,
      },
      {
        "@type": "Person",
        "@id": `${SITE_URL}/#jp`,
        name: SITE.founder,
        jobTitle: "Criador da Talk Unleashed IA",
        description: "Trabalha com vendas há 15 anos; as operações que montou venderam [RESULTADO DO DONO] pelo WhatsApp em pouco mais de um ano.",
        worksFor: { "@id": `${SITE_URL}/#org` },
        image: `${SITE_URL}/fotos/sua-foto.webp`,
      },
      {
        "@type": "SoftwareApplication",
        "@id": `${SITE_URL}/#app`,
        name: SITE.name,
        applicationCategory: "BusinessApplication",
        operatingSystem: "Web, macOS, Windows (roda dentro do Claude)",
        description: SITE.description,
        url: SITE_URL,
        image: `${SITE_URL}/og.png`,
        publisher: { "@id": `${SITE_URL}/#org` },
        featureList: [
          "Agente Criador: você manda um áudio e ele desenha, testa e coloca o agente no ar",
          "Vigia: olha cada conversa, socorre a que travou e conserta a instrução",
          "Oráculo: cruza conversas, Instagram, contatos e compras e mostra onde está a venda",
          "Agentes para Instagram e WhatsApp (Web ou API oficial)",
          "Kanban por agente, caixa de entrada, Matriz e base de pessoas",
          "Áudios do dono entrando no momento certo da conversa",
        ],
        offers: {
          "@type": "Offer",
          price: SITE.price,
          priceCurrency: "BRL",
          availability: "https://schema.org/InStock",
          description: "Licença de 1 ano. 12x de R$ 49,70 ou R$ 497 à vista. Garantia do primeiro agente: 7 dias.",
          url: `${SITE_URL}/#oferta`,
        },
      },
      {
        "@type": "FAQPage",
        "@id": `${SITE_URL}/#faq`,
        mainEntity: faqs.map(([q, a]) => ({ "@type": "Question", name: q, acceptedAnswer: { "@type": "Answer", text: a } })),
      },
      {
        "@type": "WebPage",
        "@id": `${SITE_URL}/#page`,
        url: SITE_URL,
        name: SITE.title,
        description: SITE.description,
        inLanguage: "pt-BR",
        about: { "@id": `${SITE_URL}/#app` },
        author: { "@id": `${SITE_URL}/#jp` },
      },
    ],
  };
  return <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(graph) }} />;
}
