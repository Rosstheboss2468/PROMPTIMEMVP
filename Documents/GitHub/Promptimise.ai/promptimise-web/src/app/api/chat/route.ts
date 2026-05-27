import { auth } from "@clerk/nextjs/server";
import Anthropic from "@anthropic-ai/sdk";
import OpenAI from "openai";
import { NextResponse } from "next/server";
import { supabaseAdmin } from "@/lib/supabase";
import { currentPeriod, incrementUsage } from "@/lib/usage";

const anthropic = new Anthropic({
  apiKey: process.env.ANTHROPIC_API_KEY,
});
const openaiApiKey = process.env.OPENAI_API_KEY;

type ChatRequestBody = {
  message?: string;
  conversationId?: string | null;
  provider?: {
    vendor?: "anthropic" | "openai";
    model?: string;
  };
};

const MODEL = "claude-3-5-sonnet-20241022";
const FREE_TIER_LIMIT = 50;

export async function POST(req: Request) {
  try {
    const { userId } = await auth();

    if (!userId) {
      return NextResponse.json({ error: "Unauthorized" }, { status: 401 });
    }

    if (!supabaseAdmin) {
      return NextResponse.json(
        { error: "Supabase service role key is missing" },
        { status: 500 },
      );
    }

    const internalUserId = await getInternalUserId(userId);

    // Check free tier message limit (count user messages only)
    const { start, end } = currentPeriod();
    const { data: usageRow, error: usageError } = await supabaseAdmin
      .from("usage")
      .select("message_count")
      .eq("user_id", internalUserId)
      .gte("period_start", start)
      .lt("period_end", end)
      .maybeSingle();

    if (usageError) {
      console.error("Failed to fetch usage", usageError);
      return NextResponse.json(
        { error: "Failed to fetch usage" },
        { status: 500 },
      );
    }

    if ((usageRow?.message_count ?? 0) >= FREE_TIER_LIMIT) {
      return NextResponse.json(
        { error: "Free tier limit reached (50 messages/month)" },
        { status: 402 },
      );
    }

    const {
      message,
      conversationId: incomingConversationId,
      provider,
    }: ChatRequestBody =
      await req.json();

    if (!message || typeof message !== "string") {
      return NextResponse.json(
        { error: "A message string is required" },
        { status: 400 },
      );
    }

    // Ensure we have a conversation
    let conversationId = incomingConversationId ?? null;

    if (!conversationId) {
      const { data, error } = await supabaseAdmin
        .from("conversations")
        .insert({
          user_id: internalUserId,
          title: generateTitle(message),
        })
        .select("id")
        .single();

      if (error || !data) {
        console.error("Failed to create conversation", error);
        return NextResponse.json(
          { error: "Failed to create conversation" },
          { status: 500 },
        );
      }

      conversationId = data.id;
    }

    // Save the user message
    const { error: userMessageError } = await supabaseAdmin
      .from("messages")
      .insert({
        conversation_id: conversationId,
        role: "user",
        content: message,
      });

    if (userMessageError) {
      console.error("Failed to save user message", userMessageError);
      return NextResponse.json(
        { error: "Failed to save message" },
        { status: 500 },
      );
    }

    // Increment usage for user message (approx tokens on user content)
    await incrementUsage(internalUserId, {
      messages: 1,
      tokens: estimateTokens(message),
    }).catch((err) => console.error("Usage increment failed", err));

    // Load conversation history (excluding the assistant reply we're about to stream)
    const { data: history, error: historyError } = await supabaseAdmin
      .from("messages")
      .select("role, content, created_at")
      .eq("conversation_id", conversationId)
      .order("created_at", { ascending: true });

    if (historyError) {
      console.error("Failed to fetch history", historyError);
      return NextResponse.json(
        { error: "Failed to load conversation history" },
        { status: 500 },
      );
    }

    const claudeMessages =
      history?.map((item) => ({
        role: item.role as "user" | "assistant",
        content: item.content,
      })) ?? [];

    const vendor = provider?.vendor ?? "anthropic";
    const model =
      provider?.model ?? (vendor === "openai" ? "gpt-4o-mini" : MODEL);

    const encoder = new TextEncoder();
    let fullText = "";

    const readable =
      vendor === "openai"
        ? streamOpenAI({
            model,
            messages: claudeMessages,
            encoder,
            onText: (chunk) => {
              fullText += chunk;
            },
            onComplete: () =>
              persistAssistantMessage({
                conversationId,
                content: fullText,
                metadata: { provider: vendor, model },
                incomingConversationId,
                titleSource: message,
                internalUserId,
              }),
          })
        : streamAnthropic({
            model,
            messages: claudeMessages,
            encoder,
            onText: (chunk) => {
              fullText += chunk;
            },
            onComplete: () =>
              persistAssistantMessage({
                conversationId,
                content: fullText,
                metadata: { provider: vendor, model },
                incomingConversationId,
                titleSource: message,
                internalUserId,
              }),
          });

    return new Response(await readable, {
      headers: {
        "Content-Type": "text/plain; charset=utf-8",
        "Transfer-Encoding": "chunked",
        "x-conversation-id": conversationId,
      },
    });
  } catch (error) {
    console.error("Chat endpoint error", error);
    return NextResponse.json(
      { error: "Failed to process chat request" },
      { status: 500 },
    );
  }
}

function generateTitle(text: string) {
  const cleaned = text.replace(/\s+/g, " ").trim();
  return cleaned.length > 60 ? `${cleaned.slice(0, 57)}...` : cleaned || "New chat";
}

function estimateTokens(text: string) {
  if (!text) return 0;
  return Math.max(1, Math.ceil(text.length / 4));
}

async function getInternalUserId(clerkUserId: string) {
  if (!supabaseAdmin) {
    throw new Error("Supabase service role key is missing");
  }
  const { data, error } = await supabaseAdmin
    .from("users")
    .select("id")
    .eq("clerk_id", clerkUserId)
    .single();

  if (error || !data) {
    throw new Error("User not found in Supabase for the provided Clerk ID");
  }

  return data.id;
}

function streamAnthropic({
  model,
  messages,
  encoder,
  onText,
  onComplete,
}: {
  model: string;
  messages: { role: "user" | "assistant"; content: string }[];
  encoder: TextEncoder;
  onText: (chunk: string) => void;
  onComplete: () => Promise<void>;
}) {
  return (async () => {
    const stream = await anthropic.messages.create({
      model,
      max_tokens: 800,
      temperature: 0.2,
      stream: true,
      messages,
    });

    return new ReadableStream({
      async start(controller) {
        try {
          for await (const event of stream) {
            if (
              event.type === "content_block_delta" &&
              event.delta.type === "text_delta"
            ) {
              onText(event.delta.text);
              controller.enqueue(encoder.encode(event.delta.text));
            }
          }
        } catch (err) {
          console.error("Anthropic stream error", err);
          controller.error(err);
          return;
        } finally {
          controller.close();
          await onComplete();
        }
      },
    });
  })();
}

function streamOpenAI({
  model,
  messages,
  encoder,
  onText,
  onComplete,
}: {
  model: string;
  messages: { role: "user" | "assistant"; content: string }[];
  encoder: TextEncoder;
  onText: (chunk: string) => void;
  onComplete: () => Promise<void>;
}) {
  return (async () => {
    if (!openaiApiKey) {
      throw new Error("Missing OPENAI_API_KEY");
    }
    const client = new OpenAI({ apiKey: openaiApiKey });
    const stream = await client.chat.completions.create({
      model,
      messages: messages.map((m) => ({
        role: m.role,
        content: m.content,
      })),
      temperature: 0.2,
      stream: true,
    });

    return new ReadableStream({
      async start(controller) {
        try {
          for await (const chunk of stream) {
            const delta = chunk.choices[0]?.delta?.content;
            if (typeof delta === "string") {
              onText(delta);
              controller.enqueue(encoder.encode(delta));
            } else if (Array.isArray(delta)) {
              const text = delta
                .map((d) => (typeof d === "string" ? d : ""))
                .join("");
              onText(text);
              controller.enqueue(encoder.encode(text));
            }
          }
        } catch (err) {
          console.error("OpenAI stream error", err);
          controller.error(err);
          return;
        } finally {
          controller.close();
          await onComplete();
        }
      },
    });
  })();
}

async function persistAssistantMessage({
  conversationId,
  content,
  metadata,
  incomingConversationId,
  titleSource,
  internalUserId,
}: {
  conversationId: string;
  content: string;
  metadata: Record<string, unknown>;
  incomingConversationId: string | null;
  titleSource: string;
  internalUserId: string;
}) {
  if (!content) return;
  if (!supabaseAdmin) return;

  const { error: assistantMessageError } = await supabaseAdmin
    .from("messages")
    .insert({
      conversation_id: conversationId,
      role: "assistant",
      content,
      metadata,
    });

  if (assistantMessageError) {
    console.error("Failed to save assistant message", assistantMessageError);
  }

  const updates: Record<string, string> = {
    updated_at: new Date().toISOString(),
  };

  if (!incomingConversationId) {
    updates.title = generateTitle(titleSource);
  }

  const { error: updateError } = await supabaseAdmin
    .from("conversations")
    .update(updates)
    .eq("id", conversationId);

  if (updateError) {
    console.error("Failed to update conversation", updateError);
  }

  await incrementUsage(internalUserId, {
    tokens: estimateTokens(content),
  }).catch((err) => console.error("Usage increment failed", err));
}
