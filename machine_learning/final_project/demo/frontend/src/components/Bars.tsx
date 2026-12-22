import type { Colors, SkewRow } from '../types.ts'
import { pct, viGroup } from '../util.ts'

interface Props {
  rows: SkewRow[]
  colors: Colors
}

/** Share of each group in the top-k (bar) against the desired share (black tick). */
export default function Bars({ rows, colors }: Props) {
  return (
    <div className="bars">
      {rows.map((r) => (
        <div className="bar-row" key={r.group}>
          <span className="bar-label">{viGroup(r.group)}</span>
          <div className="bar-track">
            <div className="bar-fill" style={{ width: `${r.p * 100}%`, background: colors[r.group] }} />
            <div className="bar-q" style={{ left: `${r.q * 100}%` }} title={`mong muốn q = ${r.q.toFixed(2)}`} />
          </div>
          <span className="bar-val">
            {r.count} ({pct(r.p)}) · mong muốn {pct(r.q)}
          </span>
        </div>
      ))}
    </div>
  )
}
