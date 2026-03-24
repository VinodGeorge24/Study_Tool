import { notFound } from "next/navigation";

import { WorkspaceShell } from "../../../components/workspace-shell";
import { getWorkspaceDetail } from "../../../lib/api";

export const dynamic = "force-dynamic";

type WorkspacePageProps = {
  params: Promise<{ workspaceId: string }>;
};

export default async function WorkspacePage({ params }: WorkspacePageProps) {
  const { workspaceId } = await params;
  const workspace = await getWorkspaceDetail(workspaceId);

  if (!workspace) {
    notFound();
  }

  return <WorkspaceShell workspace={workspace} />;
}

