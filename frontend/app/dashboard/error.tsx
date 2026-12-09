"use client";

export default function WorkspaceError({ retry }: { retry: () => void }) {
  return <main className="center-card">
    <h1>Could not load your learner space</h1>
    <p>Try again to reopen your saved profile.</p>
    <button onClick={retry}>Try again</button>
  </main>;
}
