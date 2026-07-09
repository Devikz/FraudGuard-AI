import { LandingView } from "@/components/layout/landing-view";

export default function HomePage() {
  const clerkEnabled = Boolean(process.env.NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY);
  return <LandingView clerkEnabled={clerkEnabled} />;
}
