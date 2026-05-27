'use client';

import { useEffect, useState, useTransition } from "react";
import { Button } from "@/components/ui/button";
import Link from "next/link";
import { Check } from "lucide-react";

export default function PricingPage() {
  const [isPending, startTransition] = useTransition();
  const [message, setMessage] = useState<string | null>(null);

  useEffect(() => {
    const params = new URLSearchParams(window.location.search);
    if (params.get("success")) {
      setMessage("Checkout successful. Thank you for upgrading!");
    } else if (params.get("canceled")) {
      setMessage("Checkout canceled. You can try again anytime.");
    }
  }, []);

  const startCheckout = () => {
    setMessage(null);
    startTransition(async () => {
      try {
        const res = await fetch("/api/stripe/create-checkout", {
          method: "POST",
        });
        if (!res.ok) {
          const payload = await res.json().catch(() => null);
          throw new Error(payload?.error || "Failed to start checkout");
        }
        const { url } = await res.json();
        window.location.href = url;
      } catch (err) {
        setMessage(err instanceof Error ? err.message : "Checkout failed");
      }
    });
  };

  return (
    <main className="mx-auto flex min-h-screen max-w-5xl flex-col gap-8 px-6 pb-16 pt-12">
      <div className="space-y-3 text-center">
        <p className="text-sm font-semibold tracking-[0.2em] text-primary/80">
          Pricing
        </p>
        <h1 className="text-4xl font-semibold text-foreground sm:text-5xl">
          Pick the plan that fits your prompts
        </h1>
        <p className="text-lg text-muted-foreground">
          Start on Free, upgrade to Pro when you hit the limits.
        </p>
        {message && (
          <div className="mx-auto max-w-xl rounded-lg border border-primary/30 bg-primary/10 px-4 py-3 text-sm text-primary">
            {message}
          </div>
        )}
      </div>

      <div className="grid gap-6 md:grid-cols-2">
        <PlanCard
          title="Free"
          price="$0"
          description="For trying Promptimise."
          cta="Start chatting"
          onClick={() => (window.location.href = "/chat")}
          features={[
            "50 messages/month",
            "Prompt optimizer",
            "Conversation history",
            "Basic usage tracking",
          ]}
          highlight={false}
          disabled={false}
        />
        <PlanCard
          title="Pro"
          price="$19"
          suffix="/month"
          description="For teams shipping prompts."
          cta={isPending ? "Redirecting..." : "Upgrade to Pro"}
          onClick={startCheckout}
          features={[
            "Higher message limits",
            "Priority Claude access",
            "Unlimited optimizer runs",
            "Priority support",
          ]}
          highlight
          disabled={isPending}
        />
      </div>

      <div className="text-sm text-muted-foreground text-center">
        Need a bigger plan?{" "}
        <Link href="mailto:hello@promptimise.ai" className="text-primary">
          Contact us
        </Link>
        .
      </div>
    </main>
  );
}

function PlanCard({
  title,
  price,
  suffix,
  description,
  cta,
  onClick,
  features,
  highlight,
  disabled,
}: {
  title: string;
  price: string;
  suffix?: string;
  description: string;
  cta: string;
  onClick: () => void;
  features: string[];
  highlight?: boolean;
  disabled?: boolean;
}) {
  return (
    <div
      className={`rounded-2xl border p-6 shadow-sm ${
        highlight ? "border-primary/40 bg-primary/5" : "bg-card"
      }`}
    >
      <div className="flex items-center justify-between">
        <div className="text-sm font-semibold text-primary">{title}</div>
        {highlight && (
          <span className="rounded-full bg-primary/10 px-3 py-1 text-xs font-semibold text-primary">
            Most popular
          </span>
        )}
      </div>
      <div className="mt-3 flex items-baseline gap-1">
        <div className="text-4xl font-semibold text-foreground">{price}</div>
        {suffix && <div className="text-muted-foreground">{suffix}</div>}
      </div>
      <p className="mt-2 text-sm text-muted-foreground">{description}</p>
      <div className="mt-4">
        <Button
          className="w-full"
          variant={highlight ? "default" : "outline"}
          onClick={onClick}
          disabled={disabled}
        >
          {cta}
        </Button>
      </div>
      <ul className="mt-4 space-y-2 text-sm text-muted-foreground">
        {features.map((item) => (
          <li key={item} className="flex items-center gap-2">
            <Check className="h-4 w-4 text-green-600" />
            <span>{item}</span>
          </li>
        ))}
      </ul>
    </div>
  );
}
