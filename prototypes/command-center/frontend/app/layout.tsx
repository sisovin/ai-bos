import type { ReactNode } from "react";
import "./globals.css";

export const metadata = { title: "AI-BOS ផ្ទាំងបញ្ជា (Prototype)" };

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="km">
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link
          rel="stylesheet"
          href="https://fonts.googleapis.com/css2?family=Kantumruy+Pro:wght@400;500;600;700&family=Inter:wght@400;500;600;700&display=swap"
        />
      </head>
      <body>{children}</body>
    </html>
  );
}
