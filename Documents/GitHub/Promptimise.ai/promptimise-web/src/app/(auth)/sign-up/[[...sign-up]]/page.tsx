"use client";

import { SignUp } from "@clerk/nextjs";

export default function SignUpPage() {
  return (
    <div className="flex min-h-screen items-center justify-center bg-background px-6 py-12">
      <div className="w-full max-w-md space-y-4 rounded-2xl border bg-card/70 p-6 shadow-sm">
        <h1 className="text-center text-2xl font-semibold text-foreground">
          Create your Promptimise account
        </h1>
        <SignUp redirectUrl="/chat" signInUrl="/sign-in" />
      </div>
    </div>
  );
}
