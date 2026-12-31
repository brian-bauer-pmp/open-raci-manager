import { useEffect, useState } from "react";
import { api, MatrixSummary } from "./api/client";

/**
 * Cycle-1 scaffold only: health probe + matrix list shell.
 * No RACI editing UI — that is M04 scope (see P12 addendum).
 */
export default function App() {
  const [status, setStatus] = useState<string>("checking…");
  const [matrices, setMatrices] = useState<MatrixSummary[]>([]);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    api
      .health()
      .then((h) => setStatus(h.status))
      .catch(() => setStatus("unreachable"));
    api
      .listMatrices()
      .then((r) => setMatrices(r.items))
      .catch((e: Error) => setError(e.message));
  }, []);

  return (
    <main className="shell">
      <h1>Open RACI Manager</h1>
      <p>
        API status: <strong>{status}</strong>
      </p>
      {error && (
        <p role="alert" className="muted">
          {error}
        </p>
      )}
      <section aria-labelledby="matrices-heading">
        <h2 id="matrices-heading">Matrices</h2>
        {matrices.length === 0 ? (
          <p className="muted">No matrices visible to this account.</p>
        ) : (
          <ul>
            {matrices.map((m) => (
              <li key={m.id}>
                {m.name} <span className="muted">({m.status})</span>
              </li>
            ))}
          </ul>
        )}
      </section>
    </main>
  );
}
