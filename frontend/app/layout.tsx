import { ClerkProvider } from "@clerk/nextjs";
import type { Metadata } from "next";

import { AppShell } from "@/components/layout/app-shell";
import "./globals.css";

export const metadata: Metadata = {
  title: "FraudGuard AI",
  description: "An Agentic AI Platform for Real-Time Financial Fraud Investigation"
};

const clerkPublishableKey = process.env.NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY;

export default function RootLayout({ children }: { children: React.ReactNode }) {
  const document = (
    <html lang="en">
      <body>
        <AppShell clerkEnabled={Boolean(clerkPublishableKey)}>{children}</AppShell>
      </body>
    </html>
  );

  if (!clerkPublishableKey) {
    return document;
  }

  return (
    <ClerkProvider publishableKey={clerkPublishableKey}>
      {document}
    </ClerkProvider>
  );
}
