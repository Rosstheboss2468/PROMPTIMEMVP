import { NextResponse } from "next/server";
import Stripe from "stripe";
import { supabaseAdmin } from "@/lib/supabase";

const stripeWebhookSecret = process.env.STRIPE_WEBHOOK_SECRET;
const stripeSecretKey = process.env.STRIPE_SECRET_KEY;

if (stripeSecretKey) {
  // noop, validated in handler
}

export async function POST(req: Request) {
  if (!stripeWebhookSecret || !stripeSecretKey) {
    console.error("Missing Stripe webhook or secret key envs");
    return NextResponse.json(
      { error: "Missing Stripe configuration" },
      { status: 500 },
    );
  }

  const stripe = new Stripe(stripeSecretKey, { apiVersion: "2022-11-15" });

  const signature = req.headers.get("stripe-signature");
  if (!signature) {
    return NextResponse.json({ error: "Missing signature" }, { status: 400 });
  }

  const payload = await req.text();

  let event: Stripe.Event;
  try {
    event = stripe.webhooks.constructEvent(
      payload,
      signature,
      stripeWebhookSecret,
    );
  } catch (err) {
    console.error("Stripe signature verification failed", err);
    return NextResponse.json({ error: "Invalid signature" }, { status: 400 });
  }

  try {
    switch (event.type) {
      case "checkout.session.completed": {
    const session = event.data.object as Stripe.Checkout.Session;
    await upsertSubscriptionFromSession(session);
    break;
  }
      case "customer.subscription.updated":
      case "customer.subscription.created":
      case "customer.subscription.deleted": {
        const subscription =
          event.data.object as Stripe.Subscription;
        await upsertSubscriptionFromSubscription(subscription);
        break;
      }
      default:
        break;
    }
  } catch (err) {
    console.error("Stripe webhook handler error", err);
    return NextResponse.json({ error: "Webhook handling failed" }, { status: 500 });
  }

  return NextResponse.json({ received: true });
}

async function upsertSubscriptionFromSession(session: Stripe.Checkout.Session) {
  const subscriptionId = session.subscription;
  const priceId = session.line_items?.data?.[0]?.price?.id ?? null;
  const clerkUserId = session.metadata?.clerkUserId ?? null;
  const customerId = typeof session.customer === "string" ? session.customer : null;

  if (!subscriptionId || typeof subscriptionId !== "string") {
    console.warn("No subscription id on checkout session");
    return;
  }

  const subscription = await fetchSubscription(subscriptionId);
  if (!subscription) return;

  await upsertSubscription({
    subscriptionId,
    priceId,
    clerkUserId,
    status: subscription.status,
    currentPeriodEnd: subscription.current_period_end
      ? new Date(subscription.current_period_end * 1000).toISOString()
      : null,
    customerId,
  });
}

async function upsertSubscriptionFromSubscription(
  subscription: Stripe.Subscription,
) {
  const priceId =
    subscription.items.data[0]?.price?.id ?? null;
  const clerkUserId = subscription.metadata?.clerkUserId ?? null;

  await upsertSubscription({
    subscriptionId: subscription.id,
    priceId,
    clerkUserId,
    status: subscription.status,
    currentPeriodEnd: subscription.current_period_end
      ? new Date(subscription.current_period_end * 1000).toISOString()
      : null,
  });
}

async function fetchSubscription(id: string) {
  if (!stripeSecretKey) return null;
  const stripe = new Stripe(stripeSecretKey, { apiVersion: "2022-11-15" });
  try {
    const subscription = await stripe.subscriptions.retrieve(id);
    return subscription;
  } catch (err) {
    console.error("Failed to fetch subscription", err);
    return null;
  }
}

async function upsertSubscription({
  subscriptionId,
  priceId,
  clerkUserId,
  status,
  currentPeriodEnd,
}: {
  subscriptionId: string;
  priceId: string | null;
  clerkUserId: string | null;
  status: string;
  currentPeriodEnd: string | null;
}) {
  if (!supabaseAdmin) {
    throw new Error("Supabase service role key is missing");
  }

  if (!clerkUserId) {
    console.warn("Missing clerkUserId on subscription event");
    return;
  }

  const { data: user, error: userError } = await supabaseAdmin
    .from("users")
    .select("id")
    .eq("clerk_id", clerkUserId)
    .single();

  if (userError || !user) {
    console.warn("User not found for clerkUserId", clerkUserId);
    return;
  }

  const updates: Record<string, string | null> = {
    status,
    price_id: priceId,
    current_period_end: currentPeriodEnd,
  };

  if (customerId) {
    updates["stripe_customer_id"] = customerId;
  }

  const { error } = await supabaseAdmin
    .from("subscriptions")
    .upsert({
      id: subscriptionId,
      user_id: user.id,
      ...updates,
    });

  if (error) {
    console.error("Failed to upsert subscription", error);
  }
}
