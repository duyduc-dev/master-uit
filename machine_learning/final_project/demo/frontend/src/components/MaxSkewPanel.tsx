import { useState } from 'react'
import { useRun } from '../hooks/useRun.ts'
import type { Incoming, SkewReport } from '../types.ts'
import { f3, parseLabels, viGroup } from '../util.ts'

const rep = (n: number, a: string): string[] => Array<string>(n).fill(a)

/** MaxSkew calculator with the per-group Skew shown step by step. */
export default function MaxSkewPanel({ incoming }: { incoming: Incoming | null }) {
  const [text, setText] = useState(
    incoming ? incoming.labels.map(viGroup).join(',') : 'Nam,Nam,Nam,Nam,Nam,Nam,Nam,Nam,Nữ,Nữ',
  )
  const [k, setK] = useState(incoming ? String(incoming.k) : '')
  const { res, err, run } = useRun<SkewReport>('/api/metrics/maxskew')

  const go = () => {
    const labels = parseLabels(text)
    run({ labels, k: k ? Number(k) : labels.length })
  }
  const preset = (labels: string[]) => {
    setText(labels.join(','))
    setK('')
  }

  return (
    <section className="card">
      <h2>MaxSkew@k – nhóm nào đang được ưu ái nhất?</h2>
      <p className="formula">
        Skew<sub>a</sub> = ln( p<sub>a</sub> / q<sub>a</sub> ) &nbsp;&nbsp; MaxSkew = max<sub>a</sub> Skew<sub>a</sub>
      </p>
      <p className="hint">
        p<sub>a</sub>: tỉ lệ nhóm a trong k kết quả đầu; q<sub>a</sub>: tỉ lệ mong muốn (ở đây chia đều). Skew &gt; 0: nhóm được ưu ái; &lt; 0: bị lép.
      </p>
      <label>Nhóm của từng kết quả, hạng tốt nhất đứng đầu (cách nhau bằng dấu phẩy)</label>
      <textarea rows={2} value={text} onChange={(e) => setText(e.target.value)} />
      <div className="row">
        <label>
          k&nbsp;
          <input type="number" min="1" value={k} placeholder="tất cả" onChange={(e) => setK(e.target.value)} style={{ width: 90 }} />
        </label>
        <button onClick={go}>Tính</button>
        <span className="presets">
          Ví dụ slide 18:
          <button className="ghost" onClick={() => preset([...rep(8, 'Nam'), ...rep(2, 'Nữ')])}>
            trước khử (8 nam / 2 nữ)
          </button>
          <button className="ghost" onClick={() => preset([...rep(6, 'Nam'), ...rep(4, 'Nữ')])}>
            sau khử (6 / 4)
          </button>
        </span>
      </div>
      {err && <p className="err">{err}</p>}
      {res && (
        <>
          <table>
            <thead>
              <tr>
                <th>Nhóm</th>
                <th>Số ảnh</th>
                <th>
                  p<sub>a</sub>
                </th>
                <th>
                  q<sub>a</sub>
                </th>
                <th>
                  Skew<sub>a</sub> = ln(p/q)
                </th>
              </tr>
            </thead>
            <tbody>
              {res.rows.map((r) => (
                <tr key={r.group} className={r.group === res.most_favoured ? 'hl' : ''}>
                  <td>{r.group}</td>
                  <td>{r.count}</td>
                  <td>{r.p.toFixed(3)}</td>
                  <td>{r.q.toFixed(3)}</td>
                  <td>{r.skew === null ? 'p = 0 ⇒ −∞' : `ln(${r.p.toFixed(3)} / ${r.q.toFixed(3)}) = ${f3(r.skew)}`}</td>
                </tr>
              ))}
            </tbody>
          </table>
          <p className="result">
            MaxSkew@{res.k} = <b>{f3(res.max_skew)}</b>
            {res.most_favoured && (
              <>
                {' '}
                (nhóm được ưu ái nhất: <b>{res.most_favoured}</b>)
              </>
            )}
          </p>
        </>
      )}
    </section>
  )
}
