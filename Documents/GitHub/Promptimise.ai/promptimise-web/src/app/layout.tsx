import type { Metadata } from "next";
import { ClerkProvider } from "@clerk/nextjs";
import { Inter } from "next/font/google";
import { cn } from "@/lib/utils";
import "./globals.css";

const inter = Inter({
  subsets: ["latin"],
  variable: "--font-sans",
  display: "swap",
});

export const metadata: Metadata = {
  title: "Promptimise | AI Prompt Optimization",
  description:
    "Improve your LLM prompts with Promptimise before you send them. Safer, faster, higher quality responses.",
  metadataBase: new URL("http://localhost:3000"),
  openGraph: {
    title: "Promptimise | AI Prompt Optimization",
    description:
      "Tune prompts, collaborate, and ship high-quality LLM interactions faster.",
    url: "http://localhost:3000",
    siteName: "Promptimise",
  },
  twitter: {
    card: "summary_large_image",
    title: "Promptimise",
    description:
      "AI prompt optimization for teams using Anthropic, OpenAI, and more.",
    creator: "@promptimise",
  },
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <ClerkProvider>
      <html lang="en" suppressHydrationWarning>
        <body
          className={cn(
            "min-h-screen bg-background text-foreground antialiased",
            inter.variable,
          )}
        >
          {children}
        </body>
      </html>
    </ClerkProvider>
  );
}
