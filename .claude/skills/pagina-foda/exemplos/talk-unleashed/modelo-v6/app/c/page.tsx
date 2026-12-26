import type { Metadata } from "next";
import { Landing } from "@/components/landing/page";

// Versão de teste do topo: não entra no Google; o canônico é a página principal.
export const metadata: Metadata = { alternates: { canonical: "/" }, robots: { index: false, follow: true } };

export default function Page() {
  return <Landing variant="C" />;
}
