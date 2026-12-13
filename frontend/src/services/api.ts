import type {
  Material,
  PublicRules,
  QuoteRequest,
  QuoteResponse,
} from '../types/quote'

async function request<T>(
  path: string,
  options?: RequestInit
): Promise<T> {

  const response = await fetch(
    `/api${path}`,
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

    throw new Error(
      typeof body?.detail === 'string'
        ? body.detail
        : `Request failed (${response.status}).`
    )
  }

  return response.json()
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