'use client';

import { useEffect, useState, useTransition } from "react";
import { useUser, SignedIn } from "@clerk/nextjs";
import { Button } from "@/components/ui/button";
import Link from "next/link";

type Subscription = {
  status: string | null;
  priceId: string | null;
  currentPeriodEnd: string | null;
};

export default function SettingsPage() {
  const { user } = useUser();
  const [subscription, setSubscription] = useState<Subscription | null>(null);
  const [isPending, startTransition] = useTransition();
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const loadSubscription = async () => {
      try {
        const res = await fetch("/api/subscription");
        if (!res.ok) {
          const payload = await res.json().catch(() => null);
          throw new Error(payload?.error || "Failed to fetch subscription");
        }
        const data = await res.json();
        setSubscription(data);
      } catch (err) {
        setSubscription(null);
        setError(err instanceof Error ? err.message : "Failed to fetch subscription");
      }
    };
    loadSubscription();
  }, []);

  const manageBilling = () => {
    setError(null);
    startTransition(async () => {
      try {
        const res = await fetch("/api/stripe/create-portal", { method: "POST" });
        if (!res.ok) {
          const payload = await res.json().catch(() => null);
          throw new Error(payload?.error || "Failed to open billing portal");
        }
        const { url } = await res.json();
        window.location.href = url;
      } catch (err) {
        setError(err instanceof Error ? err.message : "Failed to open billing portal");
      }
    });
  };

  return (
    <SignedIn>
      <main className="mx-auto flex max-w-4xl flex-col gap-6 px-6 pb-16 pt-8">
        <div className="space-y-2">
          <h1 className="text-3xl font-semibold text-foreground">Settings</h1>
          <p className="text-sm text-muted-foreground">
            Manage your account, subscription, and billing.
          </p>
        </div>

        {error && (
          <div className="rounded-lg border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-700">
            {error}
          </div>
        )}

        <section className="rounded-xl border bg-card/60 p-6 shadow-sm">
          <h2 className="text-lg font-semibold text-foreground">Account</h2>
          <div className="mt-3 grid gap-3 text-sm text-muted-foreground">
            <Row label="Name" value={user?.fullName || "—"} />
            <Row label="Email" value={user?.primaryEmailAddress?.emailAddress || "—"} />
            <Row label="User ID" value={user?.id || "—"} mono />
          </div>
        </section>

        <section className="rounded-xl border bg-card/60 p-6 shadow-sm">
          <h2 className="text-lg font-semibold text-foreground">Subscription</h2>
          <div className="mt-3 grid gap-3 text-sm text-muted-foreground">
            <Row
              label="Status"
              value={subscription?.status ?? "Free"}
            />
            <Row
              label="Plan"
              value={subscription?.priceId ? "Pro" : "Free"}
            />
            <Row
              label="Current period end"
              value={
                subscription?.currentPeriodEnd
                  ? new Date(subscription.currentPeriodEnd).toLocaleString()
                  : "—"
              }
            />
          </div>
          <div className="mt-4 flex flex-wrap items-center gap-3">
            <Button
              variant="default"
              onClick={() => (window.location.href = "/pricing")}
            >
              Upgrade / Change plan
            </Button>
            <Button
              variant="outline"
              onClick={manageBilling}
              disabled={isPending}
            >
              {isPending ? "Opening..." : "Manage billing"}
            </Button>
          </div>
          <p className="mt-2 text-xs text-muted-foreground">
            Billing is handled securely via Stripe.
          </p>
        </section>

        <section className="rounded-xl border bg-card/60 p-6 shadow-sm">
          <h2 className="text-lg font-semibold text-foreground">Account settings</h2>
          <p className="mt-2 text-sm text-muted-foreground">
            To change password, MFA, or profile photo, use the Clerk user button in the header.
          </p>
          <Link
            href="/chat"
            className="mt-3 inline-flex text-sm font-semibold text-primary"
          >
            Go back to chat →
          </Link>
        </section>
      </main>
    </SignedIn>
  );
}

function Row({
  label,
  value,
  mono,
}: {
  label: string;
  value: string;
  mono?: boolean;
}) {
  return (
    <div className="flex flex-col gap-0.5">
      <span className="text-xs uppercase tracking-wide text-muted-foreground">
        {label}
      </span>
      <span className={mono ? "font-mono text-foreground" : "text-foreground"}>
        {value}
      </span>
    </div>
  );
}
