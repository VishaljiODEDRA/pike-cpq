import { useEffect, useState } from 'react'

import {
  getMaterials,
  getRules,
  calculateQuote,
  saveQuote,
  getQuote,
  ApiValidationError,
} from '../services/api'

import type {
  Material,
  PublicRules,
  QuoteRequest,
  QuoteResponse,
} from '../types/quote'

import CustomerDetails from '../components/CustomerDetails'
import MaterialSelector from '../components/MaterialSelector'
import QuoteSummary from '../components/QuoteSummary'
import OrderConfiguration from '../components/OrderConfiguration'
import ValidationMessages from '../components/ValidationMessages'

export default function QuoteConfigurator() {

  const isStandalone =
  window.location.port === '8765'

  const sharedMode =
    new URLSearchParams(
      window.location.search
    ).get('mode') === 'shared'

  const [materials, setMaterials] =
    useState<Material[]>([])

  const [rules, setRules] =
    useState<PublicRules | null>(null)

  const [result, setResult] =
    useState<QuoteResponse | null>(null)

  const [loading, setLoading] =
    useState(false)

  const [error, setError] =
    useState('')

  const [savedQuoteId, setSavedQuoteId] =
    useState('')

  const [lookupId, setLookupId] = useState('')

  const [fieldErrors, setFieldErrors] =
    useState<Record<string, string>>({})

  const [catalogueError, setCatalogueError] =
    useState('')

  const [catalogueLoading, setCatalogueLoading] =
    useState(true)

  const [retryCount, setRetryCount] =
    useState(0)

  const [form, setForm] = useState<QuoteRequest>({
    customer_name: '',
    materials: [],
    number_of_books: 100,
    swatch_width_mm: 100,
    swatch_height_mm: 150,
    binding_type: 'standard',
    shipping_method: 'standard',
    required_date: '',
    margin: '0.30',
    additional_requirements: '',
  })

  useEffect(() => {
    let active = true

    Promise.all([
      getMaterials(),
      getRules(),
    ])
      .then(([catalogue, configuration]) => {

        if (!active) return

        setMaterials(catalogue.materials)
        setRules(configuration)

        setForm(previous => ({
          ...previous,
          margin: configuration.default_margin,
        }))

      })
      .catch(() => {

        if (!active) return

        setCatalogueError(
          'Unable to load materials and manufacturing rules.'
        )

      })
      .finally(() => {

        if (active) {
          setCatalogueLoading(false)
        }

      })

    return () => {
      active = false
    }

  }, [retryCount])

  function retryCatalogue() {
    setCatalogueError('')
    setCatalogueLoading(true)
    setRetryCount(previous => previous + 1)
  }

  function updateForm<K extends keyof QuoteRequest>(
    field: K,
    value: QuoteRequest[K]
  ) {

    setForm(previous => ({
      ...previous,
      [field]: value,
    }))

    setResult(null)
    setSavedQuoteId('')
    setError('')

    setFieldErrors(previous => {
      const updated = { ...previous }
      delete updated[field]
      return updated
    })
  }

  async function handleCalculate(
    event: React.FormEvent<HTMLFormElement>
  ) {

    event.preventDefault()

    setError('')
    setFieldErrors({})
    setResult(null)
    setSavedQuoteId('')

    if (form.materials.length === 0) {

      setFieldErrors({
        materials: 'Select at least one material.',
      })

      return
    }

    if (
      form.materials.some(
        material => material.colour_ids.length === 0
      )
    ) {

      setFieldErrors({
        materials: 'Select a colour for each material.',
      })

      return
    }

    setLoading(true)

    try {

      const response = await calculateQuote(form)

      setResult(response)

      const errors: Record<string, string> = {}

      for (const issue of response.issues) {

        if (issue.severity === 'error') {
          errors[issue.field] = issue.message
        }
      }

      setFieldErrors(errors)

    } catch (err) {

      if (err instanceof ApiValidationError) {
        setFieldErrors(err.fields)
      }

      setError(
        err instanceof Error
          ? err.message
          : 'Unable to calculate quotation.'
      )

    } finally {

      setLoading(false)

    }
  }

  async function handleSave() {

    setLoading(true)
    setError('')

    try {
      const saved = await saveQuote(form)

      setSavedQuoteId(saved.id)
      setLookupId(saved.id)
      setResult(saved.result)

    } catch (err) {
      if (err instanceof ApiValidationError) {
        setFieldErrors(err.fields)
        setResult(null)
      }

      setError(
        err instanceof Error
          ? err.message
          : 'Unable to save quotation.'
      )

    } finally {
      setLoading(false)
    }
  }

  async function handleLoad(
    event: React.FormEvent<HTMLFormElement>
  ) {

    event.preventDefault()

    const id = lookupId.trim()

    if (!/^[1-9][0-9]{3}$/.test(id)) {
      setError(
        'Please enter a valid four-digit quotation ID.'
      )
      return
    }

    setLoading(true)
    setError('')
    setFieldErrors({})

    try {

      const saved = await getQuote(id)

      setForm(saved.request)
      setResult(saved.result)
      setSavedQuoteId(saved.id)
      setLookupId(saved.id)

    } catch (err) {

      setError(
        err instanceof Error
          ? err.message
          : 'Unable to retrieve quotation.'
      )

    } finally {

      setLoading(false)

    }
  }

  return (
    <main className="mx-auto max-w-7xl p-6">

      <h1 className="text-2xl font-semibold">
        New quotation
      </h1>

      <p className="mb-6 text-sm text-gray-500">
        Configure upholstery sample books.
      </p>

      {isStandalone && (
        <section
          className="mb-6 rounded-xl border
                    border-gray-200 bg-white p-5"
        >
          <h2 className="font-semibold">
            Quotation storage
          </h2>

          <p className="mt-2 text-sm text-gray-600">
            {sharedMode
              ? 'Shared database — quotations are available across connected devices.'
              : 'Local database — quotations are stored on this computer.'}
          </p>

          <div className="mt-4 flex flex-wrap gap-3">

            <a
              href="/"
              className={
                !sharedMode
                  ? 'rounded-lg bg-[#356B5B] px-4 py-2 text-white'
                  : 'rounded-lg border px-4 py-2'
              }
            >
              Local mode
            </a>

            <a
              href="/?mode=shared"
              className={
                sharedMode
                  ? 'rounded-lg bg-[#356B5B] px-4 py-2 text-white'
                  : 'rounded-lg border px-4 py-2'
              }
            >
              Shared mode
            </a>

          </div>

          <p className="mt-3 text-xs text-gray-500">
            Save your quotation before switching modes.
            Shared mode requires an internet connection.
          </p>

        </section>
      )}

      {catalogueLoading && (
        <p className="mb-4 text-sm text-gray-600">
          Loading materials and manufacturing rules...
        </p>
      )}

      {catalogueError && (
        <div
          role="alert"
          className="mb-5 rounded-lg border
                    border-red-200 bg-red-50 p-4"
        >
          <p className="text-red-700">
            {catalogueError}
          </p>

          <button
            type="button"
            onClick={retryCatalogue}
            className="mt-3 rounded-lg bg-[#356B5B]
                      px-4 py-2 text-white"
          >
            Retry
          </button>
        </div>
      )}

      {error && (
        <p role="alert" className="mb-4 text-red-700">
          {error}
        </p>
      )}

      <form
        onSubmit={handleLoad}
        className="mb-6 rounded-xl border
                  border-gray-200 bg-white p-5"
      >

        <label
          htmlFor="quotation-id"
          className="mb-2 block font-medium"
        >
          Retrieve saved quotation
        </label>

        <div className="flex flex-col gap-3 sm:flex-row">

          <input
            id="quotation-id"
            type="text"
            inputMode="numeric"
            required
            minLength={4}
            maxLength={4}
            pattern="[1-9][0-9]{3}"
            title="Enter a four-digit quotation ID"
            placeholder="e.g. 1000"
            value={lookupId}
            onChange={event => setLookupId(
              event.target.value
                .replace(/[^0-9]/g, '')
                .slice(0, 4)
            )}
            className="min-w-0 flex-1 rounded-lg
                      border border-gray-300 p-3"
          />

          <button
            type="submit"
            disabled={
              loading
              || catalogueLoading
              || !rules
              || !/^[1-9][0-9]{3}$/.test(lookupId)
            }
            className="rounded-lg bg-[#356B5B]
                      px-5 py-3 text-white
                      hover:bg-[#284F43]"
          >
            Load quotation
          </button>

        </div>

      </form>

      <div className="grid gap-6
                      lg:grid-cols-[2fr_1fr]">

        <form
          onSubmit={handleCalculate}
          className="space-y-5"
        >

          <fieldset
            disabled={loading || !rules}
            className="space-y-5"
          >

            <CustomerDetails
              value={form.customer_name}
              onChange={value => updateForm(
                'customer_name',
                value
              )}
            error={fieldErrors.customer_name}
            />


            <MaterialSelector
              materials={materials}
              selected={form.materials}
              maximumSwatches={rules?.maximum_swatches_per_book}
              onChange={value => updateForm(
                'materials',
                value
              )}
              error={fieldErrors.materials}
            />

            <OrderConfiguration
              form={form}
              rules={rules}
              updateForm={updateForm}
              errors={fieldErrors}
            />

            <button
              type="submit"
              className="w-full rounded-lg
                         bg-[#356b5b] p-3
                         font-medium text-white"
            >
              {loading
                ? 'Processing...'
                : 'Calculate quotation'}
            </button>

          </fieldset>

          <ValidationMessages
            issues={result?.issues ?? []}
          />

        </form>

        <aside className="space-y-4">

          <QuoteSummary result={result}/>

          <button
            type="button"
            disabled={
              loading
              || !result?.valid
              || Boolean(savedQuoteId)
            }
            onClick={handleSave}
            className="w-full rounded-lg border
                       bg-white p-3"
          >
            Save quotation
          </button>

          {savedQuoteId && (
            <div
              role="status"
              className="rounded-xl border border-green-200
                        bg-green-50 p-5 text-center"
            >

              <p className="text-sm font-medium text-green-800">
                Saved quotation:
              </p>

              <p className="mt-2 text-3xl font-bold
                            tracking-widest text-[#182C2A]">
                {savedQuoteId}
              </p>

              <p className="mt-2 text-xs text-green-700">
                Use this reference to retrieve your quotation.
              </p>

            </div>
          )}

          <p className="text-xs text-gray-500">
            Independent assessment prototype.
            Illustrative manufacturing rates only.
          </p>

        </aside>

      </div>

    </main>
  )
}