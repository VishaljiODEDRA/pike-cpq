import type {
  Material,
  PublicRules,
  QuoteRequest,
  QuoteResponse,
} from '../types/quote'

const sharedMode =
  window.location.port === '8765' &&
  new URLSearchParams(
    window.location.search
  ).get('mode') === 'shared'

const API_BASE_URL = sharedMode
  ? 'https://pike-cpq-3shx.onrender.com/api'
  : '/api'

async function request<T>(
  path: string,
  options?: RequestInit
): Promise<T> {

  const response = await fetch(
    `${API_BASE_URL}${path}`,
    {
      ...options,
      headers: {
        'Content-Type': 'application/json',
        ...options?.headers,
      },
    }
  )

  if (!response.ok) {
    const body = await response.json()
      .catch(() => null)

    if (Array.isArray(body?.detail)) {
      const fields: Record<string, string> = {}

      for (const issue of body.detail) {

        const field = issue.field
          ?? issue.loc?.[1]

        const message = issue.message
          ?? issue.msg
          ?? 'Invalid value.'

        if (typeof field === 'string') {
          fields[field] = message
        }
      }

      if (Object.keys(fields).length > 0) {
        throw new ApiValidationError(fields)
      }
    }

    throw new Error(
      typeof body?.detail === 'string'
        ? body.detail
        : `Request failed (${response.status}).`
    )
  }

  return response.json()
}
export class ApiValidationError extends Error {

  fields: Record<string, string>

  constructor(fields: Record<string, string>) {
    super('Please correct the highlighted fields.')
    this.name = 'ApiValidationError'
    this.fields = fields
  }
}

export async function getMaterials() {
  return request<{
    version: string
    materials: Material[]
  }>('/materials')
}

export async function getRules() {
  return request<PublicRules>('/rules')
}

export async function calculateQuote(
  configuration: QuoteRequest
) {
  return request<QuoteResponse>(
    '/quotes/calculate',
    {
      method: 'POST',
      body: JSON.stringify(configuration),
    }
  )
}

export async function saveQuote(
  configuration: QuoteRequest
) {
  return request<{
    id: string
    result: QuoteResponse
  }>('/quotes', {
    method: 'POST',
    body: JSON.stringify(configuration),
  })
}

export async function getQuote(id: string) {
  return request<{
    id: string
    status: string
    request: QuoteRequest
    result: QuoteResponse
  }>(`/quotes/${encodeURIComponent(id)}`)
}