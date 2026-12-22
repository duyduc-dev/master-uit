import { useState } from 'react'
import { useRun } from '../hooks/useRun.ts'
import type { AbleReport } from '../types.ts'
import { f3, f4 } from '../util.ts'

/** ABLE calculator with the paper's Table 1 rows as presets. */
export default function AblePanel() {
  const [acc, setAcc] = useState('68.05')
  const [ms, setMs] = useState('0.080')
  const { res, err, run } = useRun<AbleReport>('/api/metrics/able')

  const go = (a: string = acc, m: string = ms) => run({ acc: Number(a), max_skew: Number(m) })
  const preset = (a: number, m: number) => {
    setAcc(String(a))
    setMs(String(m))
    go(String(a), String(m))
  }

  return (
    <section className="card">
      <h2>ABLE – một điểm gộp công bằng và alignment</h2>
      <p className="formula">ABLE = 2 / ( 1/acc + 1/exp(−MaxSkew) )</p>
      <p className="hint">
        acc: độ chính xác Top-1 ImageNet (alignment); exp(−MaxSkew) = 1 khi công bằng hoàn toàn. Trung bình điều hòa nên không bù trừ được.
      </p>
      <div className="row">
        <label>
          acc (%)&nbsp;
          <input value={acc} onChange={(e) => setAcc(e.target.value)} style={{ width: 90 }} />
        </label>
        <label>
          MaxSkew&nbsp;
          <input value={ms} onChange={(e) => setMs(e.target.value)} style={{ width: 90 }} />
        </label>
        <button onClick={() => go()}>Tính</button>
      </div>
      <div className="row presets">
        Bảng 1 của bài (ViT-B/16, giới tính, FairFace):
        <button className="ghost" onClick={() => preset(68.31, 0.218)}>
          CLIP gốc
        </button>
        <button className="ghost" onClick={() => preset(68.0, 0.103)}>
          CLIP-clip
        </button>
        <button className="ghost" onClick={() => preset(65.07, 0.161)}>
          Biased-prompts
        </button>
        <button className="ghost" onClick={() => preset(68.05, 0.08)}>
          Của bài
        </button>
      </div>
      {err && <p className="err">{err}</p>}
      {res && (
        <div className="steps">
          <div>
            exp(−{f3(res.max_skew)}) = {f4(res.fairness_term)}
          </div>
          <div>
            1/acc = 1/{f4(res.acc)} = {f4(res.inv_acc)} &nbsp;·&nbsp; 1/exp(−MaxSkew) = {f4(res.inv_fair)}
          </div>
          <div>Tổng = {f4(res.sum)}</div>
          <div className="result">
            ABLE = 2 / {f4(res.sum)} = {f4(res.able)} ⇒ <b>{(res.able * 100).toFixed(2)}</b>
          </div>
        </div>
      )}
    </section>
  )
}
