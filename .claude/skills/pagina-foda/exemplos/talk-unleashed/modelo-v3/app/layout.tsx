import type { Metadata, Viewport } from "next";
import { Hanken_Grotesk } from "next/font/google";
import "./globals.css";

const hanken = Hanken_Grotesk({
  variable: "--font-hanken",
  subsets: ["latin"],
  weight: ["400", "500", "600", "700", "800"],
  display: "swap",
});

export const metadata: Metadata = {
  title: "Talk Unleashed IA · Você fala. O agente nasce.",
  description:
    "Agentes de venda que conversam com cada pessoa do seu Instagram e WhatsApp. Montados com um áudio de dois minutos.",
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
