async function handle<T>(r: Response): Promise<T> {
  const j: unknown = await r.json().catch(() => ({}))
  if (!r.ok) {
    const detail = (j as { detail?: unknown }).detail
    throw new Error(typeof detail === 'string' ? detail : r.statusText)
  }
  return j as T
}

export const get = <T>(path: string): Promise<T> => fetch(path).then((r) => handle<T>(r))

export const post = <T>(path: string, body: unknown): Promise<T> =>
  fetch(path, {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify(body),
  }).then((r) => handle<T>(r))

export const errMsg = (e: unknown): string => (e instanceof Error ? e.message : String(e))
