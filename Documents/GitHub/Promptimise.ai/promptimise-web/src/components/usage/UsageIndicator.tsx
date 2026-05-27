'use client';

import { useEffect, useState } from "react";

type Usage = {
  messageCount: number;
  optimizationCount: number;
  tokensUsed: number;
  limit: number;
};

export function UsageIndicator() {
  const [usage, setUsage] = useState<Usage | null>(null);

  useEffect(() => {
    const load = async () => {
      try {
        const res = await fetch("/api/usage");
        if (!res.ok) return;
        const data = await res.json();
        setUsage(data);
      } catch {
        // silent failure for header badge
      }
    };
    load();
  }, []);

  if (!usage) return null;

  const pct = Math.min(
    100,
    Math.round((usage.messageCount / usage.limit) * 100),
  );

  return (
    <div className="flex items-center gap-2 rounded-full border px-3 py-1 text-xs text-muted-foreground">
      <div className="flex items-center gap-1">
        <span className="text-primary">●</span>
        {usage.messageCount}/{usage.limit} msgs
      </div>
      <div className="h-2 w-20 overflow-hidden rounded-full bg-muted">
        <div
          className="h-full rounded-full bg-primary"
          style={{ width: `${pct}%` }}
        />
      </div>
    </div>
  );
}
