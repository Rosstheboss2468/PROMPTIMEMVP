import { auth } from "@clerk/nextjs/server";
import { NextResponse } from "next/server";
import { supabaseAdmin } from "@/lib/supabase";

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

  const { data: user, error: userError } = await supabaseAdmin
    .from("users")
    .select("id")
    .eq("clerk_id", userId)
    .single();

  if (userError || !user) {
    return NextResponse.json({ error: "User not found" }, { status: 404 });
  }

  const { data: subscription, error: subError } = await supabaseAdmin
    .from("subscriptions")
    .select("status, price_id, current_period_end")
    .eq("user_id", user.id)
    .maybeSingle();

  if (subError) {
    console.error("Failed to fetch subscription", subError);
    return NextResponse.json(
      { error: "Failed to fetch subscription" },
      { status: 500 },
    );
  }

  return NextResponse.json({
    status: subscription?.status ?? null,
    priceId: subscription?.price_id ?? null,
    currentPeriodEnd: subscription?.current_period_end ?? null,
  });
}
