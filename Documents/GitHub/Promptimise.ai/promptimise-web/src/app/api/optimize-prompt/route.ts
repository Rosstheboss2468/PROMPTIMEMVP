import { auth } from "@clerk/nextjs/server";
import Anthropic from "@anthropic-ai/sdk";
import { NextResponse } from "next/server";
import { incrementUsage } from "@/lib/usage";
import { supabaseAdmin } from "@/lib/supabase";

const anthropic = new Anthropic({
  apiKey: process.env.ANTHROPIC_API_KEY,
});

export async function POST(req: Request) {
  const { userId } = await auth();

  if (!userId) {
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });
  }

  try {
    const { prompt } = await req.json();

    if (!prompt || typeof prompt !== "string") {
      return NextResponse.json(
        { error: "Prompt is required" },
        { status: 400 },
      );
    }

    const message = await anthropic.messages.create({
      model: "claude-3-5-sonnet-20241022",
      max_tokens: 600,
      temperature: 0.2,
      messages: [
        {
          role: "user",
          content: `You are a prompt engineering expert. Improve the following prompt for clarity, completeness, and safety. Return only the improved prompt, nothing else.\n\nPrompt: ${prompt}`,
        },
      ],
    });

    const optimizedPrompt =
      message.content[0]?.type === "text" ? message.content[0].text : "";

    const internalUserId = await getInternalUserId(userId);

    await incrementUsage(internalUserId, {
      optimizations: 1,
      tokens: estimateTokens(prompt) + estimateTokens(optimizedPrompt),
    }).catch((err) => console.error("Usage increment failed", err));

    return NextResponse.json({
      optimizedPrompt,
      original: prompt,
    });
  } catch (error) {
    console.error("Optimize prompt error:", error);
    return NextResponse.json(
      { error: "Failed to optimize prompt" },
      { status: 500 },
    );
  }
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
