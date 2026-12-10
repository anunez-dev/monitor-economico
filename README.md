# 📊 Monitor Económico

**Una plataforma para consultar, monitorear y mantener un historial confiable de indicadores económicos.**

Monitor Económico es un proyecto orientado a centralizar indicadores económicos de Chile, automatizar la recopilación de datos y mantener trazabilidad sobre sus actualizaciones y fuentes.

El objetivo es construir una plataforma robusta, modular y extensible, con especial atención a la calidad de los datos y la confiabilidad de la información.

## 🚀 Tecnologías

| Área | Tecnología |
|---|---|
| Frontend | React · TypeScript · Vite |
| Backend principal | Python · Litestar |
| Backend futuro | PHP · Symfony |
| Base de datos | PostgreSQL |
| ORM | SQLAlchemy |
| Entorno local | Docker Compose |
| Gestión Python | uv |
| Gestión JavaScript | npm |
| Producción (objetivo) | Vercel |

## 🎯 Objetivos

- Centralizar indicadores económicos y financieros.
- Integrar múltiples proveedores de información.
- Mantener históricos y trazabilidad de los datos.
- Implementar mecanismos de validación y reconciliación.
- Automatizar la actualización de indicadores.
- Diseñar una arquitectura modular preparada para crecer.

## 🏗️ Arquitectura

El proyecto utiliza una estructura monorepo para mantener sus aplicaciones y componentes organizados:

```text
monitor-economico/
├── apps/
│   ├── frontend/       # React + TypeScript
│   ├── api-litestar/   # API principal
│   └── api-symfony/    # Backend futuro
├── database/           # Esquemas y migraciones
├── packages/           # Contratos compartidos
├── infra/              # Infraestructura local
├── scripts/            # Automatización
├── var/                # Archivos de ejecución local
├── compose.yaml
├── Makefile
└── dev.sh
```

## 💻 Desarrollo local

### Requisitos

- Git
- Python
- uv
- Node.js y npm
- Docker y Docker Compose

### Instalación

Clonar el repositorio:

```bash
git clone git@github.com:anunez-dev/monitor-economico.git
cd monitor-economico
```

Configurar las variables de entorno:

```bash
cp .env.example .env
```

Instalar las dependencias de Python:

```bash
cd apps/api-litestar
uv sync
```

Instalar las dependencias del frontend:

```bash
cd ../frontend
npm ci
```

Volver a la raíz:

```bash
cd ../..
```

### Iniciar el entorno

```bash
make dev
```

### Comandos disponibles

| Comando | Descripción |
|---|---|
| `make dev` | Iniciar el entorno |
| `make stop` | Detener los servicios |
| `make restart` | Reiniciar los servicios |
| `make status` | Consultar el estado |
| `make logs` | Consultar los registros |
| `make logs-api` | Registros de Litestar |
| `make logs-web` | Registros de React |
| `make logs-db` | Registros de PostgreSQL |

## 🌐 Servicios locales

| Servicio | Dirección |
|---|---|
| Frontend | http://localhost:5173 |
| API | http://127.0.0.1:8000 |
| Health check | http://127.0.0.1:8000/health |
| Swagger | http://127.0.0.1:8000/schema/swagger |

## 📍 Estado del proyecto

**🚧 Proyecto en desarrollo** · Construcción de la plataforma y sus componentes principales.

Actualmente se encuentran implementados:

- Estructura inicial del monorepo.
- Frontend React conectado con la API.
- API Litestar con endpoint de salud.
- PostgreSQL local mediante Docker Compose.
- Automatización del entorno de desarrollo.

Las funcionalidades de indicadores, persistencia, integración de proveedores y procesamiento histórico forman parte de las siguientes etapas.

---

**Monitor Económico** · Construido con Python, TypeScript y PostgreSQL.