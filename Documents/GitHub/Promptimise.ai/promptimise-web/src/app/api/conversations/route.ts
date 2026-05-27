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

  const internalUserId = await getInternalUserId(userId);

  const { data, error } = await supabaseAdmin
    .from("conversations")
    .select("id, title, created_at, updated_at")
    .eq("user_id", internalUserId)
    .order("updated_at", { ascending: false, nullsFirst: true })
    .order("created_at", { ascending: false });

  if (error) {
    console.error("Failed to load conversations", error);
    return NextResponse.json(
      { error: "Failed to load conversations" },
      { status: 500 },
    );
  }

  return NextResponse.json(
    data?.map((conv) => ({
      id: conv.id,
      title: conv.title ?? "New chat",
      createdAt: conv.created_at,
      updatedAt: conv.updated_at ?? conv.created_at,
    })) ?? [],
  );
}

export async function POST(req: Request) {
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

  const { title } = await req.json().catch(() => ({}));

  const internalUserId = await getInternalUserId(userId);

  const { data, error } = await supabaseAdmin
    .from("conversations")
    .insert({
      user_id: internalUserId,
      title: title || "New chat",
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

  return NextResponse.json({ id: data.id, title: title || "New chat" });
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
