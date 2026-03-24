export type WorkspaceSummary = {
  id: string;
  name: string;
  slug: string;
  description: string | null;
  created_at: string;
  updated_at: string;
  document_count: number;
  asset_count: number;
};

export type DocumentRecord = {
  id: string;
  filename: string;
  kind: "content" | "sample_exam" | "reference";
  status: "uploaded" | "processing" | "ready" | "failed";
  page_count: number | null;
};

export type TopicRecord = {
  id: string;
  workspace_id: string;
  title: string;
  summary: string | null;
  confidence: number;
  source_document_count: number;
  source_document_ids: string[];
  created_at: string;
  updated_at: string;
};

export type FactRecord = {
  id: string;
  workspace_id: string;
  document_id: string | null;
  document_filename: string | null;
  fact_type: string;
  content: string;
  support_level: "direct" | "inferred" | "weak";
  confidence: number;
  source_locator: Record<string, unknown>;
  created_at: string;
  updated_at: string;
};

export type WorkspaceDetail = {
  id: string;
  name: string;
  description: string | null;
  topics: TopicRecord[];
  facts: FactRecord[];
  upcomingAssets: string[];
  documents: DocumentRecord[];
};
