import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "GEO OS",
  description: "Local command center for GEO Agency operations"
};

export default function RootLayout({
  children
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="th">
      <body>{children}</body>
    </html>
  );
}
