import type {
  CostBreakdown as CostBreakdownData,
} from '../types/quote'

interface Props {
  quote: CostBreakdownData
}

const formatCurrency = (value: string) =>
  new Intl.NumberFormat('en-GB', {
    style: 'currency',
    currency: 'GBP',
  }).format(Number(value))

export default function CostBreakdown({
  quote,
}: Props) {

  const costs = [
    ['Materials', quote.material_cost],
    ['Labour', quote.labour_cost],
    ['Machine time', quote.machine_cost],
    ['Binding', quote.binding_cost],
    ['Packaging', quote.packaging_cost],
    ['Shipping', quote.shipping_cost],
  ]

  return (
    <div className="space-y-3">

      <h3 className="font-semibold">
        Cost breakdown
      </h3>

      {costs.map(([label, value]) => (
        <div
          key={label}
          className="flex justify-between text-sm"
        >
          <span>{label}</span>
          <span>{formatCurrency(value)}</span>
        </div>
      ))}

      <div className="flex justify-between
                      border-t pt-3 font-semibold">
        <span>Total cost</span>
        <span>
          {formatCurrency(quote.total_cost)}
        </span>
      </div>

      <div className="flex justify-between text-sm">
        <span>Gross profit</span>
        <span>
          {formatCurrency(quote.profit)}
        </span>
      </div>

      <div className="flex justify-between text-sm">
        <span>Target gross margin</span>
        <span>
          {(Number(quote.target_margin) * 100).toFixed(2)}%
        </span>
      </div>

      <div className="flex justify-between text-sm">
        <span>Effective gross margin</span>
        <span>
          {(Number(quote.effective_margin) * 100).toFixed(2)}%
        </span>
      </div>

    </div>
  )
}