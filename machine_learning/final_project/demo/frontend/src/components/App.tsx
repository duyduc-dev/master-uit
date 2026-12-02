import { useEffect, useState } from 'react'
import '../styles/App.css'
import { get } from '../api.ts'
import type { Health, Incoming } from '../types.ts'
import AppHeader from './AppHeader.tsx'
import MetricsTab from './MetricsTab.tsx'
import ProbeTab from './ProbeTab.tsx'
import Tabs, { type Tab } from './Tabs.tsx'

export default function App() {
  const [tab, setTab] = useState<Tab>('probe')
  const [health, setHealth] = useState<Health | null>(null)
  const [incoming, setIncoming] = useState<Incoming | null>(null) // ranking sent from the probe to the calculator

  useEffect(() => {
    get<Health>('/api/health').then(setHealth).catch(() => setHealth({ ok: false }))
  }, [])

  const openInCalculator = (labels: string[], k: number) => {
    setIncoming({ labels, k, nonce: Date.now() })
    setTab('metrics')
  }

  return (
    <div className="page">
      <AppHeader health={health} />
      <Tabs tab={tab} onChange={setTab} />
      {tab === 'probe' ? <ProbeTab onOpenInCalculator={openInCalculator} /> : <MetricsTab incoming={incoming} />}
    </div>
  )
}
