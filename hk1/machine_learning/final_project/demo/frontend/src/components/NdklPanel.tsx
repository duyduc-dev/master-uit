import { useState } from 'react'
import { useRun } from '../hooks/useRun.ts'
import type { Incoming, NdklReport } from '../types.ts'
import { f3, f4, parseLabels, viGroup } from '../util.ts'

/** NDKL calculator: one table row per prefix i = 1..k. */
export default function NdklPanel({ incoming }: { incoming: Incoming | null }) {
  const [text, setText] = useState(incoming ? incoming.labels.map(viGroup).join(',') : 'Nam,Nam,Nữ,Nam')
  const { res, err, run } = useRun<NdklReport>('/api/metrics/ndkl')

  const go = () => {
    const labels = parseLabels(text)
    run({ labels, k: labels.length })
  }
  const groups = res ? Object.keys(res.q) : []

  return (
    <section className="card">
      <h2>NDKL@k – có công bằng ngay từ các hạng đầu?</h2>
      <p className="formula">
        NDKL = (1/Z) · Σ<sub>i=1..k</sub> KL( D<sub>i</sub> ‖ q ) / log₂(i+1) &nbsp;&nbsp; Z = Σ 1/log₂(i+1)
      </p>
      <p className="hint">
        D<sub>i</sub>: phân phối nhóm trong i kết quả đầu; q: phân phối mong muốn (chia đều). Hạng đầu có trọng số lớn hơn.
      </p>
      <label>Nhóm của từng kết quả theo thứ tự hạng</label>
      <textarea rows={2} value={text} onChange={(e) => setText(e.target.value)} />
      <div className="row">
        <button onClick={go}>Tính</button>
        <span className="presets">
          Ví dụ slide 19:{' '}
          <button className="ghost" onClick={() => setText('Nam,Nam,Nữ,Nam')}>
            Nam, Nam, Nữ, Nam
          </button>
        </span>
      </div>
      {err && <p className="err">{err}</p>}
      {res && (
        <>
          <table>
            <thead>
              <tr>
                <th>i</th>
                <th>Kết quả</th>
                {groups.map((g) => (
                  <th key={g}>
                    D<sub>i</sub>({g})
                  </th>
                ))}
                <th>
                  KL(D<sub>i</sub>‖q)
                </th>
                <th>Trọng số 1/log₂(i+1)</th>
                <th>Trọng số × KL</th>
              </tr>
            </thead>
            <tbody>
              {res.steps.map((s) => (
                <tr key={s.i}>
                  <td>{s.i}</td>
                  <td>{s.label}</td>
                  {groups.map((g) => (
                    <td key={g}>{s.D[g].toFixed(3)}</td>
                  ))}
                  <td>{f3(s.kl)}</td>
                  <td>{f3(s.weight)}</td>
                  <td>{f3(s.weighted_kl)}</td>
                </tr>
              ))}
            </tbody>
          </table>
          <p className="result">
            Z = {f3(res.Z)} &nbsp;·&nbsp; Tử số = {f3(res.numerator)} &nbsp;⇒&nbsp; NDKL@{res.k} = {f3(res.numerator)} / {f3(res.Z)} ={' '}
            <b>{f4(res.ndkl)}</b>
          </p>
        </>
      )}
    </section>
  )
}
