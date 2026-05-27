# Promptimise Web

Next.js 15 (App Router, TypeScript, Tailwind, shadcn/ui) SaaS with Clerk auth, Supabase persistence, Stripe-ready, and Anthropic/OpenAI integration for prompt optimization.

## Quick Start
1. Install deps: `npm install`
2. Copy env template: `.env.local` (already added) and fill keys.
3. Run dev: `npm run dev` then open http://localhost:3000

## Environment Variables
Fill `.env.local`:
- Clerk: `NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY`, `CLERK_SECRET_KEY`, sign-in/up URLs already set.
- Supabase: `NEXT_PUBLIC_SUPABASE_URL`, `NEXT_PUBLIC_SUPABASE_ANON_KEY`, `SUPABASE_SERVICE_ROLE_KEY` (required for server actions).
- Stripe: `NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY`, `STRIPE_SECRET_KEY`, `STRIPE_WEBHOOK_SECRET`, `STRIPE_PRICE_ID_PRO`.
- LLM: `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`.
- App: `NEXT_PUBLIC_APP_URL`, `NODE_ENV`.

## Data Model (expected Supabase tables)
- `users`: id, clerk_id, email, first_name, last_name, profile_image_url, subscription_tier, created_at, updated_at.
- `conversations`: id, user_id, title, project_id (nullable), created_at, updated_at.
- `messages`: id, conversation_id, role ("user" | "assistant" | "system"), content, metadata (json), created_at, updated_at.
- `usage`: id, user_id, message_count, optimization_count, tokens_used, period_start, period_end, created_at.
- `projects` and `subscriptions` tables reserved for future use (types present).

## Key Features & Flows
- Auth: Clerk middleware protects all routes except `/`, `/sign-in`, `/sign-up`, `/api/webhooks/*`.
- Landing: `/` redirects signed-in users to `/chat`.
- Chat: `/chat`
  - Sidebar conversation list (load, delete, new) via `/api/conversations`.
  - Streaming Anthropic Claude replies via `/api/chat` with Supabase persistence.
  - Prompt optimizer dialog calls `/api/optimize-prompt`.
  - URL sync: `?conversationId=` loads selected conversation.
  - Stop button aborts in-flight stream.
- Projects: `/projects` lists conversations with open/delete/create actions.
- Usage badge: header shows free-tier progress (50 msgs/month) from `/api/usage`.

## API Endpoints
- `POST /api/chat`: { message, conversationId? } → streams text. Persists messages, updates conversation, enforces free tier (50 msgs/mo), adds usage tokens (estimated).
- `POST /api/optimize-prompt`: { prompt } → returns optimizedPrompt, increments optimization/tokens.
- `GET /api/conversations`: list user conversations.
- `POST /api/conversations`: create a conversation (returns id).
- `GET /api/conversations/[id]`: get conversation + messages.
- `DELETE /api/conversations/[id]`: delete conversation and messages.
- `GET /api/usage`: returns usage metrics + free-tier limit.
- Clerk webhooks under `/api/webhooks/clerk/*` sync users to Supabase (requires `CLERK_WEBHOOK_SECRET`).

## Usage Tracking
- Free tier: 50 messages/month enforced in `/api/chat`.
- Usage table tracks `message_count`, `optimization_count`, `tokens_used` (approximate tokens = chars/4).
- Period = current calendar month (UTC).

## Tailwind & UI
- Tailwind 3 + shadcn (New York, Zinc, CSS variables). Components under `src/components/ui`.
- Global styles: `src/app/globals.css`. Tailwind config: `tailwind.config.ts`.

## Running Checks
- Lint: `npm run lint`
- Dev: `npm run dev`
- Build: `npm run build`

## Known/likely gaps to verify
- Supabase schema must match the expected columns; run migrations or adjust `supabase.ts` typings accordingly.
- `SUPABASE_SERVICE_ROLE_KEY` is required for API routes that write to DB; without it, chat/usage endpoints will 500.
- Anthropic streaming requires `ANTHROPIC_API_KEY`; ensures model `claude-3-5-sonnet-20241022` is available on the account.
- Stripe is not wired yet (keys placeholders).
- OpenAI SDK is installed but unused (future work).

