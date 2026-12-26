import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // Build de conferência sem apagar o .next do servidor de desenvolvimento.
  distDir: process.env.NEXT_DIST_DIR || ".next",
  // Site estático para o Cloudflare Pages: as imagens já vão otimizadas em webp.
  output: process.env.STATIC_EXPORT ? "export" : undefined,
  images: { unoptimized: !!process.env.STATIC_EXPORT, qualities: [75, 90, 92] },
};

export default nextConfig;
