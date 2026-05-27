import { auth } from "@clerk/nextjs/server";
import { NextResponse } from "next/server";
import { supabaseAdmin } from "@/lib/supabase";
import { currentPeriod } from "@/lib/usage";

const FREE_TIER_LIMIT = 50;

export async function GET() {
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
  const { start, end } = currentPeriod();

  const { data, error } = await supabaseAdmin
    .from("usage")
    .select("message_count, optimization_count, tokens_used")
    .eq("user_id", internalUserId)
    .gte("period_start", start)
    .lt("period_end", end)
    .maybeSingle();

  if (error) {
    console.error("Failed to load usage", error);
    return NextResponse.json({ error: "Failed to load usage" }, { status: 500 });
  }

  return NextResponse.json({
    messageCount: data?.message_count ?? 0,
    optimizationCount: data?.optimization_count ?? 0,
    tokensUsed: data?.tokens_used ?? 0,
    limit: FREE_TIER_LIMIT,
  });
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
