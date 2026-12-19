import type { Metadata } from "next";
import { Inter, JetBrains_Mono } from "next/font/google";
import "./globals.css";

const inter = Inter({
  subsets: ["latin"],
  display: "swap",
  variable: "--font-sans-next",
});

const mono = JetBrains_Mono({
  subsets: ["latin"],
  display: "swap",
  variable: "--font-mono-next",
});

export const metadata: Metadata = {
  title: "GEO Agency — Generative Engine Optimization for Thai businesses",
  description:
    "หยุดจ่ายเอเจนซี่รายเดือนที่ไม่สร้างผล เราช่วยให้ธุรกิจคุณถูกค้นพบโดย ChatGPT, Gemini, Perplexity — พร้อม SEO score 100/100 และ TTFB ต่ำกว่า 100ms",
  metadataBase: new URL("https://geo-agency.example"),
  openGraph: {
    title: "GEO Agency — Be found by AI, not just Google",
    description:
      "Generative Engine Optimization. Schema. Citability. Real measurable wins.",
    type: "website",
  },
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="th" className={`${inter.variable} ${mono.variable}`}>
      <body>{children}</body>
    </html>
  );
}
