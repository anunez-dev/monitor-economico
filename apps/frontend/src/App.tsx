
import { useState } from 'react'

import { HealthStatus } from './features/health/HealthStatus'
import { IndicatorsOverview } from './features/indicators/IndicatorsOverview'
import { Sidebar } from './components/layout/Sidebar'
import './App.css'

function App() {
  const [isSidebarCollapsed, setIsSidebarCollapsed] = useState(false)

  return (
    <div
      className={`app-layout ${
        isSidebarCollapsed ? 'app-layout--sidebar-collapsed' : ''
      }`}
    >
      <Sidebar
        isCollapsed={isSidebarCollapsed}
        onCollapse={() => setIsSidebarCollapsed(true)}
        onExpand={() => setIsSidebarCollapsed(false)}
      />

      <main className="dashboard">
        <header className="dashboard__header">
          <div>
            <p className="eyebrow">MONITOR ECONÓMICO</p>
            <h1>Panorama Económico</h1>
            <p className="dashboard__description">
              Indicadores económicos de Chile, evolución y seguimiento de variables clave.
            </p>
          </div>
        </header>

        <section className="dashboard__content">
          <IndicatorsOverview />
          <HealthStatus />
        </section>

        <footer className="dashboard__footer">
          Monitor Económico · Entorno de desarrollo
        </footer>
      </main>
    </div>
  )
}

export default App
