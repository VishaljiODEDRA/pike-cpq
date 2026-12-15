interface Props {
  value: string
  onChange: (value: string) => void
  error?: string
}

export default function CustomerDetails({
  value,
  onChange,
  error,
}: Props) {
  return (
    <section className="rounded-xl border
                        border-gray-200 bg-white p-5">

      <h2 className="mb-4 text-lg font-semibold">
        01 — Customer details
      </h2>

      <label
        htmlFor="customer"
        className="block font-medium"
      >
        Customer name
      </label>

      <input
        id="customer"
        type="text"
        required
        maxLength={150}
        autoComplete="organization"
        placeholder="Example Interiors Ltd"
        value={value}
        onChange={event => onChange(event.target.value)}
        aria-invalid={Boolean(error)}
        aria-describedby={
          error ? 'customer-error' : undefined
        }
        className="mt-2 w-full rounded-lg
                   border border-gray-300 p-3"
      />

      {error && (
        <p
          id="customer-error"
          className="mt-2 text-sm text-red-700"
        >
          {error}
        </p>
      )}

    </section>
  )
}