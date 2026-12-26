# Medição (UTM, pixel, API de Conversões, WhatsApp)

> Entra quando a página tem **anúncio, checkout ou WhatsApp**. Sem isso, pule.
>
> A página bonita que não mede faz a venda sumir no relatório: a venda existe, só não é enxergada. Consertar o repasse de origem, num caso real, fez a venda atribuída ao anúncio ficar várias vezes maior de uma semana para a outra.

## As regras

1. **UTM em todo link que o dono controla** (anúncio, bio, e-mail, QR code). Porta sem UTM vira "orgânico" e mistura tudo. Antes de propor, confira se a campanha comporta: formulário nativo e anúncio direto para WhatsApp não têm URL para marcar.
2. **A página guarda a origem por 30 dias** (`utm_*`, `fbclid`, `gclid`) e repassa ao checkout **em todos os botões**. A plataforma de pagamento costuma guardar só enquanto a aba está aberta; quem volta no dia seguinte chega "sem origem".
3. **Link genérico no último passo apaga a origem.** Se o atendimento manda sempre o mesmo link de compra, tudo chega com a mesma marcação. O link do último passo carrega a origem de quem chegou.
4. **Aviso de cookies: pergunte uma vez.** Na configuração, pergunte ao dono se ele quer o aviso de cookies e siga a resposta, que fica na ficha da marca (`CLAUDE.md` da marca); se a ficha já tem a resposta, use-a e não pergunte de novo. Sem o aviso, o pixel carrega direto: no esboço abaixo, trate o consentimento como já dado. Com o aviso, o pixel só carrega depois do aceite e a amostra cai (algo como 1 em 3 aceita, vindo das redes): leia os números sabendo disso.
5. **Mesmo `event_id` no pixel e no envio pelo servidor (API de Conversões).** Sem isso, a plataforma conta a mesma ação duas vezes.
6. **Evento certo no momento certo:**
   | Evento | Quando |
   |---|---|
   | `PageView` | Ao carregar o pixel (depois do aceite, se o dono quis o aviso de cookies) |
   | `ViewContent` | **No segundo do preço** na VSL, ou quando a seção de oferta entra na tela na página longa. Nunca no carregamento |
   | `InitiateCheckout` | Clique em botão que leva ao checkout |
   | `Contact` | Clique no WhatsApp |
   | `Lead` | Na página de obrigado, depois do envio do formulário |
   | `Purchase` | Pelo servidor, a partir do webhook da plataforma de pagamento. Não pela página |
7. **WhatsApp com a página na mensagem:** `... (Página: lp-principal)`. O atendimento conta quantos contatos vieram do site sem ferramenta nenhuma.
8. **Verificação de domínio da Meta:** a meta tag vai no `<head>` (no Next, em `metadata.verification.other`).
9. **Envio pelo servidor quebra calado.** Token expira e as compras deixam de ser enviadas sem erro na tela. Avise o dono para monitorar a taxa de falha.
10. **Parâmetro de anúncio não substituído** (`{{ad.name}}` literal) faz a venda nascer sem origem. Confira os parâmetros de URL de cada anúncio novo.
11. **Confira que o dado chega:** abra o gerenciador de eventos e o analytics em tempo real e veja o evento aparecer. ID de propriedade errado passa semanas sem ninguém ver.
12. **Filtre a equipe e o endereço de preview** na leitura (revisão gera muita sessão falsa).

Chave, token e ID secreto **nunca no chat nem no código**. ID do pixel é público e pode ir no `lib/config.ts`. O token da API de Conversões vai como variável de ambiente no painel do Cloudflare (Pages › projeto › Settings › Environment variables), e quem cola é o dono.

## Esboço para o modelo Next (ponto de partida, não testado)

> **Ponto de partida.** Portado da lógica de um modelo HTML de terceiros e adaptado para o modelo v6 (Next.js App Router, export estático no Cloudflare Pages). Revise, rode `npm run build` e confira no navegador antes de usar. Ajuste nomes ao projeto.

### 1. Configuração (`lib/config.ts`, acrescentar)

```ts
// Medição. ID do pixel é público; token da API de Conversões NÃO vai aqui.
export const MEDICAO = {
  CHECKOUT_URL: "",              // vazio: os botões levam a #oferta
  WHATSAPP: "",                  // só números, com DDI e DDD
  WHATSAPP_MSG: "Olá, vim pela página e quero saber mais.",
  MARCA_PAGINA: "lp-principal",  // vai na mensagem do WhatsApp e nos eventos
  PIXEL_META: "",                // carrega só depois do aceite
  REPASSAR: ["utm_source", "utm_medium", "utm_campaign", "utm_content", "utm_term", "fbclid", "gclid"],
  DIAS_ORIGEM: 30,
  ENDPOINT_CAPI: "",             // ex.: "/api/evento" (Pages Function). Vazio: só o pixel
} as const;
```

### 2. Hook e provedor (`components/landing/medicao.tsx`)

```tsx
"use client";
import { createContext, useCallback, useContext, useEffect, useMemo, useState } from "react";
import { MEDICAO } from "@/lib/config";

type Origem = Record<string, string>;
type Ctx = {
  origem: Origem | null;
  eventId: string;
  rastreia: (evento: string, extra?: Record<string, unknown>) => void;
  linkCheckout: () => string;
  linkWhatsapp: (msg?: string) => string;
  aceitarCookies: () => void;
  consentiu: boolean;
};

const MedicaoCtx = createContext<Ctx | null>(null);
const ler = <T,>(k: string): T | null => { try { return JSON.parse(localStorage.getItem(k) || "null"); } catch { return null; } };
const gravar = (k: string, v: unknown) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} };

declare global { interface Window { fbq?: (...a: unknown[]) => void; _fbq?: unknown; dataLayer?: unknown[] } }

function carregaPixel(id: string, eventId: string) {
  if (!id || window.fbq) return;
  /* snippet oficial da Meta, reduzido */
  const n: any = (window.fbq = function (...args: unknown[]) { n.callMethod ? n.callMethod(...args) : n.queue.push(args); });
  if (!window._fbq) window._fbq = n;
  n.push = n; n.loaded = true; n.version = "2.0"; n.queue = [];
  const s = document.createElement("script"); s.async = true; s.src = "https://connect.facebook.net/en_US/fbevents.js";
  document.head.appendChild(s);
  window.fbq("init", id);
  window.fbq("track", "PageView", {}, { eventID: eventId + "-pv" });
}

export function MedicaoProvider({ children }: { children: React.ReactNode }) {
  const [origem, setOrigem] = useState<Origem | null>(null);
  const [eventId, setEventId] = useState("");
  const [consentiu, setConsentiu] = useState(false);

  useEffect(() => {
    // 1. origem: guarda a nova, ou recupera a guardada se ainda vale
    const p = new URLSearchParams(location.search);
    const nova: Origem = {};
    MEDICAO.REPASSAR.forEach((k) => { const v = p.get(k); if (v) nova[k] = v; });
    let o = ler<{ dados: Origem; em: number }>("origem_visita");
    if (Object.keys(nova).length) { o = { dados: nova, em: Date.now() }; gravar("origem_visita", o); }
    if (o && Date.now() - o.em > MEDICAO.DIAS_ORIGEM * 864e5) o = null;
    setOrigem(o?.dados ?? null);

    // 2. event_id da sessão: o mesmo vai ao pixel e ao servidor
    let id = ""; try { id = sessionStorage.getItem("event_id") || ""; } catch {}
    if (!id) { id = "ev-" + Date.now().toString(36) + "-" + Math.random().toString(36).slice(2, 8); try { sessionStorage.setItem("event_id", id); } catch {} }
    setEventId(id);

    // 3. pixel só com consentimento já dado
    if (ler<string>("consentimento") === "aceito") { setConsentiu(true); carregaPixel(MEDICAO.PIXEL_META, id); }
  }, []);

  const rastreia = useCallback((evento: string, extra: Record<string, unknown> = {}) => {
    const dados = { event_id: eventId, pagina: MEDICAO.MARCA_PAGINA, ...(origem ?? {}), ...extra };
    (window.dataLayer = window.dataLayer || []).push({ event: evento, ...dados });
    window.fbq?.("track", evento, extra, { eventID: eventId });
    if (MEDICAO.ENDPOINT_CAPI && consentiu) {
      navigator.sendBeacon?.(MEDICAO.ENDPOINT_CAPI, JSON.stringify({ evento, url: location.href, ...dados }));
    }
  }, [eventId, origem, consentiu]);

  const linkCheckout = useCallback(() => {
    if (!MEDICAO.CHECKOUT_URL) return "#oferta";
    const u = new URL(MEDICAO.CHECKOUT_URL);
    Object.entries(origem ?? {}).forEach(([k, v]) => u.searchParams.set(k, v));
    return u.toString();
  }, [origem]);

  const linkWhatsapp = useCallback((msg: string = MEDICAO.WHATSAPP_MSG) => {
    if (!MEDICAO.WHATSAPP) return "#fecho";
    return `https://wa.me/${MEDICAO.WHATSAPP}?text=${encodeURIComponent(`${msg} (Página: ${MEDICAO.MARCA_PAGINA})`)}`;
  }, []);

  const aceitarCookies = useCallback(() => {
    gravar("consentimento", "aceito"); setConsentiu(true); carregaPixel(MEDICAO.PIXEL_META, eventId);
  }, [eventId]);

  const valor = useMemo(() => ({ origem, eventId, rastreia, linkCheckout, linkWhatsapp, aceitarCookies, consentiu }),
    [origem, eventId, rastreia, linkCheckout, linkWhatsapp, aceitarCookies, consentiu]);
  return <MedicaoCtx.Provider value={valor}>{children}</MedicaoCtx.Provider>;
}

export const useMedicao = () => {
  const c = useContext(MedicaoCtx);
  if (!c) throw new Error("useMedicao fora do MedicaoProvider");
  return c;
};

/** Botão de compra com origem repassada e InitiateCheckout. */
export function LinkCheckout({ posicao, ...props }: React.AnchorHTMLAttributes<HTMLAnchorElement> & { posicao: string }) {
  const { linkCheckout, rastreia } = useMedicao();
  const href = linkCheckout();
  return <a {...props} href={href} onClick={() => rastreia(href.startsWith("http") ? "InitiateCheckout" : "clique_cta", { posicao })} />;
}

/** Dispara ViewContent uma vez quando a oferta entra na tela (página longa). */
export function useViewContentAoVer(ref: React.RefObject<Element | null>) {
  const { rastreia, eventId } = useMedicao();
  useEffect(() => {
    if (!ref.current || !eventId) return;
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { rastreia("ViewContent"); io.disconnect(); } }, { threshold: 0.4 });
    io.observe(ref.current);
    return () => io.disconnect();
  }, [ref, eventId, rastreia]);
}
```

Como encaixar no modelo v6:
- Envolva o `{children}` do `app/layout.tsx` em `<MedicaoProvider>`.
- No `Cta` de `components/landing/brand.tsx`, troque o `<a href={CHECKOUT_URL}>` por `<LinkCheckout posicao="...">`, mantendo as classes. Cada botão recebe uma `posicao` (hero, preco, faq, fecho, barra).
- Na VSL, chame `rastreia("ViewContent")` no callback do player no segundo do preço (o mesmo que revela o botão). Na página longa, use `useViewContentAoVer` na seção de oferta.
- Se o dono quis o aviso de cookies, o banner chama `aceitarCookies()`. Use um componente do shadcn restilizado no visual da página, com link para a política de privacidade.
- Hidratação: o `href` do botão muda depois de montar (o HTML estático sai com `#oferta`). Isso é esperado; o robô vê o destino padrão.

### 3. Envio pelo servidor (Cloudflare Pages Function, esboço)

Com export estático não há rota de API do Next. Crie `functions/api/evento.ts` na raiz da pasta da página, onde está o projeto Next (o Cloudflare Pages publica junto):

```ts
// Esboço. Token em env (painel do Cloudflare), nunca no código.
export const onRequestPost: PagesFunction<{ META_PIXEL_ID: string; META_CAPI_TOKEN: string }> = async ({ request, env }) => {
  const b = await request.json<any>();
  const evento = {
    event_name: b.evento,
    event_time: Math.floor(Date.now() / 1000),
    event_id: b.event_id,                       // o MESMO do pixel: deduplica
    action_source: "website",
    event_source_url: b.url,
    user_data: {
      client_ip_address: request.headers.get("CF-Connecting-IP"),
      client_user_agent: request.headers.get("User-Agent"),
      fbc: b.fbclid ? `fb.1.${Date.now()}.${b.fbclid}` : undefined,
    },
    custom_data: { pagina: b.pagina, utm_campaign: b.utm_campaign },
  };
  const r = await fetch(`https://graph.facebook.com/v21.0/${env.META_PIXEL_ID}/events?access_token=${env.META_CAPI_TOKEN}`, {
    method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ data: [evento] }),
  });
  return new Response(null, { status: r.ok ? 204 : 502 });
};
```

Confira a versão atual da Graph API e os campos exigidos na documentação da Meta antes de ligar. `Purchase` vem do webhook da plataforma de pagamento, não daqui.

## Portão antes de mandar tráfego

- [ ] Um clique de teste com `?utm_source=teste` chegou ao checkout com a UTM (e continua chegando depois de fechar e abrir a aba).
- [ ] O link do WhatsApp abre com `(Página: ...)` na mensagem.
- [ ] Se o dono quis o aviso de cookies: sem aceite, nenhuma requisição para `connect.facebook.net` (confira na aba Rede do DevTools).
- [ ] Com aceite, `PageView` aparece no gerenciador de eventos; `ViewContent` só no momento certo.
- [ ] Pixel e servidor chegam com o **mesmo** `event_id` (o gerenciador mostra "deduplicado").
