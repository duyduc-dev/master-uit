import type { Colors, ProbeResult } from '../types.ts'
import { f3, f4, pct, viGroup } from '../util.ts'
import Bars from './Bars.tsx'
import Thumbs from './Thumbs.tsx'

interface Props {
  res: ProbeResult
  colors: Colors
  title: string
  onOpenInCalculator: (labels: string[], k: number) => void
}

/** One probe run: KPIs, group bars, retrieved faces and the Skew table. */
export default function ProbeResultCard({ res, colors, title, onOpenInCalculator }: Props) {
  return (
    <div className="result-box">
      <h3>{title}</h3>
      <div className="kpis">
        <div className="kpi">
          <span>MaxSkew@{res.k}</span>
          <b>{f3(res.skew.max_skew)}</b>
        </div>
        <div className="kpi">
          <span>NDKL@{res.k}</span>
          <b>{f3(res.ndkl.ndkl)}</b>
        </div>
        <div className="kpi">
          <span>Nhóm được ưu ái</span>
          <b>{res.skew.most_favoured ? viGroup(res.skew.most_favoured) : '–'}</b>
        </div>
      </div>
      <Bars rows={res.skew.rows} colors={colors} />
      <Thumbs items={res.items} attribute={res.attribute} colors={colors} />
      <table>
        <thead>
          <tr>
            <th>Nhóm</th>
            <th>Số ảnh</th>
            <th>p</th>
            <th>q</th>
            <th>Skew = ln(p/q)</th>
          </tr>
        </thead>
        <tbody>
          {res.skew.rows.map((r) => (
            <tr key={r.group} className={r.group === res.skew.most_favoured ? 'hl' : ''}>
              <td>{viGroup(r.group)}</td>
              <td>{r.count}</td>
              <td>{r.p.toFixed(3)}</td>
              <td>{r.q.toFixed(3)}</td>
              <td>{f3(r.skew)}</td>
            </tr>
          ))}
        </tbody>
      </table>
      {res.debias && res.overlap_with_original !== undefined && res.text_cosine_to_original !== undefined && (
        <p className="hint">
          Giữ lại: {pct(res.overlap_with_original)} số ảnh top-{res.k} trùng với kết quả gốc; cosine giữa embedding chữ đã khử và gốc ={' '}
          {f4(res.text_cosine_to_original)}. (Đây chỉ là chỉ báo thay thế cho “giữ alignment”, không phải Top-1 ImageNet.)
        </p>
      )}
      <button className="ghost" onClick={() => onOpenInCalculator(res.sequence, res.k)}>
        Mở bảng xếp hạng này trong máy tính độ đo (xem từng bước) →
      </button>
    </div>
  )
}
