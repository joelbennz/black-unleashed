import { Zap, ShieldCheck, Smartphone, LineChart, Headphones, Gift, Sparkles } from "lucide-react";
import { Bento } from "./componente";

const barras = (
  <div className="flex h-full w-full items-end justify-center gap-2 pt-4">
    {[40, 62, 50, 78, 66, 92, 100].map((h, i) => (
      <div key={i} className="w-full max-w-10 rounded-t-md bg-primary/70" style={{ height: `${h}%`, minHeight: h }} />
    ))}
  </div>
);
const aneis = (
  <div className="relative flex size-28 items-center justify-center">
    <div className="absolute inset-0 rounded-full border-4 border-accent/60" />
    <div className="absolute inset-4 rounded-full border-4 border-primary/60" />
    <div className="size-6 rounded-full bg-foreground/80" />
  </div>
);
const linhas = (
  <div className="flex w-full flex-col gap-2">
    {[100, 80, 60].map((w) => <div key={w} className="h-3 rounded-full bg-muted-foreground/30" style={{ width: `${w}%` }} />)}
  </div>
);

const itens = [
  { tamanho: "grande" as const, icone: <Sparkles />, titulo: "Uma página que vende por você", texto: "Estrutura de persuasão pronta: promessa, prova, oferta e garantia, na ordem que converte.", ilustracao: barras },
  { tamanho: "medio" as const, icone: <LineChart />, titulo: "Resultados que dá para medir", texto: "Veja quantos entraram, quantos clicaram e quantos compraram.", ilustracao: linhas },
  { tamanho: "medio" as const, icone: <Smartphone />, titulo: "Rápida no celular", texto: "Abre em menos de dois segundos mesmo no 4G.", ilustracao: aneis },
  { icone: <Zap />, titulo: "No ar em 5 dias", texto: "Prazo combinado e cumprido." },
  { icone: <ShieldCheck />, titulo: "Garantia", texto: "7 dias para testar sem risco." },
  { icone: <Headphones />, titulo: "Suporte", texto: "Resposta no mesmo dia útil." },
  { icone: <Gift />, titulo: "Bônus", texto: "Três modelos de anúncio de presente." },
];

export default function Demo() {
  return <Bento titulo="O pacote completo" subtitulo="Cada bloco resolve uma parte do seu problema." itens={itens} />;
}
