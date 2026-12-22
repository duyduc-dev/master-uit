import type { ReactNode } from 'react'

export default function Note({ children }: { children: ReactNode }) {
  return <p className="note">{children}</p>
}
