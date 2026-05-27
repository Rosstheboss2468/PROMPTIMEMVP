"use client";

import { useState } from "react";
import Link from "next/link";

export default function SignUp() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState(false);

  async function handleSignUp(e: React.FormEvent) {
    e.preventDefault();
    setError("");
    setSuccess(false);

    if (!email || !password || !confirmPassword) {
      setError("All fields are required");
      return;
    }

    if (password !== confirmPassword) {
      setError("Passwords do not match");
      return;
    }

    if (password.length < 6) {
      setError("Password must be at least 6 characters");
      return;
    }

    setLoading(true);

    try {
      const res = await fetch("/api/signup", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password }),
      });

      const data = await res.json();

      if (!res.ok) {
        throw new Error(data.error || "Sign up failed");
      }

      setSuccess(true);
      setEmail("");
      setPassword("");
      setConfirmPassword("");
    } catch (err: any) {
      setError(err.message || "Something went wrong");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="min-h-screen bg-black text-white p-10 flex flex-col items-center justify-center">
      <div className="w-full max-w-md">
        <h1 className="text-4xl font-bold mb-2 text-center">Sign Up</h1>
        <p className="text-gray-300 mb-8 text-center">
          Create your Promptime.ai account
        </p>

        {success ? (
          <div className="bg-green-900 border border-green-700 p-4 rounded mb-4">
            <p className="text-green-300">
              Account created successfully! You can now sign in.
            </p>
          </div>
        ) : (
          <form onSubmit={handleSignUp} className="space-y-4">
            <div>
              <label htmlFor="email" className="block text-sm font-medium mb-2">
                Email
              </label>
              <input
                id="email"
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                className="w-full bg-black border border-gray-600 p-3 rounded text-white focus:outline-none focus:border-blue-500"
                placeholder="your@email.com"
                disabled={loading}
              />
            </div>

            <div>
              <label
                htmlFor="password"
                className="block text-sm font-medium mb-2"
              >
                Password
              </label>
              <input
                id="password"
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                className="w-full bg-black border border-gray-600 p-3 rounded text-white focus:outline-none focus:border-blue-500"
                placeholder="At least 6 characters"
                disabled={loading}
              />
            </div>

            <div>
              <label
                htmlFor="confirmPassword"
                className="block text-sm font-medium mb-2"
              >
                Confirm Password
              </label>
              <input
                id="confirmPassword"
                type="password"
                value={confirmPassword}
                onChange={(e) => setConfirmPassword(e.target.value)}
                className="w-full bg-black border border-gray-600 p-3 rounded text-white focus:outline-none focus:border-blue-500"
                placeholder="Confirm your password"
                disabled={loading}
              />
            </div>

            {error && (
              <p className="text-red-400 text-sm">{error}</p>
            )}

            <button
              type="submit"
              disabled={loading}
              className={
                "w-full mt-6 px-6 py-3 rounded bg-blue-600 hover:bg-blue-500 font-bold transition-colors" +
                (loading ? " opacity-50 cursor-wait" : "")
              }
            >
              {loading ? "Creating Account..." : "Sign Up"}
            </button>
          </form>
        )}

        <p className="mt-6 text-center text-gray-400">
          Already have an account?{" "}
          <Link href="/" className="text-blue-500 hover:text-blue-400">
            Go back
          </Link>
        </p>
      </div>
    </main>
  );
}

