import { supabaseAdmin } from "./supabase";

type UsageDelta = {
  messages?: number;
  optimizations?: number;
  tokens?: number;
};

export function currentPeriod() {
  const now = new Date();
  const start = new Date(Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), 1));
  const end = new Date(
    Date.UTC(now.getUTCFullYear(), now.getUTCMonth() + 1, 1),
  );
  return {
    start: start.toISOString(),
    end: end.toISOString(),
  };
}

export async function incrementUsage(userId: string, delta: UsageDelta) {
  if (!supabaseAdmin) {
    throw new Error("Supabase service role key is missing");
  }

  const { start, end } = currentPeriod();

  const { data: existing, error: fetchError } = await supabaseAdmin
    .from("usage")
    .select("*")
    .eq("user_id", userId)
    .gte("period_start", start)
    .lt("period_end", end)
    .limit(1)
    .maybeSingle();

  if (fetchError) {
    throw fetchError;
  }

  const messageCount = (existing?.message_count ?? 0) + (delta.messages ?? 0);
  const optimizationCount =
    (existing?.optimization_count ?? 0) + (delta.optimizations ?? 0);
  const tokensUsed = (existing?.tokens_used ?? 0) + (delta.tokens ?? 0);

  const payload = {
    user_id: userId,
    period_start: start,
    period_end: end,
    message_count: messageCount,
    optimization_count: optimizationCount,
    tokens_used: tokensUsed,
  };

  if (existing?.id) {
    const { error } = await supabaseAdmin
      .from("usage")
      .update(payload)
      .eq("id", existing.id);
    if (error) throw error;
  } else {
    const { error } = await supabaseAdmin.from("usage").insert(payload);
    if (error) throw error;
  }

  return { messageCount, optimizationCount, tokensUsed };
}
