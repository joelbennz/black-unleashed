import Image from "next/image";
import { Cta, SecondaryCta } from "./brand";
import { C, DeckIcon, G, Node, Pill, type DeckIconName } from "./deck";
import { Crossroads, Hub, HowFlow, Trio, CreatorAnim, WatcherAnim, OracleAnim, FractalArt, NewsArt } from "./diagrams";
import { Seals } from "./hero";
import { NetBackground, Odometer, Scramble } from "./fx";
import { AgentSim, Calculator, CrewTabs, FitToggle, GuaranteeRing, PainCheck, PhoneChat } from "./interactive";
import { Faq } from "./faq";
import { DIRECT_WORD, INSTAGRAM_HANDLE, INSTAGRAM_URL, PAIN_VARIANT } from "@/lib/config";
import { cn } from "@/lib/utils";

/* ───────────────────────── base ───────────────────────── */

type Theme = "black" | "graph" | "plum" | "coral" | "violet" | "brand";
const COLORED: Theme[] = ["coral", "violet", "brand"];
const WAVE_FILL: Partial<Record<Theme, string>> = { coral: "#c2361f", violet: "#2f3dbd", brand: "#d9412a" };

function Wrap({ children, className }: { children: React.ReactNode; className?: string }) {
  return <div className={cn("relative z-10 mx-auto max-w-[1200px] px-4 sm:px-6 lg:px-10", className)}>{children}</div>;
}

/** Ondinha na entrada das seções coloridas. */
function WaveTop({ fill }: { fill: string }) {
  return (
    <div aria-hidden className="wave-top">
      <svg viewBox="0 0 1440 60" preserveAspectRatio="none">
        <path d="M0 60V30C180 6 360 52 540 34S900 0 1080 18s300 30 360 22V60Z" fill={fill} />
      </svg>
    </div>
  );
}

/** Luzes de fundo que o vidro desfoca. */
function Aurora({ a = "#FF1A8C", b = "#8E3BD8", c = "#FF5A3C" }: { a?: string; b?: string; c?: string }) {
  return (
    <div aria-hidden className="pointer-events-none absolute inset-0 overflow-hidden">
      <span className="aurora -top-40 -left-40 size-[34rem]" style={{ background: a }} />
      <span className="aurora top-1/3 -right-40 size-[30rem]" style={{ background: b, animationDelay: "-6s" }} />
      <span className="aurora -bottom-56 left-1/3 size-[26rem]" style={{ background: c, animationDelay: "-11s" }} />
    </div>
  );
}

function Section({
  id,
  children,
  className,
  theme = "black",
  aurora,
}: {
  id?: string;
  children: React.ReactNode;
  className?: string;
  theme?: Theme;
  aurora?: [string, string, string];
}) {
  const colored = COLORED.includes(theme);
  return (
    <section
      id={id}
      className={cn("relative overflow-x-clip py-16 sm:py-24 lg:py-28", `t-${theme}`, colored && "on-color", className)}
    >
      {colored && <WaveTop fill={WAVE_FILL[theme]!} />}
      {!colored && <span aria-hidden className="seam" />}
      <div aria-hidden className="pointer-events-none absolute inset-0 overflow-hidden">{aurora && <Aurora a={aurora[0]} b={aurora[1]} c={aurora[2]} />}</div>
      <Wrap>{children}</Wrap>
    </section>
  );
}

function H2({ children, className }: { children: React.ReactNode; className?: string }) {
  return (
    <h2 className={cn("text-[2.1rem] font-extrabold tracking-[-0.035em] [line-height:1.05] max-md:mx-auto max-md:text-center sm:text-5xl lg:text-[3.75rem]", className)}>
      {children}
    </h2>
  );
}

function Lead({ children, className }: { children: React.ReactNode; className?: string }) {
  return <p className={cn("max-w-[58ch] text-lg leading-relaxed text-ink-2 max-md:mx-auto max-md:text-center sm:text-xl", className)}>{children}</p>;
}

function Tick({ color = C.mint }: { color?: string }) {
  return <DeckIcon name="check" color={color} className="mt-[0.1em] size-[22px]" />;
}

type Img = { src: string; w: number; h: number };

/** Print do produto numa moldura acesa. No celular usa um recorte próprio, legível. */
function Shot({ src, alt, w, h, m, className, color = C.pink, fade = false }: Img & { alt: string; m?: Img; className?: string; color?: string; fade?: boolean }) {
  return (
    <figure className={cn("lit overflow-hidden p-1.5", className)} style={{ ["--lit" as string]: color }}>
      {m && (
        <Image
          src={m.src}
          alt={alt}
          width={m.w}
          height={m.h}
          sizes="100vw"
          quality={92}
          className={cn("h-auto w-full rounded-[20px] md:hidden", fade && "[mask-image:linear-gradient(90deg,#000_80%,transparent)]")}
        />
      )}
      <Image
        src={src}
        alt={alt}
        width={w}
        height={h}
        sizes="(min-width: 1024px) 1100px, 100vw"
        quality={92}
        className={cn("h-auto w-full rounded-[20px]", m && "hidden md:block")}
      />
    </figure>
  );
}

/* ───────────────────── Dobra 2 · O tamanho ───────────────────── */

const AGENTS: { title: string; text: string; emoji: string; icon: DeckIconName; color: string; angle: number }[] = [
  { title: "Instagram", icon: "instagram", color: C.rose, angle: -90, emoji: "📱", text: "Quem comentou, respondeu o story, mandou direct ou acabou de seguir recebe resposta na hora, enquanto ainda está interessado." },
  { title: "WhatsApp", icon: "whatsapp", color: C.green, angle: -18, emoji: "💬", text: "Quem clicou no anúncio, se cadastrou ou pediu informação é atendido antes de procurar outro." },
  { title: "Compra que travou", icon: "cart", color: C.blue, angle: 54, emoji: "🛒", text: "Quem tentou comprar e não conseguiu é chamado de volta, e a venda que ia se perder volta para você." },
  { title: "Quem não te conhece", icon: "search", color: C.lilac, angle: 126, emoji: "🔎", text: "Ele encontra gente com o perfil do seu cliente e puxa a conversa, e você ganha clientes novos sem pagar anúncio." },
  { title: "Clientes", icon: "people", color: C.rose, angle: 198, emoji: "🤝", text: "Boas-vindas, acompanhamento, próxima oferta e indicação, para quem já comprou comprar de novo." },
];

export function Size() {
  return (
    <Section id="tamanho" theme="black" aurora={["#FF1A8C", "#8E3BD8", "#FF5A3C"]}>
      <div className="flex flex-col items-center gap-5 text-center">
        <H2 className="text-[2.8rem] sm:text-7xl lg:text-[5.5rem]">
          Isso que você viu é <G>1%.</G>
        </H2>
        <Lead className="mx-auto">O agente do vídeo é um só. Olha o que mais nasce do mesmo jeito, com um áudio.</Lead>
      </div>

      <div className="mt-10 grid items-center gap-10 lg:mt-14 lg:grid-cols-[1.05fr_1fr] lg:gap-16">
        <Hub
          center="mic"
          satellites={AGENTS.map((a) => ({ icon: a.icon, label: a.title, color: a.color, angle: a.angle }))}
          label="Um áudio no centro e cinco agentes nascendo dele: Instagram, WhatsApp, compra que travou, quem não te conhece e clientes"
          className="mx-auto w-full max-w-[560px]"
        />
        <ul className="flex flex-col gap-3">
          {AGENTS.map((a, i) => (
            <li key={a.title} className="glass spot glow-card flex gap-4 rounded-[22px] p-4 sm:p-5" style={{ ["--c" as string]: a.color }}>
              <Node icon={a.icon} color={a.color} size={48} delay={i * 0.4} />
              <div>
                <h3 className="text-lg font-extrabold sm:text-xl">
                  <span className="sr-only">{a.emoji} </span>
                  {a.title}
                </h3>
                <p className="mt-1 leading-relaxed text-ink-2">{a.text}</p>
              </div>
            </li>
          ))}
        </ul>
      </div>

      <div className="rv mt-14">
        <AgentSim />
      </div>

      <div className="mt-14 flex flex-col items-center gap-5 text-center">
        <p className="text-xl font-extrabold sm:text-2xl">E não é só vender. Ele também:</p>
        <ul className="flex flex-wrap justify-center gap-2.5">
          {(
            [
              ["Qualifica e passa para o comercial", "trend", C.orange],
              ["Agenda reuniões, visitas e consultas", "calendar", C.rose],
              ["Dá suporte", "chat", C.blue],
              ["Faz pesquisa", "search", C.lilac],
            ] as [string, DeckIconName, string][]
          ).map(([t, ic, c]) => (
            <li key={t} className="flex items-center gap-2.5 rounded-full border border-line-2 bg-panel-2 py-2 pr-4 pl-2.5 text-[15px] font-semibold text-ink-2">
              <DeckIcon name={ic} color={c} className="size-5" />
              {t}
            </li>
          ))}
        </ul>
        <Cta className="mt-6 w-full sm:w-auto" />
      </div>
    </Section>
  );
}

/* ───────────────────── Dobra 3 · A dor ───────────────────── */

const PAIN_HEADLINES = {
  A: (
    <>
      Quanto dinheiro está <G>ficando na mesa</G> porque ninguém conversa com quem chega até você?
    </>
  ),
  B: (
    <>
      Quantas pessoas <G>levantaram a mão</G> para você essa semana, no Instagram, no WhatsApp, na sua página, e nunca ouviram nada de volta?
    </>
  ),
  C: (
    <>
      Quantas vendas você perdeu esse mês só porque <G>ninguém respondeu a tempo?</G>
    </>
  ),
};

const PAINS: { label: string; icon: DeckIconName; color: string; items: string[] }[] = [
  {
    label: "PARA COLOCAR NO AR",
    icon: "clock",
    color: C.orange,
    items: [
      "Você tem a ideia do funil pronta na cabeça e fica esperando alguém colocar no ar",
      "Cada ajuste depende de agência ou de prestador de serviço",
      "Já colocou um agente no ar e só descobriu que ele travou quando o lead reclamou",
    ],
  },
  {
    label: "NA CONVERSA",
    icon: "chat",
    color: C.rose,
    items: [
      "Você responde um por um, na mão, e quando chega a pessoa já esfriou",
      "Já testou robô de direct e viu ele mandar o mesmo texto para todo mundo",
      "Tem gente comentando, respondendo story e te seguindo, e você não conversa com quase ninguém",
    ],
  },
  {
    label: "NA VENDA",
    icon: "cart",
    color: C.blue,
    items: [
      "Tem gente esperando horas por uma resposta no seu WhatsApp, e a venda se perde no caminho",
      "Quem tentou comprar e não conseguiu, ou quem não comprou, some para sempre",
      "Você só volta a falar com o cliente no próximo lançamento",
    ],
  },
];

export function Pain() {
  return (
    <Section id="dor" theme="graph">
      <div className="flex justify-center gap-5 sm:gap-7 md:justify-start">
        <span aria-hidden className="hidden w-1.5 shrink-0 rounded-full bg-[linear-gradient(180deg,#FFAB49,#FF1A8C)] md:block" />
        <H2 className="max-w-[22ch] text-center md:text-left">{PAIN_HEADLINES[PAIN_VARIANT]}</H2>
      </div>

      <PainCheck groups={PAINS} />
      <Calculator />

      <div className="lit relative mt-14 flex flex-col items-center gap-6 overflow-hidden px-6 py-10 text-center sm:mt-20 sm:px-12 sm:py-14" style={{ ["--lit" as string]: C.pink }}>
        <div className="flex items-center gap-3">
          <Node icon="people" color={C.orange} size={56} />
          <span aria-hidden className="w-5 border-t-2 border-dashed border-line-2 min-[380px]:w-8 sm:w-12" />
          <Node icon="chat" color={C.pink} size={72} ring ripple delay={1} />
          <span aria-hidden className="w-5 border-t-2 border-dashed border-line-2 min-[380px]:w-8 sm:w-12" />
          <Node icon="person" color={C.blue} size={56} delay={2} />
        </div>
        <p className="text-[2rem] leading-[1.08] font-extrabold tracking-[-0.035em] sm:text-5xl">
          Não falta gente interessada. <G>Falta conversa.</G>
        </p>
        <p className="max-w-[36ch] text-lg leading-relaxed text-ink-2 sm:text-2xl">E o problema não é você. É o jeito que a venda foi montada.</p>
      </div>
    </Section>
  );
}

/* ───────────────────── Dobra 4 · A tese ───────────────────── */

export function Thesis() {
  return (
    <Section id="tese" theme="black" aurora={["#8E3BD8", "#4A5BE0", "#FF1A8C"]}>
      <H2 className="text-center text-[2.6rem] sm:text-6xl lg:text-[5rem]">
        Toda venda é uma <G>conversa.</G>
      </H2>
      <div className="mt-12 grid items-center gap-10 lg:mt-16 lg:grid-cols-[1.1fr_1fr] lg:gap-16">
        <div className="flex flex-col gap-6 text-lg leading-relaxed text-ink-2 sm:text-xl">
          <p>
            E toda vez que a venda ganhou escala, ela perdeu a conversa. O robô responde todo mundo com o mesmo texto. O time cresce e
            cada um escreve de um jeito. O agente vai pro ar e ninguém vê quando ele trava.
          </p>
          <p>
            E está tudo em pedaços: o robô num lugar, a automação em outro, o CRM em outro, a venda na plataforma. Ninguém enxerga a
            pessoa inteira. E entre a sua ideia e o agente no ar, sempre teve alguém no meio.
          </p>
          <p className="text-ink">
            O certo seria simples: uma conversa de verdade com cada pessoa, em cada momento. Com quem ainda não te conhece. Com quem já
            te segue. Com quem deixou o contato. Com quem já comprou. Todas falando com a mesma pessoa, sabendo o que ela já disse.
          </p>
        </div>
        <Hub
          center="person"
          flow="in"
          satellites={[
            { icon: "search", label: "quem não te conhece", color: C.lilac, angle: -135 },
            { icon: "instagram", label: "quem te segue", color: C.rose, angle: -45 },
            { icon: "mail", label: "quem deixou o contato", color: C.orange, angle: 45 },
            { icon: "cart", label: "quem já comprou", color: C.blue, angle: 135 },
          ]}
          label="Quatro conversas chegando à mesma pessoa: quem não te conhece, quem te segue, quem deixou o contato e quem já comprou"
          big
          className="mx-auto -mx-2 w-[calc(100%+1rem)] max-w-[560px] sm:mx-auto sm:w-full"
        />
      </div>

      <div className="lit mt-16 flex flex-col gap-6 p-7 sm:p-10 lg:mt-20" style={{ ["--lit" as string]: C.pink }}>
        <p className="text-3xl leading-tight font-extrabold tracking-[-0.03em] sm:text-5xl">
          Isso tem nome: <G>o Fractal de Vendas.</G>
        </p>
        <div className="grid gap-5 sm:grid-cols-2 sm:gap-10">
          <p className="text-xl leading-relaxed font-bold sm:text-2xl">Um agente para cada momento, um cérebro só, e ninguém descartado.</p>
          <p className="text-lg leading-relaxed text-ink-2">Fractal, porque cada pedaço da venda é uma conversa inteira, e todas fazem parte da mesma.</p>
        </div>
      </div>
    </Section>
  );
}

/* ───────────────────── Dobra 5 · Três pessoas ───────────────────── */

const ROLES: { n: string; title: string; text: string; icon: DeckIconName; color: string }[] = [
  {
    n: "1",
    title: "Quem desenha",
    icon: "map",
    color: C.orange,
    text: "Alguém que transforme a sua ideia num agente de verdade: que sente com você, faça as perguntas certas, desenhe o caminho, teste e implemente.",
  },
  {
    n: "2",
    title: "Quem cuida",
    icon: "shield",
    color: C.pink,
    text: "Alguém de olho em cada conversa, o tempo todo. Porque agente conversando com gente de verdade tem possibilidade infinita: alguém precisa socorrer o que trava, consertar e aprender com cada erro.",
  },
  {
    n: "3",
    title: "Quem aprende",
    icon: "brain",
    color: C.blue,
    text: "Um cérebro lendo tudo e cruzando as conversas de todos os agentes com o Instagram, os contatos e as compras. Isso é difícil até pra uma agência te entregar.",
  },
];

export function Three() {
  return (
    <Section id="tres-pessoas" theme="coral" aurora={["#FFAB49", "#FF1A8C", "#8E3BD8"]}>
      <H2 className="mx-auto max-w-[20ch] text-center">
        Para ter isso, você precisaria contratar <G>três pessoas.</G>
      </H2>
      <ol className="mt-14 grid gap-12 md:grid-cols-3 md:gap-8">
        {ROLES.map((r, i) => (
          <li key={r.n} className="flex flex-col items-center gap-5 text-center">
            <Node icon={r.icon} color={r.color} size={104} ring delay={i * 0.7} ripple={i === 1} />
            <span className="text-5xl font-extrabold tabular" style={{ color: r.color }}>
              {r.n.padStart(2, "0")}
            </span>
            <h3 className="text-2xl font-extrabold">
              <span className="sr-only">{r.n} · </span>
              {r.title}
            </h3>
            <p className="max-w-[34ch] leading-relaxed text-ink-2">{r.text}</p>
          </li>
        ))}
      </ol>
    </Section>
  );
}

/* ───────────────────── Dobra 6 · Apresentando ───────────────────── */

export function Intro() {
  return (
    <Section id="apresentando" theme="black" aurora={["#FF1A8C", "#4A5BE0", "#8E3BD8"]}>
      <div className="flex flex-col items-center gap-7 text-center">
        <span className="relative grid place-items-center">
          <span aria-hidden className="node-glow absolute -inset-16 rounded-full bg-[radial-gradient(circle,#FF1A8C66_0%,transparent_62%)]" />
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img src="/marca/logo-vertical.svg" alt="Talk Unleashed" width={140} height={160} className="relative h-32 w-auto sm:h-40" />
        </span>
        <H2 className="max-w-[24ch] text-3xl sm:text-5xl">
          A <G>Talk Unleashed IA</G> é onde o Fractal de Vendas vem pronto, com as três pessoas trabalhando pra você.
        </H2>
        <p className="max-w-[42ch] text-xl leading-relaxed font-bold text-ink-2 sm:text-2xl">
          Agentes de venda que conversam. Montados com um áudio de dois minutos. Guiados por um cérebro que enxerga tudo.
        </p>
      </div>

      <Shot
        m={{ src: "/prints/matriz-mobile.webp", w: 1037, h: 797 }}
        src="/prints/matriz-desktop.webp"
        alt="A Talk Unleashed por dentro: as pastas de agentes, o que o Oráculo viu e a Matriz de onde vêm e em que pé estão as pessoas."
        w={1902}
        h={765}
        className="mx-auto mt-12 max-w-[1100px]"
      />

      <dl className="mt-14 grid gap-4 md:grid-cols-3">
        {(
          [
            ["O que muda na sua vida", "Você deixa de esperar alguém colocar a sua ideia no ar. E ninguém mais levanta a mão no seu Instagram e WhatsApp e fica sem resposta.", "sparkle", C.orange],
            ["Como funciona", "Você fala, o agente nasce, ele conversa, e tudo fica mais inteligente a cada conversa.", "repeat", C.rose],
            ["O tamanho do esforço", "Um áudio de dois minutos por agente.", "mic", C.blue],
          ] as [string, string, DeckIconName, string][]
        ).map(([t, d, ic, c], i) => (
          <div key={t} className="glass spot tilt glow-card flex flex-col items-center gap-4 rounded-[24px] p-6 text-center sm:p-7 md:items-start md:text-left" style={{ ["--c" as string]: c }}>
            <Node icon={ic} color={c} size={52} delay={i * 0.5} />
            <dt className="text-sm font-extrabold tracking-[0.14em] uppercase" style={{ color: c }}>
              {t}
            </dt>
            <dd className={cn("leading-relaxed", i === 2 ? "text-2xl font-extrabold" : "text-lg text-ink-2")}>{d}</dd>
          </div>
        ))}
      </dl>

      <HowFlow className="mx-auto mt-14 w-full max-w-[920px]" />
    </Section>
  );
}

/* ───────────────────── Dobra 7 · O que você recebe ───────────────────── */

const CREW = [
  {
    id: "criador",
    Anim: CreatorAnim,
    icon: "map" as DeckIconName,
    color: C.orange,
    emoji: "🛠️",
    name: "O AGENTE CRIADOR",
    short: "Criador",
    tagline: "Você fala. Ele desenha, testa e coloca no ar.",
    bullets: [
      "Recebe o seu áudio e faz as perguntas que faltam, como um profissional sentado do seu lado. Você não precisa saber montar funil: só precisa saber o que quer vender.",
      "Desenha o Mapa inteiro: onde o agente começa, cada etapa da conversa e aonde ele leva a pessoa. Você enxerga o caminho todo antes de ligar.",
      "Diz onde entra cada material: o seu link e o seu áudio, no lugar exato. A pessoa recebe a coisa certa na hora certa, sem você mandar nada na mão.",
      "Roda dezenas de simulações em poucos segundos antes de ligar. O erro morre antes de chegar no seu cliente.",
      "Parte de um modelo pronto quando você não sabe por onde começar: lotar uma aula, vender direto, agendar, recuperar, receber o cliente novo. Você começa do que já funciona.",
      "Muda o agente pela conversa: você pede, ele redesenha o Mapa. Sem técnico e sem fila.",
      "Você escolhe o ritmo: responde na hora ou no ritmo de uma pessoa, do jeito que combina com o seu negócio.",
    ],
    value: "O trabalho de um implementador de agentes, que cobraria R$ 5.000 a 20.000 por agente.",
  },
  {
    id: "vigia",
    Anim: WatcherAnim,
    icon: "shield" as DeckIconName,
    color: C.pink,
    emoji: "👁️",
    name: "O VIGIA",
    short: "Vigia",
    tagline: "De olho em cada conversa, o tempo todo.",
    bullets: [
      "Olha cada conversa, a cada minuto, em todos os seus agentes. Você não precisa ficar de olho no celular.",
      "Socorre a conversa que travou antes de a pessoa ir embora. A venda não se perde por um erro que ninguém viu.",
      "Conserta a instrução para o mesmo erro não acontecer de novo. O seu agente fica melhor a cada semana.",
      "Separa o que precisa de você e deixa o resto andando. Você só entra quando vale a pena.",
      "É o seu suporte: apareceu algo estranho, manda um print. Você nunca fica sozinho.",
    ],
    value: "O trabalho de quem faz a manutenção e o suporte dos agentes, que cobraria R$ 2.500 a 5.000 por mês.",
  },
  {
    id: "oraculo",
    Anim: OracleAnim,
    icon: "brain" as DeckIconName,
    color: C.blue,
    emoji: "🔮",
    name: "O ORÁCULO",
    short: "Oráculo",
    tagline: "O cérebro que mostra onde está a venda.",
    bullets: [
      "Lê os rastros de cada pessoa: direct, story, comentário, clique, cada passo com cada agente. Você sabe quem é quem sem abrir conversa por conversa.",
      "Cruza tudo: as conversas de todos os agentes com o Instagram, os contatos e as compras. Você vê a pessoa inteira, não um pedaço dela.",
      "Aponta o gargalo, o padrão e a oportunidade: onde o agente perde gente e onde está a venda parada. Você sabe onde mexer para vender mais.",
      "Mostra quem esquentou e quem esfriou, pessoa por pessoa. Você fala com quem está pronto para comprar.",
      "Responde perguntas sobre a sua base: “quem passou por algum agente, tem WhatsApp, está super engajado e ainda não comprou?”, e transforma a resposta numa ação.",
      "Do lado de cada achado, um botão: “resolve isso pra mim”. Você vê o problema e já resolve, no mesmo lugar.",
    ],
    value: "O trabalho de um analista de dados de vendas, que cobraria R$ 4.000 a 8.000 por mês. É o que quase nenhuma agência entrega.",
  },
];

const EXTRAS: [string, string, DeckIconName, string][] = [
  ["Os seus Agentes de Venda", "Nas quatro etapas da jornada (quem não te conhece, quem te segue, quem deixou o contato, quem já comprou), com modelos prontos para cada uma. Você cobre a venda inteira, do primeiro contato à recompra.", "robot", C.orange],
  ["A Sua Voz", "Os seus áudios gravados entrando no momento certo de cada conversa. A pessoa ouve você, não um robô.", "wave", C.rose],
  ["Um Kanban para cada agente", "Cada pessoa é um card; um toque e a conversa é sua. Você vê em que pé está cada venda.", "kanban", C.blue],
  ["A Caixa de entrada", "Quem escreveu sem cair em nenhum agente não fica sem resposta. Você responde, a IA conduz, ou a pessoa entra num agente.", "inbox", C.lilac],
  ["A Matriz", "A sua audiência inteira, gamificada. Até onde cada pessoa chegou, o quanto ela está quente, e o dinheiro em cada pedaço.", "grid", C.orange],
  ["Pessoas", "A sua base inteira; você pede a lista que quiser e cria um agente só para ela.", "people", C.rose],
  ["A instalação guiada", "Uma conversa, do começo ao fim. Você não precisa saber nada de tecnologia.", "chat-check", C.mint],
];

export function Crew() {
  return (
    <section id="o-que-voce-recebe" className="t-plum relative overflow-x-clip py-16 sm:py-24 lg:py-28">
      <span aria-hidden className="seam" />
      <div aria-hidden className="pointer-events-none absolute inset-0 overflow-hidden">
        <span className="aurora -top-40 -left-40 size-[34rem]" style={{ background: "#FF1A8C" }} />
        <span className="aurora top-1/2 -right-40 size-[30rem]" style={{ background: "#4A5BE0", animationDelay: "-6s" }} />
      </div>
      <Wrap>
        <div className="grid items-center gap-8 lg:grid-cols-[1fr_1.1fr] lg:gap-12">
          <div className="flex flex-col gap-5 text-center lg:text-left">
            <H2>
              Três agentes <G>trabalhando para você.</G>
            </H2>
            <Lead className="mx-auto lg:mx-0">Cada um faz o trabalho de alguém que você teria que contratar.</Lead>
          </div>
          <Trio className="mx-auto w-full max-w-[560px]" />
        </div>

        <div className="mt-14 lg:mt-20">
          <CrewTabs
            tabs={CREW.map((c, i) => ({
              id: c.id,
              label: c.short,
              icon: c.icon,
              color: c.color,
              content: (
                <article id={c.id} className="glass glass-feature relative grid gap-8 overflow-hidden rounded-[32px] [&>*:not(canvas)]:relative p-5 sm:p-8 lg:grid-cols-2 lg:gap-12 lg:p-12">
                  {c.id === "oraculo" && <NetBackground className="opacity-70" />}
                  <div className="flex flex-col gap-6">
                    <div className="flex flex-col items-center gap-4 text-center lg:items-start lg:text-left">
                      <h3 className="flex flex-col items-center gap-4 text-[1.9rem] leading-none font-extrabold tracking-[-0.02em] sm:flex-row sm:text-[2.6rem]">
                        <Node icon={c.icon} color={c.color} size={72} ring ripple delay={i * 0.6} />
                        <span className="sr-only">{c.emoji} </span>
                        {c.name}
                      </h3>
                      <p className="text-xl leading-snug font-bold sm:text-2xl" style={{ color: c.color }}>
                        {c.tagline}
                      </p>
                    </div>
                    <ul className="flex flex-col gap-4">
                      {c.bullets.map((b) => (
                        <li key={b} className="flex gap-3 leading-relaxed text-ink-2">
                          <Tick color={c.color} />
                          <span>{b}</span>
                        </li>
                      ))}
                    </ul>
                    <p className="lit px-5 py-4 text-center text-[15px] leading-relaxed font-semibold lg:text-left" style={{ ["--lit" as string]: c.color }}>
                      {c.value}
                    </p>
                  </div>
                  {/* A animação é do computador; no celular o ícone ao lado do título já basta. */}
                  <div className="hidden lg:flex lg:items-center lg:justify-center">
                    <c.Anim className="w-full max-w-[520px]" />
                  </div>
                </article>
              ),
            }))}
          />
        </div>

        <div className="mt-20 lg:mt-28">
          <h3 className="mx-auto max-w-[24ch] text-center text-3xl leading-tight font-extrabold tracking-[-0.03em] sm:text-5xl">
            E tudo o que eles <G>constroem e cuidam</G> para você
          </h3>
          <dl className="mt-12 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
            {EXTRAS.map(([t, d, ic, c], i) => (
              <div key={t} className={cn("glass spot glow-card flex flex-col items-center gap-4 rounded-[24px] p-6 text-center sm:items-start sm:text-left", i === 0 && "lg:col-span-2")} style={{ ["--c" as string]: c }}>
                <Node icon={ic} color={c} size={52} delay={i * 0.35} />
                <dt className="text-xl font-extrabold">{t}</dt>
                <dd className="leading-relaxed text-ink-2">{d}</dd>
              </div>
            ))}
          </dl>
        </div>

        <div className="lit mt-16 p-7 text-center sm:p-10 lg:mt-24" style={{ ["--lit" as string]: C.orange }}>
          <p className="mx-auto max-w-[44ch] text-2xl leading-snug font-extrabold sm:text-[2rem]">
            Somando só o mínimo: montar um agente, cuidar dele e analisar os seus dados custaria{" "}
            <span className="text-orange">mais de <span className="whitespace-nowrap">R$ 80 mil</span></span> no primeiro ano. A Talk Unleashed IA faz o trabalho dos três por{" "}
            <span className="grad-word whitespace-nowrap">12x de R$ 49,70</span>.
          </p>
        </div>
      </Wrap>
    </section>
  );
}

/* ───────────────────── Dobra 8 · O segredo ───────────────────── */

export function Secret() {
  return (
    <Section id="segredo" theme="black" aurora={["#C98BFF", "#FF1A8C", "#4A5BE0"]}>
      <div className="flex flex-col items-center gap-8 text-center">
        <div className="flex items-center gap-4 sm:gap-6">
          <Node icon="map" color={C.orange} size={64} delay={0} />
          <Node icon="shield" color={C.pink} size={64} delay={1} />
          <Node icon="brain" color={C.blue} size={64} delay={2} />
        </div>
        <p className="text-2xl leading-snug font-extrabold sm:text-3xl">O Criador, o Vigia e o Oráculo têm a mesma cabeça.</p>
        <H2 className="text-[4rem] [line-height:1] sm:text-8xl lg:text-[9rem]">
          É o <G><Scramble text="Claude." /></G>
        </H2>
        <Lead className="text-left sm:text-center">
          A Talk Unleashed IA roda dentro do seu Claude, a inteligência artificial que hoje monta código, sistema e empresa inteira. Por
          isso ela não é um robô com um chatbot dentro: é a IA mais capaz que você pode ter, trabalhando como a sua agência de
          implementação. No seu bolso.
        </Lead>
      </div>
    </Section>
  );
}

/* ───────────────────── Dobra 9 · Comparação ───────────────────── */

const COLS = ["Robô de direct", "Automação + agente", "Agência", "Talk Unleashed IA"];
const ROWS: [string, string, string, string, string][] = [
  ["Cria um agente novo", "Arrastando caixinha", "Projeto técnico", "Orçamento e fila", "Falando, em minutos"],
  ["Entende a resposta e muda o caminho", "Pouco", "Se alguém programou", "Se alguém programou", "Sim"],
  ["Manda o seu áudio na hora certa", "Limitado", "Se alguém programou", "Se alguém programou", "Sim"],
  ["A jornada inteira, mesma pessoa", "Não", "Depende da costura", "Depende da costura", "Sim, uma ficha só"],
  ["Um cérebro que mostra onde está a venda", "Não", "Não", "Não", "Oráculo + Matriz"],
  ["Quando trava", "Ninguém vê", "Ninguém vê", "Abre chamado", "O Vigia socorre"],
  ["Custo", "Mensalidade", "Mensalidade + técnico", "Implementação + manutenção", "Um pagamento, um ano inteiro"],
];

export function Compare() {
  return (
    <Section id="comparacao" theme="graph">
      <H2 className="text-center">
        Lado a <G>lado.</G>
      </H2>

      <div className="mt-12 hidden md:block">
        <table className="w-full table-fixed border-separate border-spacing-0 text-left">
          <caption className="sr-only">Comparação entre robô de direct, automação com agente, agência e Talk Unleashed IA</caption>
          <thead>
            <tr>
              <th className="w-[24%] pb-4" />
              {COLS.map((c, i) => (
                <th
                  key={c}
                  scope="col"
                  className={cn(
                    "px-4 pb-4 align-bottom text-xs font-extrabold tracking-[0.14em] uppercase",
                    i === 3 ? "rounded-t-[24px] border-x-2 border-t-2 border-pink bg-panel-2 pt-5 text-blush" : "text-dim",
                  )}
                >
                  {c}
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {ROWS.map((r, ri) => (
              <tr key={r[0]}>
                <th scope="row" className="border-t border-line-2 py-5 pr-4 align-top font-extrabold">
                  {r[0]}
                </th>
                {r.slice(1).map((v, i) => (
                  <td
                    key={i}
                    className={cn(
                      "border-t border-line-2 px-4 py-5 align-top leading-snug",
                      i === 3 ? "border-x-2 border-x-pink bg-panel-2 font-extrabold text-ink" : "text-dim",
                      i === 3 && ri === ROWS.length - 1 && "rounded-b-[24px] border-b-2 border-b-pink",
                    )}
                  >
                    {i === 3 ? (
                      <span className="flex gap-2">
                        <Tick />
                        {v}
                      </span>
                    ) : (
                      v
                    )}
                  </td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="mt-10 flex flex-col gap-4 md:hidden">
        {ROWS.map((r) => (
          <div key={r[0]} className="glass glow-card rounded-[22px] p-5">
            <p className="font-extrabold">{r[0]}</p>
            <dl className="mt-4 grid grid-cols-[auto_1fr] gap-x-4 gap-y-2 text-sm">
              {COLS.slice(0, 3).map((c, i) => (
                <div key={c} className="contents">
                  <dt className="text-faint">{c}</dt>
                  <dd className="text-dim">{r[i + 1]}</dd>
                </div>
              ))}
            </dl>
            <div className="lit mt-4 flex items-start gap-3 rounded-2xl px-4 py-3">
              <Tick />
              <div>
                <p className="text-[12px] font-extrabold tracking-[0.14em] text-blush uppercase">{COLS[3]}</p>
                <p className="font-extrabold">{r[4]}</p>
              </div>
            </div>
          </div>
        ))}
      </div>
    </Section>
  );
}

/* ───────────────────── Dobra 10 · Oferta ───────────────────── */

const COSTS: [string, string, DeckIconName, string][] = [
  ["Um vendedor no direct", "R$ 2.500 a 4.000 por mês, e dorme", "person", C.orange],
  ["Um robô de direct", "Mensalidade, e manda o mesmo texto pra todo mundo", "robot", C.rose],
  ["O CRM", "Outra mensalidade", "grid", C.blue],
  ["Uma agência para desenhar, implementar e cuidar", "Orçamento, e esperar alguém atender o seu chamado", "briefcase", C.lilac],
  ["Inteligência de dados cruzando tudo", "Quase ninguém entrega", "brain", C.orange],
];

export function Offer() {
  return (
    <Section id="oferta" theme="black" aurora={["#FF1A8C", "#FF5A3C", "#8E3BD8"]}>
      <div className="grid grid-cols-[minmax(0,1fr)] gap-14 lg:grid-cols-[1fr_minmax(0,30rem)] lg:gap-16">
        <div>
          <H2 className="max-w-[16ch]">
            Pensa quanto custa ter isso <G>do outro jeito.</G>
          </H2>
          <dl className="mt-10 flex flex-col gap-3">
            {COSTS.map(([t, d, ic, c], i) => (
              <div key={t} className="glass spot glow-card flex items-center gap-4 rounded-[20px] p-4" style={{ ["--c" as string]: c }}>
                <Node icon={ic} color={c} size={44} delay={i * 0.4} />
                <div className="min-w-0">
                  <dt className="font-extrabold">{t}</dt>
                  <dd className="text-dim">{d}</dd>
                </div>
              </div>
            ))}
          </dl>
          <p className="mt-8 text-xl leading-snug font-extrabold max-md:text-center sm:text-2xl">
            A <G>Talk Unleashed IA</G>: um pagamento, um ano inteiro com tudo isso trabalhando para você.
          </p>
        </div>

        <div className="relative self-center">
          <div aria-hidden className="node-glow absolute -inset-10 rounded-full bg-[radial-gradient(circle,#FF1A8C55_0%,transparent_65%)]" />
          <div className="lit relative flex flex-col items-center gap-6 p-6 text-center sm:p-9">
            <Pill>Licença de 1 ano</Pill>
            <div className="flex flex-col gap-2">
              <p className="text-lg text-dim">
                de <s className="decoration-2">R$ 83.000</s> por
              </p>
              <p className="text-[2.3rem] leading-none font-extrabold tracking-[-0.04em] whitespace-nowrap tabular min-[400px]:text-[2.6rem] sm:text-6xl lg:text-[3.4rem] xl:text-6xl">
                <G>12x de R$ 49,70</G>
              </p>
              <p className="text-lg text-ink-2">ou R$ 497 à vista, com desconto</p>
            </div>
            <p className="text-sm font-bold tracking-[0.06em] text-dim">Acesso imediato · Licença de 1 ano</p>
            <Cta className="w-full" />
            <Seals items={["Pagamento seguro", "Garantia do primeiro agente"]} />
          </div>
        </div>
      </div>
    </Section>
  );
}

/* ───────────────────── Dobra 11 · Bônus ───────────────────── */

function BonusCard({ n, title, color, Art, children }: { n: string; title: string; color: string; Art: React.ComponentType<{ className?: string }>; children: React.ReactNode }) {
  return (
    <article className="lit grid gap-8 p-6 sm:p-9 lg:grid-cols-[20rem_1fr] lg:gap-12" style={{ ["--lit" as string]: color }}>
      <div className="grid place-items-center lg:self-center">
        <Art className="w-full max-w-[300px] lg:max-w-none" />
      </div>
      <div className="flex flex-col gap-5">
        <div className="flex flex-col gap-3">
          <div className="flex flex-wrap items-center gap-3">
            <Pill color={color}>BÔNUS {n}</Pill>
          </div>
          <h3 className="text-3xl font-extrabold tracking-[-0.025em]">
            <span className="sr-only">🎁 </span>
            {title}
          </h3>
        </div>
        {children}
      </div>
    </article>
  );
}

export function Bonus() {
  return (
    <Section id="bonus" theme="violet" aurora={["#FF1A8C", "#6E87FF", "#C98BFF"]}>
      <div className="flex flex-col items-center gap-5 text-center">
        <H2 className="max-w-[18ch]">
          E quem entra agora leva <G>dois presentes.</G>
        </H2>
        <Lead className="mx-auto">Os dois presentes valem até esgotar este lote de licenças.</Lead>
      </div>

      <div className="mt-12 flex flex-col gap-6">
        <BonusCard n="1" title="Arquitetura do Fractal" color={C.orange} Art={FractalArt}>
          <p className="text-lg leading-relaxed text-ink-2">
            Mandar o áudio e criar o agente é a parte fácil. A pergunta que vem depois é: quais agentes o meu negócio precisa, e como
            um puxa o outro? Aqui eu te mostro como eu penso.
          </p>
          <ul className="flex flex-col gap-3.5">
            {[
              "Como extrair o máximo da Talk Unleashed IA: aulas curtas, direto na tela. Nada de curso de 40 horas: você aprende usando.",
              "Modelos e ideias de agentes por nicho: captação, prospecção, audiência, recuperação de venda, cliente. E como juntar um com o outro, para a sua venda virar um sistema.",
              "Cases validados, com o porquê: os agentes que nós colocamos no ar e, conforme chegam, os dos alunos. Cada um com o debrief, para você copiar o que já deu certo.",
              "Mentorias ao vivo e gravadas ao longo do ano, para destrinchar estratégia com quem está usando.",
              "Um ano de acesso, junto com quem está construindo a mesma coisa.",
            ].map((b) => (
              <li key={b} className="flex gap-3 leading-relaxed text-ink-2">
                <Tick color={C.orange} />
                <span>{b}</span>
              </li>
            ))}
          </ul>
        </BonusCard>

        <BonusCard n="2" title="Todas as novidades por 1 ano" color={C.pink} Art={NewsArt}>
          <p className="max-w-[64ch] text-lg leading-relaxed text-ink-2">
            Eu trabalho nesse produto todo dia, e quase toda semana nasce uma novidade: uma estratégia nova, um modelo de agente novo,
            uma forma nova de fechar vendas. Você está comprando a Talk Unleashed IA com tudo o que viu aqui. Se na semana que vem nascer
            uma nova forma de vender pelo Instagram ou pelo WhatsApp, ela chega para você também, sem pagar nada a mais, durante todo
            o ano da sua licença.
          </p>
        </BonusCard>
      </div>
    </Section>
  );
}

/* ───────────────────── Dobra 12 · Garantia ───────────────────── */

export function Guarantee() {
  return (
    <Section id="garantia" theme="black" aurora={["#3DDC97", "#4A5BE0", "#FF1A8C"]}>
      <div className="grid items-center gap-10 sm:grid-cols-[auto_1fr] sm:gap-14">
        <GuaranteeRing />
        <div className="flex flex-col items-center gap-5 text-center sm:items-start sm:text-left">
          <H2 className="text-3xl sm:text-5xl">
            Garantia do <G>primeiro agente.</G>
          </H2>
          <Lead>
            Instala, manda o áudio, vê ele conversando. Se em 7 dias o seu primeiro agente não estiver no ar, ou se não for para você,
            devolvemos tudo. Sem pergunta.
          </Lead>
        </div>
      </div>
    </Section>
  );
}

/* ───────────────────── Dobra 13 · Testa você mesmo ───────────────────── */

export function TryIt() {
  return (
    <Section id="teste" theme="graph" aurora={["#FF7AD2", "#8E3BD8", "#FFAB49"]}>
      <div className="grid items-center gap-12 lg:grid-cols-[1.1fr_1fr]">
        <div className="flex flex-col items-center gap-7 text-center lg:items-start lg:text-left">
          <div className="flex items-center gap-3">
            <Node icon="instagram" color={C.rose} size={56} />
            <span aria-hidden className="w-10 border-t-2 border-dashed border-line-2" />
            <Node icon="robot" color={C.orange} size={56} delay={1} />
          </div>
          <H2>
            Quer ver <G>antes?</G>
          </H2>
          <Lead>
            Abre o meu Instagram, {INSTAGRAM_HANDLE}, e manda {DIRECT_WORD} no direct. Você vai conversar com um agente que eu criei
            mandando um áudio. Na pele.
          </Lead>
          <SecondaryCta href={INSTAGRAM_URL} className="w-full sm:w-auto">
            ABRIR O DIRECT E MANDAR {DIRECT_WORD}
          </SecondaryCta>
        </div>
        <PhoneChat />
      </div>
    </Section>
  );
}

/* ───────────────────── Dobra 14 · Quem está por trás ───────────────────── */

export function Founder() {
  return (
    <Section id="jp" theme="black" aurora={["#FF1A8C", "#8E3BD8", "#FFAB49"]}>
      <div className="grid gap-12 lg:grid-cols-[minmax(0,24rem)_1fr] lg:gap-16">
        <div className="relative mx-auto w-full max-w-[420px] lg:max-w-none">
          <span aria-hidden className="node-glow absolute -inset-8 rounded-full bg-[radial-gradient(circle,#FF1A8C44_0%,transparent_65%)]" />
          <figure className="lit relative overflow-hidden p-1.5" style={{ ["--lit" as string]: C.pink }}>
            <Image
              src="/fotos/sua-foto.webp"
              alt="JP falando no palco, com um microfone na mão"
              width={1000}
              height={1500}
              sizes="(min-width: 1024px) 384px, 90vw"
              quality={90}
              className="aspect-[3/4] h-auto w-full rounded-[22px] object-cover object-[55%_45%]"
            />
          </figure>
        </div>
        <div className="flex flex-col gap-6">
          <H2 className="text-center sm:text-left">
            Eu sou o <G>JP.</G>
          </H2>
          <div aria-hidden className="grid grid-cols-2 gap-3">
            <div className="glass spot rounded-[20px] p-4 text-center sm:text-left">
              <p className="text-[2rem] font-extrabold text-orange tabular sm:text-5xl"><Odometer value="15" /></p>
              <p className="text-sm text-dim">anos em vendas</p>
            </div>
            <div className="glass spot rounded-[20px] p-4 text-center sm:text-left">
              <p className="text-[2rem] font-extrabold whitespace-nowrap text-pink tabular sm:text-5xl">R$ <Odometer value="21" /> mi+</p>
              <p className="text-sm text-dim">pelo WhatsApp</p>
            </div>
          </div>
          <p className="text-xl leading-relaxed font-extrabold sm:text-2xl">
            Trabalho com vendas há 15 anos, e as operações que eu montei venderam [RESULTADO DO DONO] pelo WhatsApp em pouco mais de
            um ano.
          </p>
          <figure className="lit mx-auto w-full max-w-[340px] overflow-hidden p-1.5 sm:mx-0" style={{ ["--lit" as string]: C.green }}>
            <Image
              src="/fotos/sua-prova.webp"
              alt="Extrato da conta: [VALOR DO EXTRATO] em entradas de 01/08/2025 a 01/09/2027"
              width={1206}
              height={1606}
              sizes="340px"
              quality={92}
              className="h-auto w-full rounded-[20px]"
            />
          </figure>
          <div className="flex flex-col gap-5 text-lg leading-relaxed text-ink-2">
            <p>
              Sempre fui o cara da ideia. Quem colocava no ar era outro: quem fazia a página, quem subia o fluxo, o técnico com fila.
              Testei de tudo pra subir agente, e em todos sempre tinha uma mensagem que travava.
            </p>
            <p className="text-ink">
              Hoje eu mando um áudio, e o agente nasce. Coloquei o primeiro no ar e fui almoçar. Eu fiz isso pra mim. E percebi que todo
              estrategista, todo vendedor que depende de técnico, sente o que eu sentia.
            </p>
          </div>
        </div>
      </div>
    </Section>
  );
}

/* ───────────────────── Dobra 15 · O que você precisa ───────────────────── */

export function Needs() {
  return (
    <Section id="requisitos" theme="graph">
      <H2 className="text-center">
        Duas coisas. <G>Só isso.</G>
      </H2>
      <ol className="mt-12 grid gap-4 md:grid-cols-2">
        <li className="lit flex flex-col items-center gap-5 p-7 text-center sm:p-9" style={{ ["--lit" as string]: C.orange }}>
          <Node icon="key" color={C.orange} size={88} ring />
          <span className="text-4xl font-extrabold text-orange tabular">01</span>
          <p className="text-2xl font-extrabold">
            <span className="sr-only">1 · </span>Uma assinatura do Claude.
          </p>
        </li>
        <li className="lit flex flex-col items-center gap-5 p-7 text-center sm:p-9" style={{ ["--lit" as string]: C.pink }}>
          <div className="flex items-center gap-3">
            <Node icon="instagram" color={C.rose} size={72} ring />
            <Node icon="whatsapp" color={C.green} size={72} ring delay={1} />
          </div>
          <span className="text-4xl font-extrabold text-pink tabular">02</span>
          <p className="text-2xl font-extrabold">
            <span className="sr-only">2 · </span>Os canais em que você quer conversar:
          </p>
          <ul className="flex flex-col gap-2 text-lg text-ink-2">
            <li>
              <span className="sr-only">📱 </span>o Instagram profissional do seu negócio
            </li>
            <li>
              <span className="sr-only">💬 </span>o WhatsApp, pelo WhatsApp Web ou pela API oficial
            </li>
          </ul>
        </li>
      </ol>
      <p className="mt-8 text-center text-xl font-extrabold">Pluga o canal que você quiser, e pronto.</p>
    </Section>
  );
}

/* ───────────────────── Dobra 16 · Para quem é ───────────────────── */

export function Fit() {
  const yes = [
    "Vende serviço, mentoria, consultoria, curso ou produto pelo Instagram ou pelo WhatsApp",
    "É estrategista, expert ou agência e cansou de depender de técnico para colocar ideias no ar",
    "Quer conversar com cada pessoa sem contratar um time para isso",
  ];
  const no = [
    "Acha normal a pessoa chamar e só ouvir de você três horas depois",
    "Prefere mandar o mesmo texto para todo mundo a conversar com cada um",
    "Gosta de ficar na mão de técnico e de agência, esperando eles te responderem",
    "Não se importa com quem tentou comprar e sumiu",
    "Gosta de passar o dia respondendo direct, um por um",
  ];
  return (
    <Section id="para-quem" theme="black" aurora={["#3DDC97", "#FF1A8C", "#4A5BE0"]}>
      <FitToggle yes={yes} no={no} />
      <p className="mx-auto mt-12 max-w-[34ch] text-center text-2xl leading-snug font-extrabold sm:text-3xl">
        Se você leu essa lista e pensou “isso sou eu hoje”, a <G>Talk Unleashed IA</G> é para você.
      </p>
    </Section>
  );
}

/* ───────────────────── Dobra 17 · FAQ ───────────────────── */

export function Questions() {
  return (
    <Section id="perguntas" theme="graph">
      <div className="grid gap-12 lg:grid-cols-[1fr_1.6fr] lg:gap-20">
        <div className="flex flex-col gap-6 lg:sticky lg:top-10 lg:self-start">
          <Node icon="chat" color={C.rose} size={72} ring ripple />
          <H2>
            Perguntas <G>frequentes</G>
          </H2>
        </div>
        <Faq />
      </div>
    </Section>
  );
}

/* ───────────────────── Dobra 18 · Fechamento ───────────────────── */

export function Close() {
  return (
    <section id="fechamento" className="t-brand on-color relative overflow-x-clip py-16 sm:py-24 lg:py-32">
      <WaveTop fill="#d9412a" />
      <div aria-hidden className="pointer-events-none absolute inset-0 overflow-hidden">
        <span className="aurora -top-40 left-1/4 size-[34rem]" style={{ background: "#FFAB49" }} />
        <span className="aurora -bottom-40 -right-40 size-[30rem]" style={{ background: "#4A5BE0", animationDelay: "-6s" }} />
      </div>
      <Wrap>
        <H2 className="text-center text-[2.6rem] sm:text-6xl lg:text-[5rem]">
          Você tem <G>dois caminhos.</G>
        </H2>
        <div className="mt-12 grid items-stretch gap-4 lg:grid-cols-[1fr_auto_1fr] lg:gap-6">
          <div className="flex flex-col gap-5 glass rounded-[28px] p-6 sm:p-10">
            <p className="text-sm font-extrabold tracking-[0.16em] text-faint">CONTINUAR COMO ESTÁ</p>
            <p className="text-lg leading-relaxed text-dim">
              Respondendo um por um, deixando passar quem levantou a mão, pagando robô para mandar o mesmo texto para todo mundo e
              esperando o técnico para colocar a sua próxima ideia no ar.
            </p>
          </div>
          <p className="self-center justify-self-center text-sm font-extrabold tracking-[0.2em] text-faint">OU</p>
          <div className="lit flex flex-col items-start gap-7 p-6 sm:p-10">
            <Node icon="mic" color={C.orange} size={64} ring ripple />
            <p className="text-2xl leading-snug font-extrabold tracking-[-0.02em] sm:text-3xl">
              Mandar um áudio hoje e ver o seu <G>primeiro agente conversando.</G>
            </p>
            <Cta className="w-full sm:w-auto" />
          </div>
        </div>
        <Crossroads className="mx-auto -mt-2 hidden w-full max-w-[880px] lg:block" />
        <Seals items={["Pagamento seguro", "Acesso imediato", "Garantia do primeiro agente"]} className="mt-10 lg:mt-0" />
      </Wrap>
    </section>
  );
}

export function Footer() {
  return (
    <footer className="border-t border-line py-12">
      <Wrap className="flex flex-col gap-6 text-sm text-dim">
        {/* eslint-disable-next-line @next/next/no-img-element */}
        <img src="/marca/logo-horizontal.svg" alt="Talk Unleashed" width={1588} height={619} className="h-8 w-auto self-start opacity-80" />
        <p className="flex flex-wrap gap-x-3 gap-y-1">
          <span>[CNPJ]</span>
          <span aria-hidden>·</span>
          <a href="#" className="inline-block py-3 underline-offset-4 hover:text-ink hover:underline">
            Termos
          </a>
          <span aria-hidden>·</span>
          <a href="#" className="inline-block py-3 underline-offset-4 hover:text-ink hover:underline">
            Privacidade
          </a>
          <span aria-hidden>·</span>
          <a href="#" className="inline-block py-3 underline-offset-4 hover:text-ink hover:underline">
            Suporte
          </a>
        </p>
        <p className="max-w-[70ch] leading-relaxed text-faint">
          Talk Unleashed IA é um produto do Fractal de Vendas. Este site não é afiliado à Meta nem à Anthropic. Instagram, WhatsApp e
          Claude são marcas de seus respectivos donos.
        </p>
      </Wrap>
    </footer>
  );
}
