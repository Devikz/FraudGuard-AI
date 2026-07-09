import { LandingView } from "@/components/layout/landing-view";

export const metadata = {
  title: "Sign in · FraudGuard AI"
};

export default function LoginPage() {
  const clerkEnabled = Boolean(process.env.NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY);
  return <LandingView clerkEnabled={clerkEnabled} />;
}
