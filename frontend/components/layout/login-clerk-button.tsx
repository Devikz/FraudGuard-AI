"use client";

import { SignInButton } from "@clerk/nextjs";

import { Button } from "@/components/ui/button";

export function LoginClerkButton() {
  return (
    <SignInButton mode="modal">
      <Button tone="primary" className="w-full">
        Sign in to console
      </Button>
    </SignInButton>
  );
}
