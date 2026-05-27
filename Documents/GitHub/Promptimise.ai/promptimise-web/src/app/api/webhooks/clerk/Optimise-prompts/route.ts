import { auth } from '@clerk/nextjs/server';
import Anthropic from '@anthropic-ai/sdk';
import { NextResponse } from 'next/server';

const anthropic = new Anthropic({
  apiKey: process.env.ANTHROPIC_API_KEY,
});

export async function POST(req: Request) {
  try {
    // Check authentication
    const { userId } = await auth();
    if (!userId) {
      return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });
    }

    // Get the prompt from request
    const { prompt } = await req.json();

    if (!prompt || typeof prompt !== 'string') {
      return NextResponse.json(
        { error: 'Prompt is required' },
        { status: 400 }
      );
    }

    // Call Claude to optimize the prompt
    const message = await anthropic.messages.create({
      model: 'claude-sonnet-4-20250514',
      max_tokens: 1000,
      messages: [
        {
          role: 'user',
          content: `You are a prompt engineering expert. Your job is to take a user's rough prompt and optimize it to get better results from an LLM.

Rules:
1. Make the prompt more specific and detailed
2. Add context that would help the LLM understand what's needed
3. Structure it clearly
4. Keep the core intent but improve clarity
5. Don't make it unnecessarily long - be concise but complete
6. ONLY return the optimized prompt, no explanations or meta-commentary

Original prompt: "${prompt}"

Optimized prompt:`,
        },
      ],
    });

    // Extract the optimized prompt from Claude's response
    const optimizedPrompt = message.content[0].type === 'text' 
      ? message.content[0].text 
      : '';

    return NextResponse.json({
      optimizedPrompt,
      original: prompt,
    });

  } catch (error) {
    console.error('Error optimizing prompt:', error);
    return NextResponse.json(
      { error: 'Failed to optimize prompt' },
      { status: 500 }
    );
  }
}