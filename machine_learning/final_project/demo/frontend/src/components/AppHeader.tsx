import type { Health } from '../types.ts'

/** Title and backend connection status. */
export default function AppHeader({ health }: { health: Health | null }) {
  return (
    <header>
      <h1>Định kiến xã hội trong CLIP: demo độ đo và thăm dò mô hình thật</h1>
      <p className="sub">
        Minh họa cho bài báo <i>Joint Vision-Language Social Bias Removal for CLIP</i> (Zhang, Guo, Kankanhalli, 2024).
      </p>
      <p className="status">
        {health === null && 'Đang kết nối backend…'}
        {health?.ok === false && 'Không kết nối được backend (chạy: uv run uvicorn main:app --app-dir src).'}
        {health?.ok && `Backend sẵn sàng · ${health.model} · ${health.n} ảnh FairFace · thiết bị: ${health.device}`}
      </p>
    </header>
  )
}
