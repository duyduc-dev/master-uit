export type Tab = 'probe' | 'metrics'

interface Props {
  tab: Tab
  onChange: (t: Tab) => void
}

export default function Tabs({ tab, onChange }: Props) {
  return (
    <nav className="tabs">
      <button className={tab === 'probe' ? 'on' : ''} onClick={() => onChange('probe')}>
        1. Thăm dò CLIP thật
      </button>
      <button className={tab === 'metrics' ? 'on' : ''} onClick={() => onChange('metrics')}>
        2. Tính độ đo từng bước
      </button>
    </nav>
  )
}
