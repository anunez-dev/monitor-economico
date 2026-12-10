
import { useEffect, useState } from 'react'

import { getLatestIndicators } from '../../services/indicators'
import type { Indicator } from '../../types/indicator'

const FEATURED_INDICATORS = ['uf', 'dolar', 'euro', 'ipc']

const numberFormatter = new Intl.NumberFormat('es-CL', {
  minimumFractionDigits: 0,
  maximumFractionDigits: 2,
})

function formatIndicatorValue(value: string): string {
  const number = Number(value)

  if (!Number.isFinite(number)) {
    return value
  }

  return numberFormatter.format(number)
}

function formatIndicatorDate(value: string): string {
  const [year, month, day] = value.split('-')

  if (!year || !month || !day) {
    return value
  }

  return `${day}/${month}/${year}`
}

export function IndicatorsOverview() {
  const [indicators, setIndicators] = useState<Indicator[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    let active = true

    getLatestIndicators()
      .then((data) => {
        if (!active) return

        setIndicators(data)
        setError(null)
      })
      .catch(() => {
        if (!active) return

        setError('No fue posible cargar los indicadores económicos.')
      })
      .finally(() => {
        if (active) {
          setLoading(false)
        }
      })

    return () => {
      active = false
    }
  }, [])

  const featuredIndicators = FEATURED_INDICATORS
    .map((code) =>
      indicators.find((indicator) => indicator.code === code),
    )
    .filter((indicator): indicator is Indicator => indicator !== undefined)

  const otherIndicators = indicators.filter(
    (indicator) => !FEATURED_INDICATORS.includes(indicator.code),
  )

  return (
    <section className="indicators-section">
      <div className="indicators-section__header">
        <div>
          <p className="eyebrow">ECONOMÍA CHILENA</p>
          <h2>Indicadores económicos</h2>
        </div>

        <span>{indicators.length} indicadores</span>
      </div>

      {loading && <p>Cargando indicadores...</p>}

      {error && <p role="alert">{error}</p>}

      {!loading && !error && indicators.length === 0 && (
        <p>No hay indicadores disponibles.</p>
      )}

      {!loading && !error && indicators.length > 0 && (
        <>
          <div className="indicators-featured">
            <div className="indicators-subheader">
              <h3>Indicadores principales</h3>
              <span>Destacados</span>
            </div>

            <div className="indicators-grid indicators-grid--featured">
              {featuredIndicators.map((indicator) => (
                <article
                  className="indicator-card indicator-card--featured"
                  key={indicator.code}
                >
                  <p
                    className="indicator-card__name"
                    title={indicator.name}
                  >
                    {indicator.name}
                  </p>

                  <strong className="indicator-card__value">
                    {formatIndicatorValue(indicator.value)}
                    <span>{indicator.unit}</span>
                  </strong>

                  <p className="indicator-card__date">
                    Actualizado: {formatIndicatorDate(indicator.date)}
                  </p>
                </article>
              ))}
            </div>
          </div>

          <div className="indicators-all">
            <div className="indicators-subheader">
              <h3>Otros indicadores</h3>
              <span>{otherIndicators.length} indicadores</span>
            </div>

            <div className="indicators-grid">
              {otherIndicators.map((indicator) => (
                <article
                  className="indicator-card"
                  key={indicator.code}
                >
                  <p
                    className="indicator-card__name"
                    title={indicator.name}
                  >
                    {indicator.name}
                  </p>

                  <strong className="indicator-card__value">
                    {formatIndicatorValue(indicator.value)}
                    <span>{indicator.unit}</span>
                  </strong>

                  <p className="indicator-card__date">
                    Actualizado: {formatIndicatorDate(indicator.date)}
                  </p>
                </article>
              ))}
            </div>
          </div>
        </>
      )}
    </section>
  )
}
