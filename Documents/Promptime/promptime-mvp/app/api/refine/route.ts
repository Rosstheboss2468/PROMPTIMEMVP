import OpenAI from "openai";

export async function POST(req: Request) {
  try {
    const { prompt } = await req.json();

    if (!prompt || typeof prompt !== "string") {
      return new Response(
        JSON.stringify({ error: "Prompt is required" }),
        { status: 400, headers: { "Content-Type": "application/json" } }
      );
    }

    const client = new OpenAI({
      apiKey: process.env.OPENAI_API_KEY!,
    });

    const completion = await client.chat.completions.create({
      model: "gpt-4o-mini",
      messages: [
        {
          role: "system",
          content:
            "You are an expert prompt engineer. Rewrite the user's prompt so it is clear, specific, actionable, and structured to get the best possible output from any LLM. Keep the user's intent identical.",
        },
        { role: "user", content: prompt },
      ],
    });

    const improved = completion.choices[0]?.message?.content?.trim() ??
      "I'm sorry — I wasn't able to improve this prompt.";

    return new Response(
      JSON.stringify({ improved }),
      { status: 200, headers: { "Content-Type": "application/json" } }
    );
  } catch (err) {
    console.error("API error:", err);
    return new Response(
      JSON.stringify({ error: "Server error while refining prompt." }),
      { status: 500, headers: { "Content-Type": "application/json" } }
    );
  }
}
