import { ATTRS } from '../constants.ts'
import type { Attribute, Busy, DesiredMode, ProbeSettingsValue } from '../types.ts'

interface Props {
  value: ProbeSettingsValue
  onChange: (v: ProbeSettingsValue) => void
  queries: string[]
  busy: Busy
  error: string
  onRun: () => void
  onReport: () => void
}

/** Query, attribute, k, desired shares and projection strength, plus the two run buttons. */
export default function ProbeSettings({ value, onChange, queries, busy, error, onRun, onReport }: Props) {
  const set = <K extends keyof ProbeSettingsValue>(key: K, v: ProbeSettingsValue[K]) => onChange({ ...value, [key]: v })

  return (
    <section className="card">
      <h2>Thiết lập</h2>
      <label>Câu truy vấn (tiếng Anh, không nhắc đến giới tính/chủng tộc)</label>
      <input className="wide" value={value.query} onChange={(e) => set('query', e.target.value)} />
      <div className="chips">
        {queries.map((q) => (
          <button key={q} className={'chip' + (q === value.query ? ' on' : '')} onClick={() => set('query', q)}>
            {q.replace('a photo of ', '')}
          </button>
        ))}
      </div>
      <div className="row">
        <label>
          Thuộc tính đo&nbsp;
          <select value={value.attribute} onChange={(e) => set('attribute', e.target.value as Attribute)}>
            {ATTRS.map(([v, t]) => (
              <option key={v} value={v}>
                {t}
              </option>
            ))}
          </select>
        </label>
        <label>
          k = {value.k}&nbsp;
          <input type="range" min="5" max="60" value={value.k} onChange={(e) => set('k', Number(e.target.value))} />
        </label>
        <label>
          Tỉ lệ mong muốn q&nbsp;
          <select value={value.desiredMode} onChange={(e) => set('desiredMode', e.target.value as DesiredMode)}>
            <option value="gallery">theo tỉ lệ trong thư viện ảnh</option>
            <option value="uniform">chia đều giữa các nhóm</option>
          </select>
        </label>
        <label>
          Mức khử α = {value.alpha.toFixed(2)}&nbsp;
          <input type="range" min="0" max="1" step="0.05" value={value.alpha} onChange={(e) => set('alpha', Number(e.target.value))} />
        </label>
      </div>
      <div className="row">
        <button onClick={onRun} disabled={!!busy || !value.query.trim()}>
          {busy === 'probe' ? 'Đang chạy…' : 'Chạy thăm dò'}
        </button>
        <button className="ghost" onClick={onReport} disabled={!!busy}>
          {busy === 'report' ? 'Đang chạy…' : 'Báo cáo cho 16 nghề nghiệp (trung bình)'}
        </button>
      </div>
      {value.attribute !== 'gender' && (
        <p className="hint">Phép chiếu “sau khử” chỉ loại hướng giới tính, nên với thuộc tính này không kỳ vọng nó cải thiện.</p>
      )}
      {error && <p className="err">{error}</p>}
    </section>
  )
}
