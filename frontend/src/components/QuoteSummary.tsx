import type {
  QuoteResponse
} from '../types/quote'

const formatCurrency = (
  value: string
) => new Intl.NumberFormat('en-GB', {
  style: 'currency',
  currency: 'GBP',
}).format(Number(value))

export default function QuoteSummary({
  result,
}: {
  result: QuoteResponse | null
}) {

  const quote = result?.quotation

  if (!quote) {
    return (
      <section className="rounded-xl border
                          bg-white p-5">
        <h2 className="text-lg font-semibold">
          Quotation summary
        </h2>

        <p className="mt-3 text-sm text-gray-500">
          Configure the sample books and calculate
          a quotation to view the cost breakdown.
        </p>
      </section>
    )
  }

  const costs = [
    ['Materials', quote.material_cost],
    ['Labour', quote.labour_cost],
    ['Machine time', quote.machine_cost],
    ['Binding', quote.binding_cost],
    ['Packaging', quote.packaging_cost],
    ['Shipping', quote.shipping_cost],
    ['Gross profit', quote.profit],
  ]

  return (
    <section
      className="rounded-xl border bg-white p-5"
      aria-live="polite"
    >
      <h2 className="text-lg font-semibold">
        Quotation summary
      </h2>

      <div className="my-4 rounded-lg
                      bg-green-50 p-4">

        <p className="text-sm">
          Distinct swatches per book
        </p>

        <p className="text-3xl font-semibold">
          {quote.distinct_swatches}
        </p>

        <p className="text-sm">
          {quote.total_swatches} total swatches
        </p>
      </div>

      <p className="mb-3 text-sm">
        Complexity: {quote.complexity.level}
      </p>

      <div className="space-y-2">
        {costs.map(([label, value]) => (
          <div
            key={label}
            className="flex justify-between text-sm"
          >
            <span>{label}</span>
            <span>{formatCurrency(value)}</span>
          </div>
        ))}
      </div>

      <div className="mt-5 rounded-lg
                      bg-[#182c2a] p-5 text-white">

        <p className="text-sm">
          Proposed quotation
        </p>

        <p
          className="text-3xl font-semibold"
          data-testid="quote-total"
        >
          {formatCurrency(quote.quote_total)}
        </p>

        <p className="mt-2 text-sm">
          {formatCurrency(quote.price_per_book)}
          {' '}per book · Excluding VAT
        </p>
      </div>

      <p className="mt-3 text-sm">
        Labour: {Number(quote.labour_hours)
          .toFixed(2)} hours
      </p>

      <p className="text-sm">
        Machine time: {Number(quote.machine_hours)
          .toFixed(2)} hours
      </p>

      <p className="mt-3 text-xs text-gray-500">
        Status: {result?.status}
      </p>
    </section>
  )
}