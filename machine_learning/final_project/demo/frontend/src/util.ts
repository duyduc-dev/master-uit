// Group labels come from the backend in English; show Vietnamese for gender and age.
const VI: Record<string, string> = {
  Male: 'Nam',
  Female: 'Nữ',
  Young: 'Trẻ (0–29)',
  Middle: 'Trung niên (30–59)',
  Old: 'Cao tuổi (60+)',
}
export const viGroup = (g: string): string => VI[g] ?? g

const PALETTE = ['#E0524A', '#13919F', '#E39A1B', '#7B5EA7', '#2F9E6B', '#5B6B82', '#C2457A']

export function groupColors(groups: string[]): Record<string, string> {
  const fixed: Record<string, string> = { Male: '#E0524A', Female: '#13919F' }
  const out: Record<string, string> = {}
  let i = 0
  groups.forEach((g) => {
    out[g] = fixed[g] ?? PALETTE[(i++ + 2) % PALETTE.length]
  })
  return out
}

export const f3 = (x: number | null | undefined): string => (x === null || x === undefined ? '−∞' : x.toFixed(3))
export const f4 = (x: number): string => x.toFixed(4)
export const pct = (x: number): string => (100 * x).toFixed(0) + '%'

export function parseLabels(text: string): string[] {
  return text
    .split(/[,\n;]+/)
    .map((s) => s.trim())
    .filter(Boolean)
}
