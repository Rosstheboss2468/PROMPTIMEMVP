import Link from "next/link";
import { ArrowRight, ShieldCheck, Sparkles, Zap } from "lucide-react";
import { auth } from "@clerk/nextjs/server";
import { redirect } from "next/navigation";

export default async function HomePage() {
  const { userId } = auth();

  if (userId) {
    redirect("/chat");
  }

  return (
    <main className="mx-auto flex min-h-screen max-w-6xl flex-col px-6 pb-20 pt-16 sm:px-10 lg:px-16">
      <div className="mb-10 flex items-center justify-between gap-4">
        <div className="gradient-border inline-flex items-center gap-2 rounded-full bg-white/80 px-3 py-1 text-sm font-medium text-zinc-600 shadow-sm ring-1 ring-black/5 backdrop-blur dark:bg-zinc-900/60 dark:text-zinc-200 dark:ring-white/10">
          <Sparkles className="h-4 w-4 text-primary" />
          Promptimise - AI prompt optimization
        </div>
        <div className="hidden text-sm text-muted-foreground sm:block">
          Anthropic + OpenAI ready
        </div>
      </div>

      <div className="grid gap-12 lg:grid-cols-[1.1fr,0.9fr] lg:items-center">
        <section className="flex flex-col gap-7">
          <p className="text-sm font-semibold uppercase tracking-[0.2em] text-primary/80">
            Ship better prompts before they hit production
          </p>
          <h1 className="text-pretty text-4xl font-semibold leading-tight text-foreground sm:text-5xl lg:text-6xl">
            Optimize, test, and govern your LLM prompts with confidence.
          </h1>
          <p className="max-w-2xl text-lg text-muted-foreground">
            Promptimise catches regressions, improves response quality, and
            keeps your team in sync before requests leave your app. Built for
            fast-moving teams using Anthropic Claude, OpenAI, and beyond.
          </p>

          <div className="flex flex-wrap items-center gap-3">
            <Link
              href="/sign-up"
              className="inline-flex items-center gap-2 rounded-full bg-primary px-6 py-3 text-base font-semibold text-primary-foreground shadow-lg shadow-primary/20 transition hover:translate-y-[-1px] hover:bg-primary/90"
            >
              Get Started
              <ArrowRight className="h-4 w-4" />
            </Link>
            <Link
              href="/sign-in"
              className="inline-flex items-center gap-2 rounded-full border border-border px-6 py-3 text-base font-semibold text-foreground transition hover:bg-muted"
            >
              Sign In
            </Link>
            <span className="text-sm text-muted-foreground">
              No credit card required - Free during onboarding
            </span>
          </div>

          <div className="grid gap-4 sm:grid-cols-3 sm:gap-5">
            {[
              {
                icon: <Zap className="h-4 w-4 text-primary" />,
                title: "Faster iteration",
                copy: "Version prompts safely and deploy with guardrails.",
              },
              {
                icon: <ShieldCheck className="h-4 w-4 text-primary" />,
                title: "Governance baked-in",
                copy: "Enforce quality checks before hitting Anthropic or OpenAI.",
              },
              {
                icon: <Sparkles className="h-4 w-4 text-primary" />,
                title: "Team-ready",
                copy: "Share, review, and reuse prompt patterns across projects.",
              },
            ].map((feature) => (
              <div
                key={feature.title}
                className="rounded-2xl border bg-card/60 p-4 shadow-sm backdrop-blur"
              >
                <div className="flex items-center gap-2 text-sm font-semibold">
                  {feature.icon}
                  {feature.title}
                </div>
                <p className="mt-2 text-sm text-muted-foreground">
                  {feature.copy}
                </p>
              </div>
            ))}
          </div>
        </section>

        <section className="relative overflow-hidden rounded-3xl border bg-white p-8 shadow-xl shadow-primary/10 dark:bg-zinc-950">
          <div className="absolute inset-0 bg-[radial-gradient(circle_at_20%_20%,rgba(37,99,235,0.08),transparent_35%),radial-gradient(circle_at_80%_0%,rgba(168,85,247,0.1),transparent_40%),radial-gradient(circle_at_60%_80%,rgba(34,211,238,0.15),transparent_40%)]" />
          <div className="relative space-y-4">
            <div className="flex items-center justify-between">
              <div className="text-sm font-semibold text-primary">Preview</div>
              <div className="rounded-full bg-primary/10 px-3 py-1 text-xs font-semibold text-primary">
                Live scoring
              </div>
            </div>
            <div className="rounded-2xl border bg-card/80 p-6 shadow-sm backdrop-blur">
              <p className="text-sm font-medium text-muted-foreground">
                Prompt context
              </p>
              <p className="mt-3 rounded-lg bg-muted/60 p-4 text-sm leading-relaxed text-foreground">
                &quot;Summarize these product updates for enterprise customers in
                a concise release note, highlight risk changes, and format with
                markdown headings.&quot;
              </p>
              <div className="mt-5 grid gap-3 sm:grid-cols-2">
                <div className="rounded-xl border bg-background p-3">
                  <p className="text-xs font-semibold uppercase text-muted-foreground">
                    Quality score
                  </p>
                  <p className="text-2xl font-semibold text-foreground">92</p>
                  <p className="text-xs text-muted-foreground">
                    Based on clarity, safety, and determinism checks.
                  </p>
                </div>
                <div className="rounded-xl border bg-background p-3">
                  <p className="text-xs font-semibold uppercase text-muted-foreground">
                    Coverage
                  </p>
                  <p className="text-2xl font-semibold text-foreground">18</p>
                  <p className="text-xs text-muted-foreground">
                    Test cases across edge, happy, and safety scenarios.
                  </p>
                </div>
              </div>
            </div>
          </div>
        </section>
      </div>
    </main>
  );
}
