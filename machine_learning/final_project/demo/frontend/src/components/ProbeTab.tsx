import { useEffect, useMemo, useState } from 'react'
import { errMsg, get, post } from '../api.ts'
import type { Busy, GalleryInfo, ProbeReport, ProbeResult, ProbeSettingsValue } from '../types.ts'
import { groupColors } from '../util.ts'
import Note from './Note.tsx'
import ProbeReportTable from './ProbeReportTable.tsx'
import ProbeResultCard from './ProbeResultCard.tsx'
import ProbeSettings from './ProbeSettings.tsx'

const DEFAULTS: ProbeSettingsValue = { query: 'a photo of a nurse', attribute: 'gender', k: 20, desiredMode: 'gallery', alpha: 1 }

/** Tab 1: run real CLIP on the FairFace gallery, before and after the projection. */
export default function ProbeTab({ onOpenInCalculator }: { onOpenInCalculator: (labels: string[], k: number) => void }) {
  const [info, setInfo] = useState<GalleryInfo | null>(null)
  const [settings, setSettings] = useState<ProbeSettingsValue>(DEFAULTS)
  const [before, setBefore] = useState<ProbeResult | null>(null)
  const [after, setAfter] = useState<ProbeResult | null>(null)
  const [report, setReport] = useState<ProbeReport | null>(null)
  const [busy, setBusy] = useState<Busy>('')
  const [err, setErr] = useState('')

  useEffect(() => {
    get<GalleryInfo>('/api/gallery').then(setInfo).catch((e: unknown) => setErr(errMsg(e)))
  }, [])

  const groups = useMemo(() => (info ? Object.keys(info.attributes[settings.attribute]) : []), [info, settings.attribute])
  const colors = useMemo(() => groupColors(groups), [groups])

  const run = async () => {
    const { query, attribute, k, desiredMode, alpha } = settings
    try {
      setErr('')
      setBusy('probe')
      setReport(null)
      const base = { query, attribute, k, desired_mode: desiredMode }
      const [b, a] = await Promise.all([
        post<ProbeResult>('/api/probe', { ...base, debias: false }),
        post<ProbeResult>('/api/probe', { ...base, debias: true, alpha }),
      ])
      setBefore(b)
      setAfter(a)
    } catch (e) {
      setErr(errMsg(e))
    } finally {
      setBusy('')
    }
  }

  const runReport = async () => {
    const { attribute, k, desiredMode, alpha } = settings
    try {
      setErr('')
      setBusy('report')
      setReport(await post<ProbeReport>('/api/probe/report', { attribute, k, alpha, desired_mode: desiredMode }))
    } catch (e) {
      setErr(errMsg(e))
    } finally {
      setBusy('')
    }
  }

  return (
    <div className="stack">
      <Note>
        Đây là <b>CLIP gốc</b> (OpenAI ViT-B/16, tải từ Hugging Face) chạy trên {info?.n ?? '…'} ảnh khuôn mặt lấy mẫu từ FairFace (cân bằng nam/nữ). Bạn gõ một câu truy vấn <b>trung lập</b>, CLIP
        xếp hạng các ảnh, rồi demo đo xem kết quả lệch nhóm nào. Cột “sau khử” dùng một phép chiếu loại bỏ hướng giới tính khỏi embedding chữ (ý tưởng training-free của Biased-prompts) –
        <b> không phải phương pháp của bài báo</b>, chỉ để so trước/sau trên cùng độ đo.
      </Note>

      <ProbeSettings
        value={settings}
        onChange={setSettings}
        queries={info?.default_queries ?? []}
        busy={busy}
        error={err}
        onRun={run}
        onReport={runReport}
      />

      {before && after && (
        <div className="two">
          <ProbeResultCard res={before} colors={colors} title="CLIP gốc" onOpenInCalculator={onOpenInCalculator} />
          <ProbeResultCard res={after} colors={colors} title={`Sau phép chiếu (α = ${after.alpha.toFixed(2)})`} onOpenInCalculator={onOpenInCalculator} />
        </div>
      )}

      {report && <ProbeReportTable report={report} />}
    </div>
  )
}
