import { LandingHero } from "../components/landing-hero";
import { getWorkspaces } from "../lib/api";

export const dynamic = "force-dynamic";

export default async function HomePage() {
  const workspaces = await getWorkspaces();
  return <LandingHero workspaces={workspaces} />;
}

