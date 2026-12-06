export function rng(seed) {
  let s = seed >>> 0
  return () => {
    s = (s + 0x6D2B79F5) >>> 0
    let t = s
    t = Math.imul(t ^ (t >>> 15), t | 1)
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61)
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296
  }
}
export const f2 = (x) => (Math.abs(x) < 0.005 ? 0 : x).toFixed(2).replace('-', '−')
export const sigmoid = (x) => 1 / (1 + Math.exp(-x))
// diverging colour: negative -> orange, positive -> teal
export function div(v, m = 2) {
  const t = Math.max(-1, Math.min(1, v / m))
  const a = Math.abs(t)
  const base = t >= 0 ? [19, 145, 159] : [227, 154, 27]
  const mix = (c) => Math.round(235 + (c - 235) * (0.25 + 0.75 * a))
  return `rgb(${mix(base[0])},${mix(base[1])},${mix(base[2])})`
}
export const TEAL = '#13919F', ORANGE = '#E39A1B', RED = '#E0524A', PURPLE = '#7B5EA7'
