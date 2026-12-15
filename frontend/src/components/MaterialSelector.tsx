import type {
  Material,
  MaterialSelection,
} from '../types/quote'

import ColourSelector from './ColourSelector'

interface Props {
  materials: Material[]
  selected: MaterialSelection[]
  maximumSwatches?: number
  onChange: (value: MaterialSelection[]) => void
  error?: string
}

export default function MaterialSelector({
  materials,
  selected,
  maximumSwatches,
  onChange,
  error,
}: Props) {

  const swatchCount = selected.reduce(
    (total, material) =>
      total + material.colour_ids.length,
    0
  )

  function toggleMaterial(
    id: string,
    checked: boolean
  ) {

    if (checked) {
      onChange([
        ...selected,
        {
          material_id: id,
          colour_ids: [],
        },
      ])
    } else {
      onChange(
        selected.filter(
          item => item.material_id !== id
        )
      )
    }
  }

  function updateColours(
    materialId: string,
    colourIds: string[]
  ) {

    onChange(
      selected.map(item =>
        item.material_id === materialId
          ? {
              ...item,
              colour_ids: colourIds,
            }
          : item
      )
    )
  }

  return (
    <section className="rounded-xl border
                        border-gray-200 bg-white p-5">

      <h2 className="mb-4 text-lg font-semibold">
        02 — Materials and colours
      </h2>

      <div className="mb-5">
        <div className="mb-2 flex flex-wrap
                        items-center justify-between gap-2">

            <span className="text-sm font-medium">
            Sample book capacity
            </span>

            <span
            aria-live="polite"
            className={`text-sm font-semibold ${
                maximumSwatches !== undefined
                && swatchCount > maximumSwatches
                ? 'text-red-700'
                : 'text-[#356B5B]'
            }`}
            >
            {swatchCount} / {maximumSwatches ?? '—'} swatches
            </span>

        </div>

        {maximumSwatches !== undefined
            && maximumSwatches > 0 && (

            <div
            className="h-2.5 w-full overflow-hidden
                        rounded-full bg-gray-200"
            aria-hidden="true"
            >

            <div
                className={`h-full rounded-full
                            transition-all duration-300 ${
                swatchCount > maximumSwatches
                    ? 'bg-red-600'
                    : swatchCount === maximumSwatches
                    ? 'bg-amber-500'
                    : 'bg-[#356B5B]'
                }`}
                style={{
                width: `${Math.min(
                    (swatchCount / maximumSwatches) * 100,
                    100
                )}%`,
                }}
            />

            </div>
        )}

        {maximumSwatches !== undefined
            && swatchCount === maximumSwatches && (

            <p className="mt-2 text-sm text-amber-700">
            Maximum sample book capacity reached.
            </p>
        )}

        {maximumSwatches !== undefined
            && swatchCount > maximumSwatches && (

            <p role="alert" className="mt-2 text-sm text-red-700">
            Capacity exceeded. Remove
            {' '}{swatchCount - maximumSwatches}
            {' '}swatch(es) to continue.
            </p>
        )}

        </div>

      {materials.map(material => {

        const selection = selected.find(
          item => item.material_id === material.id
        )

        return (
          <div
            key={material.id}
            className="mb-3 rounded-lg
                       border border-gray-200 p-4"
          >

            <label className="flex items-center gap-3">

              <input
                type="checkbox"
                checked={Boolean(selection)}
                onChange={event => toggleMaterial(
                  material.id,
                  event.target.checked
                )}
                className="accent-[#356B5B]"
              />

              {material.name}

            </label>

            {selection && (
              <div className="mt-3">

                <ColourSelector
                  colours={material.colours}
                  selected={selection.colour_ids}
                  onChange={ids => updateColours(
                    material.id,
                    ids
                  )}
                />

                {selection.colour_ids.length === 0 && (
                  <p className="mt-2 text-sm text-red-700">
                    Select at least one colour for
                    {' '}{material.name}.
                  </p>
                )}

              </div>
            )}

          </div>
        )
      })}

      {error && (
        <p role="alert" className="text-sm text-red-700">
          {error}
        </p>
      )}

    </section>
  )
}