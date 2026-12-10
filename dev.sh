
#!/usr/bin/env bash

set -Eeuo pipefail

ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
APP_ENV="${APP_ENV:-dev}"

if [[ "$APP_ENV" != "dev" ]]; then
    echo "Error: este script administra únicamente el entorno dev."
    exit 1
fi

VAR_DIR="$ROOT_DIR/var/$APP_ENV"
LOG_DIR="$VAR_DIR/logs"
RUN_DIR="$VAR_DIR/run"

SERVICES=(web api)

mkdir -p "$LOG_DIR" "$RUN_DIR"

# -------------------------------------------------------------------
# Utilidades
# -------------------------------------------------------------------

log() {
    printf '[%s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$*"
}

require_command() {
    if ! command -v "$1" >/dev/null 2>&1; then
        echo "Error: no se encontró el comando requerido: $1"
        return 1
    fi
}

pid_file() {
    printf '%s/%s.pid' "$RUN_DIR" "$1"
}

log_file() {
    printf '%s/%s.log' "$LOG_DIR" "$1"
}

process_is_running() {
    local pid="$1"

    [[ "$pid" =~ ^[0-9]+$ ]] || return 1
    kill -0 "$pid" 2>/dev/null || return 1

    local state
    state="$(ps -o stat= -p "$pid" 2>/dev/null | tr -d ' ')"

    [[ -n "$state" && "$state" != Z* ]]
}

service_is_running() {
    local name="$1"
    local file
    local pid

    file="$(pid_file "$name")"

    [[ -f "$file" ]] || return 1
    read -r pid < "$file" || return 1

    if process_is_running "$pid"; then
        return 0
    fi

    rm -f "$file"
    return 1
}

# -------------------------------------------------------------------
# Inicio de servicios
# -------------------------------------------------------------------

start_service() {
    local name="$1"
    local directory="$2"
    shift 2

    local pidfile logfile pid

    pidfile="$(pid_file "$name")"
    logfile="$(log_file "$name")"

    if service_is_running "$name"; then
        log "$name ya está en ejecución."
        return 0
    fi

    if [[ ! -d "$directory" ]]; then
        log "No se encontró el directorio de $name: $directory"
        return 1
    fi

    if [[ $# -eq 0 ]]; then
        log "No se indicó un comando para $name."
        return 1
    fi

    log "Iniciando $name..."

    touch "$logfile"

    nohup setsid bash -c '
        cd -- "$1"
        shift
        exec "$@"
    ' _ "$directory" "$@" >> "$logfile" 2>&1 < /dev/null &

    pid=$!
    printf '%s\n' "$pid" > "$pidfile"

    sleep 1

    if process_is_running "$pid"; then
        log "$name iniciado (PID: $pid)."
        return 0
    fi

    log "Error: $name no pudo mantenerse en ejecución."
    rm -f "$pidfile"

    echo "Últimos registros de $name:"
    tail -n 20 "$logfile" || true

    return 1
}

start_database() {
    log "Iniciando PostgreSQL..."

    if ! docker compose up -d --wait postgres; then
        log "Error al iniciar PostgreSQL."
        return 1
    fi

    log "PostgreSQL está listo."
}

start_applications() {
    local failed=0

    # React + Vite
    if [[ -f "$ROOT_DIR/apps/frontend/package.json" ]]; then
        if ! start_service web "$ROOT_DIR/apps/frontend" \
            npm run dev -- --host 127.0.0.1; then
            failed=1
        fi
    else
        log "Frontend omitido: todavía no existe package.json."
    fi

    # Litestar
    if [[ -f "$ROOT_DIR/apps/api-litestar/pyproject.toml" ]]; then
        if ! start_service api "$ROOT_DIR/apps/api-litestar" \
            env PYTHONPATH=src uv run litestar --app main:app run \
            --host 127.0.0.1 --port 8000 --reload; then
            failed=1
        fi
    else
        log "Litestar omitido: todavía no existe pyproject.toml."
    fi

    return "$failed"
}

start() {
    require_command docker
    require_command setsid
    require_command ps
    require_command tail
    require_command npm
    require_command uv

    if [[ ! -f "$ROOT_DIR/.env" ]]; then
        echo "Error: no existe el archivo .env."
        echo "Crea uno a partir de .env.example."
        return 1
    fi

    log "Iniciando entorno de desarrollo..."

    start_database || return 1
    start_applications
}

# -------------------------------------------------------------------
# Detención de servicios
# -------------------------------------------------------------------

stop_service() {
    local name="$1"
    local pidfile pid attempt

    pidfile="$(pid_file "$name")"

    if [[ ! -f "$pidfile" ]]; then
        log "$name no tiene un PID registrado."
        return 0
    fi

    read -r pid < "$pidfile" || true

    if ! process_is_running "$pid"; then
        log "$name ya estaba detenido."
        rm -f "$pidfile"
        return 0
    fi

    log "Deteniendo $name (PID: $pid)..."

    kill -TERM -- "-$pid" 2>/dev/null || true

    for attempt in {1..10}; do
        if ! process_is_running "$pid"; then
            break
        fi
        sleep 0.5
    done

    if process_is_running "$pid"; then
        log "$name no respondió. Enviando SIGKILL..."
        kill -KILL -- "-$pid" 2>/dev/null || true
    fi

    rm -f "$pidfile"
    log "$name detenido."
}

stop() {
    log "Deteniendo entorno de desarrollo..."

    stop_service web
    stop_service api

    log "Deteniendo PostgreSQL..."
    docker compose stop postgres || true

    log "Entorno detenido."
}

restart() {
    stop
    start
}

# -------------------------------------------------------------------
# Estado
# -------------------------------------------------------------------

status() {
    echo
    echo "=== Monitor Económico: entorno $APP_ENV ==="
    echo

    echo "PostgreSQL:"
    docker compose ps postgres || true

    echo
    echo "Aplicaciones:"

    local name
    for name in "${SERVICES[@]}"; do
        if service_is_running "$name"; then
            local pid
            read -r pid < "$(pid_file "$name")"
            printf '  %-8s %s (PID: %s)\n' "$name" "EN EJECUCIÓN" "$pid"
        else
            printf '  %-8s %s\n' "$name" "DETENIDO"
        fi
    done

    echo
}

# -------------------------------------------------------------------
# Logs
# -------------------------------------------------------------------

logs() {
    touch "$(log_file web)" "$(log_file api)"
    tail -n 50 -F \
        "$(log_file web)" \
        "$(log_file api)"
}

logs_service() {
    local name="$1"
    local logfile

    case "$name" in
        api|web) ;;
        *)
            echo "Servicio desconocido: $name"
            return 1
            ;;
    esac

    logfile="$(log_file "$name")"
    touch "$logfile"

    tail -n 50 -F "$logfile"
}

logs_database() {
    docker compose logs -f --tail=50 postgres
}

# -------------------------------------------------------------------
# Ayuda
# -------------------------------------------------------------------

help() {
    cat <<'EOF'
Monitor Económico - Administrador de desarrollo

Uso:
  make dev          Iniciar PostgreSQL y aplicaciones
  make stop         Detener aplicaciones y PostgreSQL
  make restart      Reiniciar el entorno
  make status       Consultar estado de los servicios

Logs:
  make logs         Ver todos los logs de aplicaciones
  make logs-api     Ver logs de Litestar
  make logs-web     Ver logs de React
  make logs-db      Ver logs de PostgreSQL

También puedes ejecutar:
  bash dev.sh help
EOF
}

# -------------------------------------------------------------------
# Entrada
# -------------------------------------------------------------------

command="${1:-help}"

case "$command" in
    start)     start ;;
    stop)      stop ;;
    restart)   restart ;;
    status)    status ;;
    logs)      logs ;;
    logs-api)  logs_service api ;;
    logs-web)  logs_service web ;;
    logs-db)   logs_database ;;
    help|-h|--help) help ;;
    *)
        echo "Comando desconocido: $command"
        help
        exit 1
        ;;
esac
