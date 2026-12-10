
import {
  useCallback,
  useEffect,
  useRef,
  useState,
} from 'react'

const navigationItems = [
  { label: 'Panorama', icon: 'grid', active: true },
  { label: 'Indicadores', icon: 'chart', active: false },
  { label: 'Histórico', icon: 'clock', active: false },
  { label: 'Comparador', icon: 'compare', active: false },
  { label: 'Fuentes', icon: 'database', active: false },
  { label: 'Administración', icon: 'settings', active: false },
]

function SidebarIcon({ name }: { name: string }) {
  const paths: Record<string, React.ReactNode> = {
    grid: <><rect x="3" y="3" width="7" height="7" rx="1" /><rect x="14" y="3" width="7" height="7" rx="1" /><rect x="3" y="14" width="7" height="7" rx="1" /><rect x="14" y="14" width="7" height="7" rx="1" /></>,
    chart: <><path d="M3 3v18h18" /><path d="m19 9-5 5-4-4-5 5" /></>,
    clock: <><circle cx="12" cy="12" r="9" /><path d="M12 7v5l3 2" /></>,
    compare: <><path d="M8 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h3" /><path d="M16 3h3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-3" /><path d="M8 12h8M12 8l4 4-4 4" /></>,
    database: <><ellipse cx="12" cy="5" rx="9" ry="3" /><path d="M3 5v14c0 1.7 4 3 9 3s9-1.3 9-3V5" /><path d="M3 12c0 1.7 4 3 9 3s9-1.3 9-3" /></>,
    settings: <><circle cx="12" cy="12" r="3" /><path d="m19.4 15 .1.1 1.4 1.1-1.4 2.4-1.7-.6a8 8 0 0 1-1.7 1l-.3 1.8h-2.8l-.3-1.8a8 8 0 0 1-1.7-1l-1.7.6-1.4-2.4L7.3 15a8 8 0 0 1 0-2l-1.4-1.1 1.4-2.4 1.7.6a8 8 0 0 1 1.7-1l.3-1.8h2.8l.3 1.8a8 8 0 0 1 1.7 1l1.7-.6 1.4 2.4-1.4 1.1a8 8 0 0 1 0 2Z" /></>,
  }

  return (
    <svg
      width="20"
      height="20"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.7"
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden="true"
    >
      {paths[name]}
    </svg>
  )
}

interface SidebarProps {
  isCollapsed: boolean
  onCollapse: () => void
  onExpand: () => void
}

const MOBILE_QUERY = '(max-width: 760px)'

export function Sidebar({
  isCollapsed,
  onCollapse,
  onExpand,
}: SidebarProps) {
  const [isMobile, setIsMobile] = useState(() =>
    window.matchMedia(MOBILE_QUERY).matches,
  )
  const [isMobileOpen, setIsMobileOpen] = useState(false)
  const sidebarRef = useRef<HTMLElement>(null)
  const closeButtonRef = useRef<HTMLButtonElement>(null)
  const focusReturnRef = useRef<HTMLElement | null>(null)

  const closeMobile = useCallback(() => {
    setIsMobileOpen(false)

    window.requestAnimationFrame(() => {
      focusReturnRef.current?.focus()
    })
  }, [])

  const openMobile = () => {
    focusReturnRef.current = document.activeElement as HTMLElement
    setIsMobileOpen(true)
  }

  useEffect(() => {
    const mediaQuery = window.matchMedia(MOBILE_QUERY)
    const handleChange = (event: MediaQueryListEvent) => {
      setIsMobile(event.matches)

      if (!event.matches) {
        setIsMobileOpen(false)
      }
    }

    mediaQuery.addEventListener('change', handleChange)

    return () => {
      mediaQuery.removeEventListener('change', handleChange)
    }
  }, [])

  useEffect(() => {
    if (!isMobileOpen) return

    const previousOverflow = document.body.style.overflow
    document.body.style.overflow = 'hidden'
    closeButtonRef.current?.focus()

    const handleKeyDown = (event: KeyboardEvent) => {
      if (event.key === 'Escape') {
        closeMobile()
        return
      }

      if (event.key !== 'Tab') return

      const focusableElements = sidebarRef.current?.querySelectorAll<HTMLElement>(
        'button:not([disabled]), a[href], [tabindex]:not([tabindex="-1"])',
      )

      if (!focusableElements?.length) return

      const firstElement = focusableElements[0]
      const lastElement = focusableElements[focusableElements.length - 1]

      if (event.shiftKey && document.activeElement === firstElement) {
        event.preventDefault()
        lastElement.focus()
      } else if (
        !event.shiftKey &&
        document.activeElement === lastElement
      ) {
        event.preventDefault()
        firstElement.focus()
      }
    }

    document.addEventListener('keydown', handleKeyDown)

    return () => {
      document.body.style.overflow = previousOverflow
      document.removeEventListener('keydown', handleKeyDown)
    }
  }, [closeMobile, isMobileOpen])

  const isSidebarHidden = isMobile && !isMobileOpen
  const showToggle = isMobile && !isMobileOpen
  const closeButtonLabel =
    isMobile || !isCollapsed ? 'Cerrar menú' : 'Abrir navegación'

  return (
    <>
      {showToggle && (
        <button
          className="sidebar__toggle"
          type="button"
          aria-label="Abrir navegación"
          aria-controls="app-sidebar"
          aria-expanded={isMobile ? isMobileOpen : !isCollapsed}
          onClick={isMobile ? openMobile : onExpand}
        >
          <svg viewBox="0 0 24 24" aria-hidden="true">
            <rect x="3" y="4" width="18" height="16" rx="2" />
            <path d="M9 4v16M14 9l3 3-3 3" />
          </svg>
        </button>
      )}

      {isMobile && isMobileOpen && (
        <button
          className="sidebar__overlay"
          type="button"
          aria-label="Cerrar menú"
          onClick={closeMobile}
        />
      )}

      <aside
        id="app-sidebar"
        ref={sidebarRef}
        className={`sidebar ${
          isCollapsed ? 'sidebar--collapsed' : ''
        } ${isMobileOpen ? 'sidebar--mobile-open' : ''}`}
        aria-hidden={isSidebarHidden}
      >
        <div className="sidebar__header">
          <div className="sidebar__brand">
            <span className="sidebar__brand-mark">ME</span>
            <div>
              <strong>Monitor Económico</strong>
              <span>Chile</span>
            </div>
          </div>

          <button
            ref={closeButtonRef}
            className="sidebar__collapse"
            type="button"
            aria-label={closeButtonLabel}
            onClick={
              isMobile
                ? closeMobile
                : isCollapsed
                  ? onExpand
                  : onCollapse
            }
          >
            <svg viewBox="0 0 24 24" aria-hidden="true">
              <rect x="3" y="4" width="18" height="16" rx="2" />
              <path d="M9 4v16M14 9l3 3-3 3" />
            </svg>
          </button>
        </div>

        <nav className="sidebar__navigation" aria-label="Navegación principal">
          <p className="sidebar__section-label">PLATAFORMA</p>

          {navigationItems.map((item) => (
            <div
              key={item.label}
              className={`sidebar__item ${
                item.active ? 'sidebar__item--active' : ''
              }`}
              aria-label={item.label}
              aria-current={item.active ? 'page' : undefined}
              aria-disabled={!item.active}
              title={item.label}
            >
              <SidebarIcon name={item.icon} />
              <span>{item.label}</span>
            </div>
          ))}
        </nav>

        <div className="sidebar__footer">
          <span className="sidebar__footer-mark">ME</span>
          <div>
            <strong>Monitor Económico</strong>
            <small>Entorno de desarrollo</small>
          </div>
        </div>
      </aside>
    </>
  )
}
