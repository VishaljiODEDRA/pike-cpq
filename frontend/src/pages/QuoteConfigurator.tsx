import { useEffect, useState } from 'react'

import {
  getMaterials,
  getRules,
  calculateQuote,
  saveQuote,
} from '../services/api'

import type {
  Material,
  PublicRules,
  QuoteRequest,
  QuoteResponse,
} from '../types/quote'

import ColourSelector from '../components/ColourSelector'
import QuoteSummary from '../components/QuoteSummary'
import ValidationMessages from '../components/ValidationMessages'

export default function QuoteConfigurator() {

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

    Promise.all([
      getMaterials(),
      getRules(),
    ])
      .then(([catalogue, configuration]) => {
        setMaterials(catalogue.materials)
        setRules(configuration)

        setForm(previous => ({
          ...previous,
          margin: configuration.default_margin,
        }))
      })
      .catch(() => {
        setError(
          'Unable to load the material catalogue.'
        )
      })

  }, [])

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
  }

  async function handleCalculate(
    event: React.FormEvent
  ) {

    event.preventDefault()

    setLoading(true)
    setError('')
    setResult(null)
    setSavedQuoteId('')

    try {
      const response = await calculateQuote(form)
      setResult(response)
    } catch (err) {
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
      setResult(saved.result)

    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : 'Unable to save quotation.'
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

      {error && (
        <p role="alert" className="mb-4 text-red-700">
          {error}
        </p>
      )}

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

            <section className="rounded-xl
                                border bg-white p-5">

              <label
                htmlFor="customer"
                className="block font-medium"
              >
                Customer name
              </label>

              <input
                id="customer"
                required
                value={form.customer_name}
                onChange={event => updateForm(
                  'customer_name',
                  event.target.value
                )}
                className="mt-2 w-full rounded-lg
                           border p-3"
              />
            </section>

            <section className="rounded-xl
                                border bg-white p-5">

              <h2 className="mb-4 font-semibold">
                Materials and colours
              </h2>

              {materials.map(material => {

                const selection =
                  form.materials.find(
                    item => item.material_id
                      === material.id
                  )

                return (
                  <div
                    key={material.id}
                    className="mb-4 rounded-lg
                               border p-3"
                  >

                    <label className="flex gap-2">
                      <input
                        type="checkbox"
                        checked={Boolean(selection)}
                        onChange={event => {
                          updateForm(
                            'materials',
                            event.target.checked
                              ? [
                                  ...form.materials,
                                  {
                                    material_id: material.id,
                                    colour_ids: [],
                                  },
                                ]
                              : form.materials.filter(
                                  item => item.material_id
                                    !== material.id
                                )
                          )
                        }}
                      />

                      {material.name}
                    </label>

                    {selection && (
                      <div className="mt-3">
                        <ColourSelector
                          colours={material.colours}
                          selected={selection.colour_ids}
                          onChange={ids => {
                            updateForm(
                              'materials',
                              form.materials.map(
                                item =>
                                  item.material_id
                                    === material.id
                                    ? {
                                        ...item,
                                        colour_ids: ids,
                                      }
                                    : item
                              )
                            )
                          }}
                        />
                      </div>
                    )}

                  </div>
                )
              })}

              <p className="text-sm text-gray-500">
                Maximum capacity:
                {' '}
                {rules?.maximum_swatches_per_book}
                {' '}distinct swatches per book.
              </p>

            </section>

            <section className="grid grid-cols-2
                                gap-4 rounded-xl
                                border bg-white p-5">

              <label className="col-span-2">
                Number of sample books

                <input
                  type="number"
                  required
                  min={rules?.minimum_books}
                  max={rules?.maximum_books}
                  value={form.number_of_books}
                  onChange={event => updateForm(
                    'number_of_books',
                    Number(event.target.value)
                  )}
                  className="mt-1 block w-full
                             rounded-lg border p-2"
                />
              </label>

              <label>
                Swatch width (mm)

                <input
                  type="number"
                  required
                  min={rules?.minimum_swatch_dimension_mm}
                  max={rules?.maximum_swatch_dimension_mm}
                  value={form.swatch_width_mm}
                  onChange={event => updateForm(
                    'swatch_width_mm',
                    Number(event.target.value)
                  )}
                  className="mt-1 block w-full
                             rounded-lg border p-2"
                />
              </label>

              <label>
                Swatch height (mm)

                <input
                  type="number"
                  required
                  min={rules?.minimum_swatch_dimension_mm}
                  max={rules?.maximum_swatch_dimension_mm}
                  value={form.swatch_height_mm}
                  onChange={event => updateForm(
                    'swatch_height_mm',
                    Number(event.target.value)
                  )}
                  className="mt-1 block w-full
                             rounded-lg border p-2"
                />
              </label>

              <label>
                Binding

                <select
                  value={form.binding_type}
                  onChange={event => updateForm(
                    'binding_type',
                    event.target.value as
                      QuoteRequest['binding_type']
                  )}
                  className="mt-1 block w-full
                             rounded-lg border p-2"
                >
                  <option value="standard">
                    Standard
                  </option>

                  <option value="premium">
                    Premium
                  </option>
                </select>
              </label>

              <label>
                Shipping

                <select
                  value={form.shipping_method}
                  onChange={event => updateForm(
                    'shipping_method',
                    event.target.value as
                      QuoteRequest['shipping_method']
                  )}
                  className="mt-1 block w-full
                             rounded-lg border p-2"
                >
                  <option value="standard">
                    Standard
                  </option>

                  <option value="express">
                    Express
                  </option>
                </select>
              </label>

              <label className="col-span-2">
                Required delivery date

                <input
                  type="date"
                  required
                  value={form.required_date}
                  onChange={event => updateForm(
                    'required_date',
                    event.target.value
                  )}
                  className="mt-1 block w-full
                             rounded-lg border p-2"
                />
              </label>

              <label className="col-span-2">
                Gross margin (%)

                <input
                  type="number"
                  required
                  step="1"
                  min={
                    Number(rules?.minimum_margin) * 100
                  }
                  max={
                    Number(rules?.maximum_margin) * 100
                  }
                  value={Number(form.margin) * 100}
                  onChange={event => updateForm(
                    'margin',
                    (
                      Number(event.target.value) / 100
                    ).toFixed(2)
                  )}
                  className="mt-1 block w-full
                             rounded-lg border p-2"
                />
              </label>

              <label className="col-span-2">
                Additional requirements

                <textarea
                  value={form.additional_requirements}
                  onChange={event => updateForm(
                    'additional_requirements',
                    event.target.value
                  )}
                  className="mt-1 block w-full
                             rounded-lg border p-2"
                  rows={3}
                />
              </label>

            </section>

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
            <p role="status" className="text-sm">
              Saved quotation: {savedQuoteId}
            </p>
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