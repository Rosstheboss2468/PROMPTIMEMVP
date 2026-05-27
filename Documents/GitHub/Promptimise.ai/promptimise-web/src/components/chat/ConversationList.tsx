'use client';

import { useEffect, useState } from "react";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";

type ConversationItem = {
  id: string;
  title: string;
  updatedAt: string;
};

interface ConversationListProps {
  selectedId: string | null;
  onSelect: (id: string) => void;
  onNew: (id: string) => void;
}

export function ConversationList({
  selectedId,
  onSelect,
  onNew,
}: ConversationListProps) {
  const [conversations, setConversations] = useState<ConversationItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const load = async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await fetch("/api/conversations");
      if (!res.ok) {
        const payload = await res.json().catch(() => null);
        throw new Error(payload?.error || "Failed to load conversations");
      }
      const data = await res.json();
      setConversations(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to load conversations");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    load();
  }, []);

  const handleDelete = async (id: string) => {
    try {
      const res = await fetch(`/api/conversations/${id}`, { method: "DELETE" });
      if (!res.ok) {
        const payload = await res.json().catch(() => null);
        throw new Error(payload?.error || "Failed to delete conversation");
      }
      setConversations((prev) => prev.filter((c) => c.id !== id));
      if (selectedId === id && conversations.length > 0) {
        onSelect(conversations[0]?.id ?? null);
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to delete conversation");
    }
  };

  const handleNew = async () => {
    try {
      const res = await fetch("/api/conversations", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({}),
      });
      if (!res.ok) {
        const payload = await res.json().catch(() => null);
        throw new Error(payload?.error || "Failed to create conversation");
      }
      const data = await res.json();
      const item = {
        id: data.id,
        title: data.title ?? "New chat",
        updatedAt: new Date().toISOString(),
      };
      setConversations((prev) => [item, ...prev]);
      onNew(item.id);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to create conversation");
    }
  };

  return (
    <aside className="flex w-full flex-col border-r bg-white/80 sm:w-80">
      <div className="flex items-center justify-between border-b px-4 py-3">
        <h2 className="text-sm font-semibold text-foreground">Conversations</h2>
        <Button size="sm" onClick={handleNew}>
          New
        </Button>
      </div>

      {error && (
        <div className="px-4 py-3 text-xs text-red-600">
          {error}{" "}
          <button
            type="button"
            className="text-red-700 underline"
            onClick={load}
          >
            Retry
          </button>
        </div>
      )}

      <div className="flex-1 overflow-y-auto">
        {loading ? (
          <div className="px-4 py-6 text-sm text-muted-foreground">Loading...</div>
        ) : conversations.length === 0 ? (
          <div className="px-4 py-6 text-sm text-muted-foreground">
            No conversations yet.
          </div>
        ) : (
          <ul className="space-y-1 px-2 py-3">
            {conversations.map((conv) => (
              <li
                key={conv.id}
                className={cn(
                  "group flex items-center justify-between rounded-lg px-3 py-2 text-sm transition",
                  selectedId === conv.id
                    ? "bg-primary/10 text-primary"
                    : "hover:bg-muted",
                )}
              >
                <button
                  type="button"
                  className="flex-1 text-left"
                  onClick={() => onSelect(conv.id)}
                >
                  <div className="line-clamp-1 font-semibold">{conv.title}</div>
                  <div className="text-xs text-muted-foreground">
                    {new Date(conv.updatedAt).toLocaleString()}
                  </div>
                </button>
                <button
                  type="button"
                  className="text-xs text-muted-foreground opacity-0 transition group-hover:opacity-100"
                  onClick={() => handleDelete(conv.id)}
                  aria-label="Delete conversation"
                >
                  ✕
                </button>
              </li>
            ))}
          </ul>
        )}
      </div>
    </aside>
  );
}
