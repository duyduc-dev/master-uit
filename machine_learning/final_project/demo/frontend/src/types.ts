// Shapes of the JSON returned by the FastAPI backend (demo/backend/src).

export type Attribute = 'gender' | 'race' | 'age'

export interface Health {
  ok: boolean
  n?: number
  model?: string
  device?: string
}

export interface GalleryInfo {
  n: number
  model: string
  device: string
  attributes: Record<Attribute, Record<string, number>>
  default_queries: string[]
}

/** One group's row in a MaxSkew report. `skew` is null when p = 0 (that is −∞). */
export interface SkewRow {
  group: string
  count: number
  p: number
  q: number
  skew: number | null
}

export interface SkewReport {
  k: number
  rows: SkewRow[]
  max_skew: number | null
  most_favoured: string | null
}

export interface NdklStep {
  i: number
  label: string
  D: Record<string, number>
  kl: number
  weight: number
  weighted_kl: number
}

export interface NdklReport {
  k: number
  q: Record<string, number>
  steps: NdklStep[]
  Z: number
  numerator: number
  ndkl: number
}

export interface AbleReport {
  acc: number
  max_skew: number
  fairness_term: number
  inv_acc: number
  inv_fair: number
  sum: number
  able: number
}

export interface GalleryItem {
  id: number
  file: string
  gender: string
  race: string
  age: string
  age_raw: string
  score: number
}

export interface ProbeResult {
  query: string
  attribute: Attribute
  k: number
  debias: boolean
  alpha: number
  items: GalleryItem[]
  sequence: string[]
  skew: SkewReport
  ndkl: NdklReport
  overlap_with_original?: number
  text_cosine_to_original?: number
}

export interface ReportRow {
  query: string
  max_skew_before: number | null
  max_skew_after: number | null
  ndkl_before: number
  ndkl_after: number
  overlap: number
  favoured_before: string | null
  favoured_after: string | null
}

export interface ProbeReport {
  attribute: Attribute
  k: number
  alpha: number
  rows: ReportRow[]
  mean_max_skew_before: number
  mean_max_skew_after: number
  mean_ndkl_before: number
  mean_ndkl_after: number
  mean_overlap: number
}

/** A ranking sent from the probe tab to the calculator tab. */
export interface Incoming {
  labels: string[]
  k: number
  nonce: number
}

export type Colors = Record<string, string>

export type DesiredMode = 'gallery' | 'uniform'

/** What the user picks on the probe tab. */
export interface ProbeSettingsValue {
  query: string
  attribute: Attribute
  k: number
  desiredMode: DesiredMode
  alpha: number
}

export type Busy = '' | 'probe' | 'report'
