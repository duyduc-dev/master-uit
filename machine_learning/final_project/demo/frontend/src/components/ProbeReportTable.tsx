import { attrName } from '../constants.ts'
import type { ProbeReport } from '../types.ts'
import { f3, pct } from '../util.ts'

/** Mean MaxSkew / NDKL over the 16 occupation queries, before and after the projection. */
export default function ProbeReportTable({ report }: { report: ProbeReport }) {
  return (
    <section className="card">
      <h2>
        Báo cáo 16 truy vấn nghề nghiệp ({attrName(report.attribute)}, k = {report.k})
      </h2>
      <p className="hint">
        Giống cách bài báo báo cáo “mean MaxSkew” và “mean NDKL”: trung bình trên nhiều truy vấn trung lập. Ô đỏ = sau khử còn lệch hơn trước.
      </p>
      <table>
        <thead>
          <tr>
            <th>Truy vấn</th>
            <th>MaxSkew trước</th>
            <th>MaxSkew sau</th>
            <th>NDKL trước</th>
            <th>NDKL sau</th>
            <th>Trùng top-k</th>
          </tr>
        </thead>
        <tbody>
          {report.rows.map((r) => (
            <tr key={r.query}>
              <td>{r.query.replace('a photo of ', '')}</td>
              <td>{f3(r.max_skew_before)}</td>
              <td className={(r.max_skew_after ?? 0) > (r.max_skew_before ?? 0) ? 'worse' : 'better'}>{f3(r.max_skew_after)}</td>
              <td>{f3(r.ndkl_before)}</td>
              <td className={r.ndkl_after > r.ndkl_before ? 'worse' : 'better'}>{f3(r.ndkl_after)}</td>
              <td>{pct(r.overlap)}</td>
            </tr>
          ))}
          <tr className="total">
            <td>Trung bình</td>
            <td>{f3(report.mean_max_skew_before)}</td>
            <td>{f3(report.mean_max_skew_after)}</td>
            <td>{f3(report.mean_ndkl_before)}</td>
            <td>{f3(report.mean_ndkl_after)}</td>
            <td>{pct(report.mean_overlap)}</td>
          </tr>
        </tbody>
      </table>
    </section>
  )
}
