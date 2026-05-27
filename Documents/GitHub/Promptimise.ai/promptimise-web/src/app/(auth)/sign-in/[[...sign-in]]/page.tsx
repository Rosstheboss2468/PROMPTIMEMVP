"use client";

import { SignIn } from "@clerk/nextjs";

export default function SignInPage() {
  return (
    <div className="flex min-h-screen items-center justify-center bg-background px-6 py-12">
      <div className="w-full max-w-md space-y-4 rounded-2xl border bg-card/70 p-6 shadow-sm">
        <h1 className="text-center text-2xl font-semibold text-foreground">
          Welcome back to Promptimise
        </h1>
        <SignIn redirectUrl="/chat" signUpUrl="/sign-up" />
      </div>
    </div>
  );
}
