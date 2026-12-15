import type { Colour } from '../types/quote'

interface Props {
  colours: Colour[]
  selected: string[]
  onChange: (ids: string[]) => void
}

export default function ColourSelector({
  colours,
  selected,
  onChange,
}: Props) {

  function toggle(id: string) {
    onChange(
      selected.includes(id)
        ? selected.filter(value => value !== id)
        : [...selected, id]
    )
  }

  return (
    <div className="grid grid-cols-2 gap-2
                sm:grid-cols-3 xl:grid-cols-4">
      {colours.map(colour => (
        <label
          key={colour.id}
          className={`flex cursor-pointer items-center
                      gap-2 rounded-lg border p-2
                      transition-colors
                      ${
                        selected.includes(colour.id)
                          ? 'border-[#356B5B] bg-green-50'
                          : 'border-gray-200 bg-white hover:bg-gray-50'
                      }`}
        >
          <input
            type="checkbox"
            checked={selected.includes(colour.id)}
            onChange={() => toggle(colour.id)}
          />

          <span
            className="h-6 w-6 shrink-0 rounded-md
                      border border-gray-300 shadow-sm"
            style={{
              backgroundColor: colour.hex
            }}
            aria-hidden="true"
          />

          <span className="min-w-0 wrap-break-word text-sm">
            {colour.name}
          </span>
        </label>
      ))}
    </div>
  )
}