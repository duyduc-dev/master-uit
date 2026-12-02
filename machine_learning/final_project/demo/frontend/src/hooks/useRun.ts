import { useState } from 'react'
import { errMsg, post } from '../api.ts'

/** POST a body to `path` and keep the typed result or the error message. */
export function useRun<T>(path: string) {
  const [res, setRes] = useState<T | null>(null)
  const [err, setErr] = useState('')
  const run = async (body: unknown) => {
    try {
      setErr('')
      setRes(await post<T>(path, body))
    } catch (e) {
      setRes(null)
      setErr(errMsg(e))
    }
  }
  return { res, err, run }
}
