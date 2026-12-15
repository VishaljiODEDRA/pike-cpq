export interface Colour {
  id: string
  name: string
  hex: string
}

export interface Material {
  id: string
  name: string
  colours: Colour[]
}

export interface MaterialSelection {
  material_id: string
  colour_ids: string[]
}

export interface QuoteRequest {
  customer_name: string
  materials: MaterialSelection[]
  number_of_books: number
  swatch_width_mm: number
  swatch_height_mm: number
  binding_type: 'standard' | 'premium'
  shipping_method: 'standard' | 'express'
  required_date: string
  margin: string
  additional_requirements: string
}

export interface ValidationIssue {
  rule_id: string
  field: string
  message: string
  severity: 'error' | 'warning'
}

export interface MaterialBreakdown {
  material_id: string
  material_name: string
  swatch_quantity: number
  net_area_m2: string
  gross_area_m2: string
  cost: string
}

export interface CostBreakdown {
  currency: string
  distinct_swatches: number
  total_swatches: number

  material_area_m2: string
  material_breakdown: MaterialBreakdown[]
  material_cost: string

  labour_hours: string
  labour_cost: string

  machine_hours: string
  machine_cost: string

  binding_cost: string
  packaging_cost: string

  shipping_weight_kg: string
  shipping_cost: string

  production_cost: string
  total_cost: string

  target_margin: string
  effective_margin: string
  profit: string

  quote_total: string
  price_per_book: string

  vat_included: boolean

  complexity: {
    score: number
    level: string
    multiplier: string
    reasons: string[]
  }
}

export interface QuoteResponse {
  valid: boolean
  status: string
  issues: ValidationIssue[]
  quotation: CostBreakdown | null
  versions?: Record<string, string>
  generated_on?: string
  valid_until?: string
}

export interface PublicRules {
  version: string
  minimum_books: number
  maximum_books: number
  maximum_swatches_per_book: number
  minimum_swatch_dimension_mm: number
  maximum_swatch_dimension_mm: number
  minimum_margin: string
  maximum_margin: string
  default_margin: string
  minimum_lead_time_days: number
}

export type UpdateQuoteForm = <
  K extends keyof QuoteRequest
>(
  field: K,
  value: QuoteRequest[K]
) => void