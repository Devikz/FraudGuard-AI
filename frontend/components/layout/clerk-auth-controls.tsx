"use client";

import { SignInButton, UserButton, useUser } from "@clerk/nextjs";

import { Button } from "@/components/ui/button";

export function ClerkAuthControls() {
  const { isLoaded, isSignedIn } = useUser();

  if (isLoaded && isSignedIn) {
    return <UserButton />;
  }

  return (
    <SignInButton mode="modal">
      <Button tone="primary">Sign in</Button>
    </SignInButton>
  );
}
