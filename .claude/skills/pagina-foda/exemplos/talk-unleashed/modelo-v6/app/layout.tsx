import type { Metadata, Viewport } from "next";
import { Hanken_Grotesk } from "next/font/google";
import "./globals.css";
import { SITE, SITE_URL } from "@/lib/site";

const hanken = Hanken_Grotesk({
  variable: "--font-hanken",
  subsets: ["latin"],
  weight: ["400", "500", "600", "700", "800"],
  display: "swap",
});

export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),
  title: SITE.title,
  description: SITE.description,
  applicationName: SITE.name,
  authors: [{ name: SITE.founder }],
  creator: SITE.brand,
  publisher: SITE.brand,
  keywords: [
    "agente de vendas com IA",
    "agente de IA para Instagram",
    "agente de IA para WhatsApp",
    "automação de direct",
    "chatbot de vendas",
    "funil de vendas com IA",
    "Fractal de Vendas",
    "Talk Unleashed IA",
    "Claude",
  ],
  alternates: { canonical: "/" },
  robots: { index: true, follow: true, googleBot: { index: true, follow: true, "max-image-preview": "large", "max-snippet": -1 } },
  openGraph: {
    type: "website",
    locale: "pt_BR",
    url: "/",
    siteName: SITE.name,
    title: SITE.title,
    description: SITE.description,
    images: [{ url: "/og.png", width: 1200, height: 630, alt: "Talk Unleashed IA: você fala por 2 minutos e o agente de vendas nasce" }],
  },
  twitter: { card: "summary_large_image", title: SITE.title, description: SITE.description, images: ["/og.png"] },
  category: "technology",
};

export const viewport: Viewport = {
  themeColor: "#0b0c12",
  colorScheme: "dark",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="pt-BR">
      <body className={`${hanken.variable} antialiased`}>{children}</body>
    </html>
  );
}
