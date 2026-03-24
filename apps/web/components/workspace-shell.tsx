import Link from "next/link";

import { WorkspaceDetail } from "../lib/types";
import { StatusPill } from "./status-pill";

type WorkspaceShellProps = {
  workspace: WorkspaceDetail;
};

export function WorkspaceShell({ workspace }: WorkspaceShellProps) {
  return (
    <main className="page-shell">
      <div className="workspace-header">
        <div>
          <Link className="back-link" href="/">
            Home
          </Link>
          <p className="eyebrow">Workspace</p>
          <h1>{workspace.name}</h1>
          <p className="hero-body">{workspace.description ?? "No description yet."}</p>
        </div>
        <StatusPill label="Extraction live" tone="success" />
      </div>

      <section className="workspace-layout">
        <div className="panel-card">
          <p className="panel-label">Documents</p>
          <ul className="document-list">
            {workspace.documents.map((document) => (
              <li key={document.id}>
                <div>
                  <strong>{document.filename}</strong>
                  <span>
                    {document.kind} | {document.status}
                    {document.page_count ? ` | ${document.page_count} pages` : ""}
                  </span>
                </div>
              </li>
            ))}
          </ul>
        </div>

        <div className="panel-card">
          <p className="panel-label">Extracted topics</p>
          {workspace.topics.length > 0 ? (
            <div className="topic-stack">
              {workspace.topics.map((topic) => (
                <article key={topic.id} className="topic-card">
                  <div className="topic-card__header">
                    <strong>{topic.title}</strong>
                    <span>{Math.round(topic.confidence * 100)}% confidence</span>
                  </div>
                  {topic.summary ? <p className="panel-note">{topic.summary}</p> : null}
                  <span className="topic-chip">{topic.source_document_count} source files</span>
                </article>
              ))}
            </div>
          ) : (
            <p className="panel-note">No extracted topics yet. Upload a document to populate this view.</p>
          )}
        </div>

        <div className="panel-card">
          <p className="panel-label">Grounded fact preview</p>
          {workspace.facts.length > 0 ? (
            <ul className="fact-list">
              {workspace.facts.map((fact) => (
                <li key={fact.id}>
                  <strong>{fact.content}</strong>
                  <span>
                    {fact.fact_type} | {fact.support_level}
                    {fact.document_filename ? ` | ${fact.document_filename}` : ""}
                  </span>
                </li>
              ))}
            </ul>
          ) : (
            <p className="panel-note">Fact units will appear here after extraction runs.</p>
          )}
        </div>

        <div className="panel-card">
          <p className="panel-label">Next study assets</p>
          <ul className="feature-list">
            {workspace.upcomingAssets.map((item) => (
              <li key={item}>{item}</li>
            ))}
          </ul>
        </div>

        <div className="panel-card accent-card">
          <p className="panel-label">Pipeline</p>
          <ol className="pipeline-list">
            <li>Upload and tag documents as content or sample exams.</li>
            <li>Parse source files into traceable sections.</li>
            <li>Extract facts, topics, and exam-pattern features.</li>
            <li>Generate grounded study assets with evaluation checks.</li>
          </ol>
        </div>
      </section>
    </main>
  );
}
