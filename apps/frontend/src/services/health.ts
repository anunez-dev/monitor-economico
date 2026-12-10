import { apiGet } from '../lib/api'
import type { HealthResponse } from '../types/health'

export async function getHealth(): Promise<HealthResponse> {
    return apiGet<HealthResponse>('/health')
}