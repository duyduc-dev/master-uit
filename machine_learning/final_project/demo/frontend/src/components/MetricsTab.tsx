import type { Incoming } from '../types.ts'
import AblePanel from './AblePanel.tsx'
import MaxSkewPanel from './MaxSkewPanel.tsx'
import NdklPanel from './NdklPanel.tsx'
import Note from './Note.tsx'

/** Tab 2: step-by-step metric calculator. */
export default function MetricsTab({ incoming }: { incoming: Incoming | null }) {
  const nonce = incoming?.nonce ?? 0
  return (
    <div className="stack">
      {incoming && (
        <Note>
          Đã nhận bảng xếp hạng top-{incoming.k} từ phần thăm dò CLIP. MaxSkew và NDKL bên dưới đã được điền sẵn; bấm “Tính” để xem từng bước.
        </Note>
      )}
      {/* key remounts the panel so its state is initialised from the incoming ranking */}
      <MaxSkewPanel key={'m' + nonce} incoming={incoming} />
      <NdklPanel key={'n' + nonce} incoming={incoming} />
      <AblePanel />
    </div>
  )
}
