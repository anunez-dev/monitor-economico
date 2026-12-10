import { HealthStatus } from './features/health/HealthStatus'
import './App.css'

function App() {
  return (
    <main className="dashboard">
      <header className="dashboard__header">
        <div>
          <p className="eyebrow">MONITOR ECONÓMICO</p>
          <h1>Panel de control</h1>
          <p className="dashboard__description">
            Plataforma de monitoreo y seguimiento de indicadores económicos.
          </p>
        </div>
      </header>

      <section className="dashboard__content">
        <HealthStatus />
      </section>

      <footer className="dashboard__footer">
        Monitor Económico · Entorno de desarrollo
      </footer>
    </main>
  )
}

export default App