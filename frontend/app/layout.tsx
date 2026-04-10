import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Onde Morar",
  description: "Analise geografica multicriterio para moradia no Rio de Janeiro",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="pt-BR">
      <body>{children}</body>
    </html>
  );
}

