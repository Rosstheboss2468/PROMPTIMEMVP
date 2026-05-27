'use client';

import { useCallback, useEffect, useRef, useState } from "react";
import { useRouter, useSearchParams } from "next/navigation";
import { MessageList } from "@/components/chat/MessageList";
import { MessageInput } from "@/components/chat/MessageInput";
import { PromptOptimizerDialog } from "@/components/chat/PromptOptimiserDialogue";
import { ConversationList } from "@/components/chat/ConversationList";
import { Message } from "@/types/chat";

type Toast = { message: string; type: "error" | "success" };

const createId = () =>
  typeof crypto !== "undefined" && "randomUUID" in crypto
    ? crypto.randomUUID()
    : `${Date.now()}`;

export default function ChatPage() {
  const searchParams = useSearchParams();
  const router = useRouter();
  const initialConversation = searchParams?.get("conversationId");

  const [messages, setMessages] = useState<Message[]>([]);
  const [conversationId, setConversationId] = useState<string | null>(
    initialConversation,
  );
  const [isLoading, setIsLoading] = useState(false);
  const [isOptimizerOpen, setIsOptimizerOpen] = useState(false);
  const [promptToOptimize, setPromptToOptimize] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [toast, setToast] = useState<Toast | null>(null);
  const [isFetchingConversation, setIsFetchingConversation] = useState(false);
  const [mobileSidebarOpen, setMobileSidebarOpen] = useState(false);
  const streamAbort = useRef<AbortController | null>(null);
  const [provider, setProvider] = useState<{
    vendor: "anthropic" | "openai";
    model: string;
  }>({ vendor: "anthropic", model: "claude-3-5-sonnet-20241022" });

  const showToast = (payload: Toast) => {
    setToast(payload);
    setTimeout(() => setToast(null), 3500);
  };

  useEffect(() => {
    const stored = localStorage.getItem("promptimise-provider");
    if (stored) {
      try {
        const parsed = JSON.parse(stored);
        if (parsed?.vendor && parsed?.model) {
          setProvider(parsed);
        }
      } catch {
        // ignore
      }
    }
  }, []);

  const updateProvider = (next: { vendor: "anthropic" | "openai"; model: string }) => {
    setProvider(next);
    localStorage.setItem("promptimise-provider", JSON.stringify(next));
  };

  const loadConversation = useCallback(
    async (id: string) => {
      setIsFetchingConversation(true);
      setError(null);
      try {
        const res = await fetch(`/api/conversations/${id}`);
        if (!res.ok) {
          const payload = await res.json().catch(() => null);
          throw new Error(payload?.error || "Failed to load conversation");
        }
        const data: {
          messages: {
            id: string;
            role: "user" | "assistant" | "system";
            content: string;
            createdAt: string;
          }[];
        } = await res.json();
        setMessages(
          data.messages.map((m) => ({
            id: m.id,
            role: m.role,
            content: m.content,
            createdAt: new Date(m.createdAt),
            conversationId: id,
          })),
        );
        setConversationId(id);
        router.replace(`/chat?conversationId=${id}`);
        showToast({ message: "Conversation loaded", type: "success" });
        setMobileSidebarOpen(false);
      } catch (err) {
        setError(err instanceof Error ? err.message : "Failed to load conversation");
        showToast({
          message: err instanceof Error ? err.message : "Failed to load conversation",
          type: "error",
        });
      } finally {
        setIsFetchingConversation(false);
      }
    },
    [router],
  );

  useEffect(() => {
    if (initialConversation) {
      loadConversation(initialConversation);
    }
  }, [initialConversation, loadConversation]);

  const handleSendMessage = useCallback(
    async (content: string, originalPrompt?: string) => {
      setError(null);
      const userMessage: Message = {
        id: createId(),
        role: "user",
        content,
        optimizedPrompt: originalPrompt,
        createdAt: new Date(),
        conversationId,
      };

      const assistantId = createId();
      setMessages((prev) => [...prev, userMessage]);
      setIsLoading(true);

      const controller = new AbortController();
      streamAbort.current = controller;

      try {
        const response = await fetch("/api/chat", {
          method: "POST",
          signal: controller.signal,
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            message: content,
            conversationId,
            provider,
          }),
        });

        if (!response.ok) {
          const payload = await response.json().catch(() => null);
          throw new Error(payload?.error || "Failed to send message");
        }

        const returnedConversationId =
          response.headers.get("x-conversation-id") ?? conversationId;
        if (returnedConversationId) {
          setConversationId(returnedConversationId);
          router.replace(`/chat?conversationId=${returnedConversationId}`);
        }

        const reader = response.body?.getReader();
        const decoder = new TextDecoder();
        if (!reader) {
          throw new Error("No response stream");
        }

        let fullText = "";

        setMessages((prev) => [
          ...prev,
          {
            id: assistantId,
            role: "assistant",
            content: "",
            createdAt: new Date(),
            conversationId: returnedConversationId ?? conversationId,
          },
        ]);

        while (true) {
          const { done, value } = await reader.read();
          if (done) break;
          fullText += decoder.decode(value, { stream: true });

          setMessages((prev) =>
            prev.map((msg) =>
              msg.id === assistantId ? { ...msg, content: fullText } : msg,
            ),
          );
        }
      } catch (err: unknown) {
        const message =
          err instanceof Error ? err.message : "Something went wrong";
        console.error("Chat error", err);
        setError(message);
        showToast({ message, type: "error" });
        setMessages((prev) =>
          prev.filter((m) => m.id !== assistantId || m.role !== "assistant"),
        );
      } finally {
        setIsLoading(false);
        streamAbort.current = null;
      }
    },
    [conversationId, router, provider],
  );

  const handleOptimizePrompt = (content: string) => {
    setPromptToOptimize(content);
    setIsOptimizerOpen(true);
  };

  const handleSendOptimized = (optimizedPrompt: string, originalPrompt: string) => {
    handleSendMessage(optimizedPrompt, originalPrompt);
  };

  const handleSendOriginal = (prompt: string) => {
    handleSendMessage(prompt);
  };

  const handleStop = () => {
    streamAbort.current?.abort();
  };

  const handleNewConversation = (id: string | null) => {
    setConversationId(id);
    setMessages([]);
    if (id) {
      router.replace(`/chat?conversationId=${id}`);
    } else {
      router.replace("/chat");
    }
  };

  const handleSelectConversation = (id: string) => {
    handleNewConversation(id);
    loadConversation(id);
  };

  return (
    <>
      <div className="flex h-[calc(100vh-4rem)] flex-col sm:flex-row">
        <div
          className={`${
            mobileSidebarOpen ? "block" : "hidden"
          } w-full sm:block sm:w-80`}
        >
          <ConversationList
            selectedId={conversationId}
            onSelect={handleSelectConversation}
            onNew={(id) => handleNewConversation(id)}
          />
        </div>

        <div className="flex flex-1 flex-col">
          <div className="flex items-center justify-between border-b px-4 py-2 text-xs text-gray-500 sm:hidden">
            <div>
              {conversationId
                ? `Conversation: ${conversationId}`
                : "New conversation"}
            </div>
            <button
              type="button"
              className="rounded-md border px-3 py-1"
              onClick={() => setMobileSidebarOpen((v) => !v)}
            >
              {mobileSidebarOpen ? "Hide list" : "Show list"}
            </button>
          </div>

          {error && (
            <div
              className="mx-4 my-3 rounded-lg border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-700"
              role="alert"
              aria-live="assertive"
            >
              <div className="font-semibold">Something went wrong</div>
              <div className="mt-1 flex flex-wrap items-center gap-3">
                <span>{error}</span>
                <button
                  type="button"
                  onClick={() => setError(null)}
                  className="rounded-full bg-white/80 px-2 py-1 text-xs font-semibold text-red-700 shadow-sm ring-1 ring-red-100 hover:bg-white"
                >
                  Dismiss
                </button>
              </div>
            </div>
          )}

          <MessageList messages={messages} loading={isFetchingConversation} />

          <div className="border-t bg-white">
            <div className="flex flex-col gap-2 px-4 py-2 text-xs text-gray-500 sm:flex-row sm:items-center sm:justify-between">
              <div className="flex flex-col gap-1 sm:flex-row sm:items-center sm:gap-3">
                <span className="font-semibold text-foreground">
                  {conversationId ? `Conversation: ${conversationId}` : "New conversation"}
                </span>
                <div className="flex items-center gap-2">
                  <label className="text-[11px] uppercase tracking-wide text-muted-foreground">
                    Model
                  </label>
                  <select
                    className="rounded-md border px-2 py-1 text-xs shadow-sm"
                    value={`${provider.vendor}:${provider.model}`}
                    onChange={(e) => {
                      const [vendor, model] = e.target.value.split(":");
                      updateProvider({
                        vendor: vendor as "anthropic" | "openai",
                        model,
                      });
                    }}
                  >
                    <option value="anthropic:claude-3-5-sonnet-20241022">
                      Claude 3.5 Sonnet (best quality)
                    </option>
                    <option value="openai:gpt-4o-mini">
                      GPT-4o mini (lower cost)
                    </option>
                    <option value="openai:gpt-4o">
                      GPT-4o (balanced)
                    </option>
                  </select>
                </div>
              </div>
              <div className="flex items-center gap-2">
                {isLoading && (
                  <button
                    type="button"
                    onClick={handleStop}
                    className="text-red-600 hover:text-red-700"
                  >
                    Stop
                  </button>
                )}
                <button
                  type="button"
                  className="rounded-md border px-2 py-1 text-xs sm:hidden"
                  onClick={() => setMobileSidebarOpen((v) => !v)}
                >
                  {mobileSidebarOpen ? "Hide list" : "Show list"}
                </button>
              </div>
            </div>
            <MessageInput
              onSendMessage={handleSendMessage}
              onOptimizePrompt={handleOptimizePrompt}
              isLoading={isLoading}
            />
          </div>
        </div>
      </div>

      {toast && (
        <div className="fixed bottom-4 right-4 z-50 animate-fade-in rounded-lg border bg-white px-4 py-3 text-sm shadow-lg">
          <div
            className={
              toast.type === "error"
                ? "text-red-700"
                : "text-green-700"
            }
          >
            {toast.message}
          </div>
        </div>
      )}

      <PromptOptimizerDialog
        open={isOptimizerOpen}
        onOpenChange={setIsOptimizerOpen}
        originalPrompt={promptToOptimize}
        onSendOptimized={handleSendOptimized}
        onSendOriginal={handleSendOriginal}
      />
    </>
  );
}
