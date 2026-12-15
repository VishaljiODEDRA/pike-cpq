import type {
  QuoteResponse
} from '../types/quote'

import CostBreakdown from './CostBreakdown'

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

  if (result?.valid === false) {
    return (
      <section
        className="rounded-xl border border-red-200
                  bg-red-50 p-5"
        role="alert"
      >

        <h2 className="text-lg font-semibold text-red-800">
          Quotation unavailable
        </h2>

        <p className="mt-2 text-sm text-red-700">
          Please correct the following errors before
          calculating your quotation.
        </p>

        <ul className="mt-3 list-disc space-y-2
                      pl-5 text-sm text-red-700">

          {result.issues
            .filter(issue => issue.severity === 'error')
            .map((issue, index) => (
              <li key={`${issue.rule_id}-${index}`}>
                {issue.message}
              </li>
            ))}

        </ul>

      </section>
    )
  }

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

      <div className="mb-4 rounded-lg bg-gray-50 p-4">
        <h3 className="mb-2 font-semibold">
          Material consumption
        </h3>

        <p className="text-sm">
          Total material required
        </p>

        <p className="text-xl font-semibold">
          {Number(quote.material_area_m2).toFixed(3)} m²
        </p>

        {quote.material_breakdown.map(material => (
          <div
            key={material.material_id}
            className="mt-2 flex justify-between text-sm"
          >
            <span>{material.material_name}</span>

            <span>
              {Number(material.gross_area_m2).toFixed(3)} m²
            </span>
          </div>
        ))}

      </div>

      <div className="mb-4 rounded-lg border p-4">
        <h3 className="mb-2 font-semibold">
          Job complexity
        </h3>

        <p className="font-medium text-[#356B5B]">
          {quote.complexity.level}
        </p>

        <p className="mt-1 text-sm">
          Score: {quote.complexity.score}
        </p>

        <p className="text-sm">
          Production time multiplier:
          {' '}{quote.complexity.multiplier}×
        </p>

        {quote.complexity.reasons.length > 0 && (
          <ul className="mt-3 list-disc pl-5 text-sm">
            {quote.complexity.reasons.map(reason => (
              <li key={reason}>{reason}</li>
            ))}
          </ul>
        )}

      </div>

      <div className="space-y-2">
        <CostBreakdown quote={quote} />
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

      <div className="mt-4 space-y-1 border-t pt-4 text-sm">
        {result?.generated_on && (
          <p>
            Generated:
            {' '}
            {new Date(
              `${result.generated_on}T00:00:00`
            ).toLocaleDateString('en-GB')}
          </p>
        )}

        {result?.valid_until && (
          <p>
            Valid until:
            {' '}
            {new Date(
              `${result.valid_until}T00:00:00`
            ).toLocaleDateString('en-GB')}
          </p>
        )}

        {result?.versions && (
          <>
            <p>
              Rules version: {result.versions.rules}
            </p>

            <p>
              Materials version: {result.versions.materials}
            </p>

            <p>
              Production version: {result.versions.production}
            </p>

            <p>
              Shipping version: {result.versions.shipping}
            </p>
          </>
        )}

      </div>

      <p className="mt-3 text-xs text-gray-500">
        Status: {result?.status}
      </p>
    </section>
  )
}