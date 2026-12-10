import { useEffect, useState } from 'react'

import { getHealth } from '../../services/health'
import type { HealthResponse } from '../../types/health'

type ConnectionStatus = 'checking' | 'connected' | 'disconnected'

export function HealthStatus() {
    const [status, setStatus] = useState<ConnectionStatus>('checking')
    const [health, setHealth] = useState<HealthResponse | null>(null)

    async function checkConnection() {
        setStatus('checking')

        try {
            const response = await getHealth()
            setHealth(response)
            setStatus('connected')
        } catch {
            setHealth(null)
            setStatus('disconnected')
        }
    }

    useEffect(() => {
        let active = true

        getHealth()
            .then((response) => {
                if(!active) return

                setHealth(response)
                setStatus('connected')
            })
            .catch(() => {
                if (!active) return

                setHealth(null)
                setStatus('disconnected')
            })

            return () => {
                active = false
            }
    }, [])

    const statusLabels: Record<ConnectionStatus, string> = {
        checking: 'Verificando conexión...',
        connected: 'API conectada',
        disconnected: 'API desconectada',
    }

    return (
        <section className="health-card">
            <div className="health-card__header">
                <div>
                    <p className="eyebrow">ESTADO DEL SISTEMA</p>
                    <h2>API BACKEND</h2>
                </div>
                
                <span className={`status-indicator status-indicator--${status}`} />
            </div>

            <p className="health-card__status">{statusLabels[status]}</p>

            {health && (
                <div className="health-card__details">
                    <p>
                        <span>Servicio</span>
                        <strong>{health.service}</strong>
                    </p>
                    <p>
                        <span>Estado</span>
                        <strong>{health.status}</strong>
                    </p>
                </div>
            )}

            <button
                className="health-card__button"
                onClick={() => void checkConnection()}
                disabled={status === 'checking'}
            >
                {status === 'checking' ? 'Comprobando...' : 'Comprobar nuevamente'}
            </button>
        </section>

        



    )
}