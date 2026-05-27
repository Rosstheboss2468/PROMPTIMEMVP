"use client";

import { useState } from "react";
import Link from "next/link";

export default function Home() {
  const [input, setInput] = useState("");
  const [result, setResult] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function refine() {
    if (!input.trim()) return;

    setLoading(true);
    setError("");
    setResult("");

    try {
      const res = await fetch("/api/refine", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ prompt: input }),
      });

      const data = await res.json();

      if (!res.ok) {
        throw new Error(data.error || "Unknown error");
      }

      setResult(data.improved);
    } catch (err: any) {
      setError(err.message || "Something went wrong");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="min-h-screen bg-black text-white p-10 flex flex-col items-center">
      <div className="w-full max-w-3xl flex justify-between items-center mb-8">
        <h1 className="text-4xl font-bold">Promptime.ai</h1>
        <Link
          href="/signup"
          className="px-4 py-2 rounded bg-blue-600 hover:bg-blue-500 font-medium transition-colors"
        >
          Sign Up
        </Link>
      </div>
      <p className="text-gray-300 mb-10">
        Enter a rough prompt. We&apos;ll optimise it.
      </p>

      <div className="w-full max-w-3xl">
        <textarea
          className="w-full h-40 bg-black border border-gray-600 p-4 rounded text-white"
          placeholder="Type your rough prompt here..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
        />

        <button
          onClick={refine}
          disabled={loading || !input.trim()}
          className={
            "mt-4 px-6 py-2 rounded bg-blue-600 hover:bg-blue-500 font-bold" +
            (loading ? " opacity-50 cursor-wait" : "")
          }
        >
          {loading ? "Optimising..." : "Optimise Prompt"}
        </button>

        {error && (
          <p className="mt-4 text-red-400">{error}</p>
        )}

        {result && (
          <pre className="mt-8 whitespace-pre-wrap bg-gray-900 border border-gray-700 p-4 rounded">
            {result}
          </pre>
        )}
      </div>
    </main>
  );
}
