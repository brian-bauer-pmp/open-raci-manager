export interface MatrixSummary {
  id: string;
  project_id: string;
  name: string;
  status: string;
  lock_version: number;
}

export interface ProblemDetails {
  type: string;
  title: string;
  status: number;
  detail?: string;
}

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(path, {
    headers: { "Content-Type": "application/json" },
    ...init,
  });
  if (!res.ok) {
    const problem = (await res.json().catch(() => null)) as ProblemDetails | null;
    throw new Error(problem?.detail ?? `Request failed (${res.status})`);
  }
  return res.json() as Promise<T>;
}

export const api = {
  health: () => request<{ status: string }>("/api/v1/health"),
  listMatrices: () =>
    request<{ items: MatrixSummary[] }>("/api/v1/matrices"),
};
