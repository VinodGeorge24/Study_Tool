import { DocumentRecord, FactRecord, TopicRecord, WorkspaceDetail, WorkspaceSummary } from "./types";

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

const demoWorkspaces: WorkspaceSummary[] = [
  {
    id: "demo-bio-101",
    name: "BIO 101 Midterm",
    slug: "bio-101-midterm",
    description: "Cell biology notes, lecture slides, and two old exams.",
    created_at: new Date("2026-03-23T09:00:00Z").toISOString(),
    updated_at: new Date("2026-03-23T09:00:00Z").toISOString(),
    document_count: 6,
    asset_count: 2
  },
  {
    id: "demo-civics",
    name: "American Government Final",
    slug: "american-government-final",
    description: "Case summaries, outline packets, and sample short-answer prompts.",
    created_at: new Date("2026-03-22T17:30:00Z").toISOString(),
    updated_at: new Date("2026-03-22T17:30:00Z").toISOString(),
    document_count: 4,
    asset_count: 1
  }
];

const demoWorkspaceDetails: Record<string, WorkspaceDetail> = {
  "demo-bio-101": {
    id: "demo-bio-101",
    name: "BIO 101 Midterm",
    description: "Structured around metabolism, photosynthesis, and membrane transport.",
    topics: [
      {
        id: "topic-1",
        workspace_id: "demo-bio-101",
        title: "Photosynthesis",
        summary: "Photosynthesis captures light energy and stores it as chemical energy.",
        confidence: 0.88,
        source_document_count: 2,
        source_document_ids: ["doc-1", "doc-2"],
        created_at: new Date("2026-03-23T09:00:00Z").toISOString(),
        updated_at: new Date("2026-03-23T09:00:00Z").toISOString()
      },
      {
        id: "topic-2",
        workspace_id: "demo-bio-101",
        title: "Membrane Transport",
        summary: "Transport mechanisms determine how molecules cross the cell membrane.",
        confidence: 0.81,
        source_document_count: 1,
        source_document_ids: ["doc-1"],
        created_at: new Date("2026-03-23T09:00:00Z").toISOString(),
        updated_at: new Date("2026-03-23T09:00:00Z").toISOString()
      }
    ],
    facts: [
      {
        id: "fact-1",
        workspace_id: "demo-bio-101",
        document_id: "doc-1",
        document_filename: "lecture-04.pdf",
        fact_type: "definition",
        content: "Photosynthesis is the process by which plants convert light energy into chemical energy.",
        support_level: "direct",
        confidence: 0.84,
        source_locator: { page: 4, heading: "Page 4" },
        created_at: new Date("2026-03-23T09:00:00Z").toISOString(),
        updated_at: new Date("2026-03-23T09:00:00Z").toISOString()
      },
      {
        id: "fact-2",
        workspace_id: "demo-bio-101",
        document_id: "doc-2",
        document_filename: "lecture-05.pptx",
        fact_type: "statement",
        content: "Active transport requires energy to move molecules against their concentration gradient.",
        support_level: "direct",
        confidence: 0.79,
        source_locator: { slide: 12, heading: "Slide 12" },
        created_at: new Date("2026-03-23T09:00:00Z").toISOString(),
        updated_at: new Date("2026-03-23T09:00:00Z").toISOString()
      }
    ],
    upcomingAssets: ["Flashcards from all lecture notes", "Pattern-aligned practice exam"],
    documents: [
      { id: "doc-1", filename: "lecture-04.pdf", kind: "content", status: "ready", page_count: 22 },
      { id: "doc-2", filename: "lecture-05.pptx", kind: "content", status: "ready", page_count: 48 },
      { id: "doc-3", filename: "midterm-sample.docx", kind: "sample_exam", status: "ready", page_count: null }
    ]
  },
  "demo-civics": {
    id: "demo-civics",
    name: "American Government Final",
    description: "Built around federalism, civil liberties, and landmark cases.",
    topics: [
      {
        id: "topic-3",
        workspace_id: "demo-civics",
        title: "Federalism",
        summary: "Federalism divides authority between national and state governments.",
        confidence: 0.83,
        source_document_count: 2,
        source_document_ids: ["doc-4", "doc-5"],
        created_at: new Date("2026-03-22T17:30:00Z").toISOString(),
        updated_at: new Date("2026-03-22T17:30:00Z").toISOString()
      }
    ],
    facts: [
      {
        id: "fact-3",
        workspace_id: "demo-civics",
        document_id: "doc-4",
        document_filename: "cases.txt",
        fact_type: "definition",
        content: "Judicial review is the power of courts to assess whether laws violate the Constitution.",
        support_level: "direct",
        confidence: 0.82,
        source_locator: { paragraph: 2, heading: "Judicial review" },
        created_at: new Date("2026-03-22T17:30:00Z").toISOString(),
        updated_at: new Date("2026-03-22T17:30:00Z").toISOString()
      }
    ],
    upcomingAssets: ["Short-answer drill set", "Cumulative review sheet"],
    documents: [
      { id: "doc-4", filename: "cases.txt", kind: "content", status: "ready", page_count: null },
      { id: "doc-5", filename: "final-sample.pdf", kind: "sample_exam", status: "processing", page_count: 7 }
    ]
  }
};

async function safeFetch<T>(path: string): Promise<T | null> {
  try {
    const response = await fetch(`${API_BASE_URL}${path}`, { cache: "no-store" });
    if (!response.ok) {
      return null;
    }
    return (await response.json()) as T;
  } catch {
    return null;
  }
}

export async function getWorkspaces(): Promise<WorkspaceSummary[]> {
  const data = await safeFetch<{ items: WorkspaceSummary[] }>("/api/v1/workspaces");
  return data?.items ?? demoWorkspaces;
}

export async function getWorkspaceDetail(workspaceId: string): Promise<WorkspaceDetail | null> {
  if (demoWorkspaceDetails[workspaceId]) {
    return demoWorkspaceDetails[workspaceId];
  }

  const [workspaceData, documentData, topicData, factData] = await Promise.all([
    safeFetch<{ workspace: { id: string; name: string; description: string | null } }>(
      `/api/v1/workspaces/${workspaceId}`
    ),
    safeFetch<{ items: DocumentRecord[] }>(`/api/v1/workspaces/${workspaceId}/documents`),
    safeFetch<{ items: TopicRecord[] }>(`/api/v1/workspaces/${workspaceId}/topics`),
    safeFetch<{ items: FactRecord[] }>(`/api/v1/workspaces/${workspaceId}/facts?limit=8`)
  ]);

  if (!workspaceData) {
    return null;
  }

  return {
    id: workspaceData.workspace.id,
    name: workspaceData.workspace.name,
    description: workspaceData.workspace.description,
    topics: topicData?.items ?? [],
    facts: factData?.items ?? [],
    upcomingAssets: ["Flashcards from extracted fact units", "Sample-exam pattern analysis next"],
    documents: documentData?.items ?? []
  };
}
