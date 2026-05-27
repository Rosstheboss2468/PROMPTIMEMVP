"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { UserButton } from "@clerk/nextjs";
import { cn } from "@/lib/utils";
import { UsageIndicator } from "@/components/usage/UsageIndicator";
import { useState } from "react";

const navLinks = [
  { href: "/chat", label: "Chat" },
  { href: "/projects", label: "Projects" },
  { href: "/pricing", label: "Pricing" },
  { href: "/settings", label: "Settings" },
];

export default function DashboardLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  const pathname = usePathname();
  const [navOpen, setNavOpen] = useState(false);

  return (
    <div className="min-h-screen bg-background">
      <header className="sticky top-0 z-20 border-b bg-white/80 backdrop-blur dark:bg-zinc-950/80">
        <div className="mx-auto flex max-w-6xl items-center justify-between gap-4 px-4 py-4 sm:px-10">
          <div className="flex items-center gap-3">
            <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-primary text-sm font-bold text-primary-foreground shadow-sm">
              P
            </div>
            <div>
              <p className="text-sm font-semibold leading-4 text-foreground">
                Promptimise
              </p>
              <p className="text-xs text-muted-foreground">
                AI prompt optimization
              </p>
            </div>
          </div>
          <div className="flex items-center gap-2 sm:gap-3">
            <button
              type="button"
              className="sm:hidden rounded-md border px-3 py-1 text-sm font-semibold text-foreground"
              onClick={() => setNavOpen((v) => !v)}
            >
              Menu
            </button>
            <nav
              className={cn(
                "absolute left-0 right-0 top-full z-10 flex flex-col gap-2 border-b border-t bg-white px-4 py-3 shadow-sm sm:static sm:z-auto sm:flex sm:flex-row sm:border-0 sm:bg-transparent sm:px-0 sm:py-0 sm:shadow-none",
                navOpen ? "flex" : "hidden sm:flex",
              )}
            >
              {navLinks.map((link) => {
                const isActive =
                  pathname === link.href ||
                  (link.href !== "/" && pathname?.startsWith(link.href));

                return (
                  <Link
                    key={link.href}
                    href={link.href}
                    className={cn(
                      "rounded-full px-3 py-1.5 text-sm font-medium transition hover:bg-muted",
                      isActive
                        ? "bg-muted text-foreground"
                        : "text-muted-foreground",
                    )}
                    onClick={() => setNavOpen(false)}
                  >
                    {link.label}
                  </Link>
                );
              })}
            </nav>
            <UsageIndicator />
            <UserButton
              afterSignOutUrl="/"
              appearance={{ elements: { userButtonAvatarBox: "shadow-sm" } }}
            />
          </div>
        </div>
      </header>
      <main className="mx-auto max-w-6xl px-6 py-10 sm:px-10">{children}</main>
    </div>
  );
}
