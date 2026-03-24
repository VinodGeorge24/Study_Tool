import Link from "next/link";

import { WorkspaceSummary } from "../lib/types";
import { StatusPill } from "./status-pill";

type LandingHeroProps = {
  workspaces: WorkspaceSummary[];
};

export function LandingHero({ workspaces }: LandingHeroProps) {
  return (
    <main className="page-shell">
      <section className="hero-grid">
        <div className="hero-copy">
          <StatusPill label="Serious MVP foundation" tone="success" />
          <p className="eyebrow">StudyFoundry</p>
          <h1>Turn course materials and sample exams into grounded study tools.</h1>
          <p className="hero-body">
            Upload lecture notes, PDFs, slide decks, and old tests. The platform organizes them as a
            course corpus, preserves source traceability, and prepares the generation pipeline for
            flashcards, review sheets, and exam-style practice sets.
          </p>
          <div className="hero-actions">
            <Link className="primary-button" href="/workspaces/demo-bio-101">
              Open Demo Workspace
            </Link>
            <a className="secondary-link" href="http://localhost:8000/docs">
              API docs
            </a>
          </div>
        </div>
        <div className="hero-panel">
          <div className="panel-card">
            <p className="panel-label">What makes this different</p>
            <ul className="feature-list">
              <li>Documents become a structured workspace, not a loose prompt attachment.</li>
              <li>Sample exams feed a dedicated pattern-analysis subsystem.</li>
              <li>Generation is designed to carry provenance and evaluation metadata.</li>
            </ul>
          </div>
          <div className="panel-card accent-card">
            <p className="panel-label">Current foundation scope</p>
            <p className="metric-line">Upload + parse pipeline for PDF, DOCX, TXT, and PPTX</p>
            <p className="metric-line">Typed generation and evaluation interfaces</p>
            <p className="metric-line">Student-facing workflow shell</p>
          </div>
        </div>
      </section>

      <section className="workspace-section">
        <div className="section-header">
          <div>
            <p className="eyebrow">Workspaces</p>
            <h2>Course-level study containers</h2>
          </div>
          <StatusPill label={`${workspaces.length} visible`} />
        </div>
        <div className="workspace-grid">
          {workspaces.map((workspace) => (
            <Link key={workspace.id} href={`/workspaces/${workspace.id}`} className="workspace-card">
              <div className="workspace-card__header">
                <h3>{workspace.name}</h3>
                <span>{workspace.slug}</span>
              </div>
              <p>{workspace.description ?? "No description yet."}</p>
              <div className="workspace-card__meta">
                <strong>{workspace.document_count}</strong>
                <span>documents</span>
                <strong>{workspace.asset_count}</strong>
                <span>saved assets</span>
              </div>
            </Link>
          ))}
        </div>
      </section>
    </main>
  );
}

