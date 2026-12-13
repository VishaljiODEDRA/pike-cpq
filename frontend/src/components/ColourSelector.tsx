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
    <div className="grid grid-cols-2 gap-2">
      {colours.map(colour => (
        <label
          key={colour.id}
          className="flex items-center gap-2
                     rounded-lg border p-2"
        >
          <input
            type="checkbox"
            checked={selected.includes(colour.id)}
            onChange={() => toggle(colour.id)}
          />

          <span
            className="h-5 w-5 rounded border"
            style={{
              backgroundColor: colour.hex
            }}
            aria-hidden="true"
          />

          <span className="text-sm">
            {colour.name}
          </span>
        </label>
      ))}
    </div>
  )
}