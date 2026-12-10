
import { apiGet } from '../lib/api'
import type { Indicator } from '../types/indicator'

export async function getLatestIndicators(): Promise<Indicator[]> {
  return apiGet<Indicator[]>('/dev/indicators/latest')
}
