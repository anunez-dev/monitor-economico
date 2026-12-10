
export type IndicatorFrequency = 'daily' | 'monthly' | 'irregular'

export interface IndicatorProvider {
  code: string
  name: string
}

export interface Indicator {
  code: string
  name: string
  unit: string
  frequency: IndicatorFrequency
  date: string
  value: string
  provider: IndicatorProvider
}
