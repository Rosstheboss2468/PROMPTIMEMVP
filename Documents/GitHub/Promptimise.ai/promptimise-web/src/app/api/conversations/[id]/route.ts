import { auth } from "@clerk/nextjs/server";
import { NextResponse } from "next/server";
import { supabaseAdmin } from "@/lib/supabase";

type Params = {
  params: { id: string };
};

export async function GET(_: Request, { params }: Params) {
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

  const { data: conversation, error: convoError } = await supabaseAdmin
    .from("conversations")
    .select("id, title")
    .eq("id", params.id)
    .eq("user_id", internalUserId)
    .single();

  if (convoError || !conversation) {
    return NextResponse.json({ error: "Not found" }, { status: 404 });
  }

  const { data: messages, error: messagesError } = await supabaseAdmin
    .from("messages")
    .select("id, role, content, metadata, created_at")
    .eq("conversation_id", params.id)
    .order("created_at", { ascending: true });

  if (messagesError) {
    console.error("Failed to load messages", messagesError);
    return NextResponse.json(
      { error: "Failed to load messages" },
      { status: 500 },
    );
  }

  return NextResponse.json({
    conversation: {
      id: conversation.id,
      title: conversation.title ?? "New chat",
    },
    messages:
      messages?.map((m) => ({
        id: m.id,
        role: m.role,
        content: m.content,
        metadata: m.metadata,
        createdAt: m.created_at,
      })) ?? [],
  });
}

export async function DELETE(_: Request, { params }: Params) {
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

  // Ensure ownership
  const internalUserId = await getInternalUserId(userId);

  const { error: checkError } = await supabaseAdmin
    .from("conversations")
    .select("id")
    .eq("id", params.id)
    .eq("user_id", internalUserId)
    .single();

  if (checkError) {
    return NextResponse.json({ error: "Not found" }, { status: 404 });
  }

  const { error: messagesError } = await supabaseAdmin
    .from("messages")
    .delete()
    .eq("conversation_id", params.id);

  if (messagesError) {
    console.error("Failed to delete messages", messagesError);
    return NextResponse.json(
      { error: "Failed to delete conversation" },
      { status: 500 },
    );
  }

  const { error: convoError } = await supabaseAdmin
    .from("conversations")
    .delete()
    .eq("id", params.id)
    .eq("user_id", internalUserId);

  if (convoError) {
    console.error("Failed to delete conversation", convoError);
    return NextResponse.json(
      { error: "Failed to delete conversation" },
      { status: 500 },
    );
  }

  return NextResponse.json({ ok: true });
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
