import type {
  PublicRules,
  QuoteRequest,
  UpdateQuoteForm,
} from '../types/quote'

interface Props {
  form: QuoteRequest
  rules: PublicRules | null
  updateForm: UpdateQuoteForm
  errors?: Record<string, string>
}

export default function OrderConfiguration({
  form,
  rules,
  updateForm,
  errors = {},
}: Props) {

  const inputClass = [
    'mt-1 block w-full rounded-lg',
    'border border-gray-300 p-3',
  ].join(' ')

  return (
    <section className="grid grid-cols-1 gap-4
                        rounded-xl border border-gray-200
                        bg-white p-5 sm:grid-cols-2">

      <h2 className="text-lg font-semibold sm:col-span-2">
        03 — Order specification
      </h2>

      <label className="sm:col-span-2">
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
          className={inputClass}
          aria-invalid={Boolean(errors.number_of_books)}
          aria-describedby={
          errors.number_of_books
              ? 'number-of-books-error'
              : undefined
          }
          />

          {errors.number_of_books && (
          <span
              id="number-of-books-error"
              className="text-sm text-red-700"
          >
              {errors.number_of_books}
          </span>
          )}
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
          className={inputClass}
        aria-invalid={Boolean(errors.swatch_width_mm)}
        aria-describedby={
        errors.swatch_width_mm
            ? 'swatch-width-error'
            : undefined
        }
        />

        {errors.swatch_width_mm && (
            <span
                id="swatch-width-error"
                className="text-sm text-red-700"
            >
                {errors.swatch_width_mm}
            </span>
            )}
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
          className={inputClass}
        aria-invalid={Boolean(errors.swatch_height_mm)}
        aria-describedby={
        errors.swatch_height_mm
            ? 'swatch-height-error'
            : undefined
        }
        />

        {errors.swatch_height_mm && (
        <span
            id="swatch-height-error"
            className="text-sm text-red-700"
        >
            {errors.swatch_height_mm}
        </span>
        )}
      </label>

      <label>
        Binding

        <select
          value={form.binding_type}
          onChange={event => updateForm(
            'binding_type',
            event.target.value as QuoteRequest['binding_type']
          )}
          className={inputClass}
        aria-invalid={Boolean(errors.binding_type)}
        aria-describedby={
        errors.binding_type
            ? 'binding-type-error'
            : undefined
        }
        >
          <option value="standard">Standard</option>
          <option value="premium">Premium</option>
        </select>

        {errors.binding_type && (
        <span
            id="binding-type-error"
            className="text-sm text-red-700"
        >
            {errors.binding_type}
        </span>
        )}
      </label>

      <label>
        Shipping

        <select
          value={form.shipping_method}
          onChange={event => updateForm(
            'shipping_method',
            event.target.value as QuoteRequest['shipping_method']
          )}
          className={inputClass}
            aria-invalid={Boolean(errors.shipping_method)}
            aria-describedby={
            errors.shipping_method
                ? 'shipping-method-error'
                : undefined
            }
        >
          <option value="standard">Standard</option>
          <option value="express">Express</option>
        </select>

        {errors.shipping_method && (
        <span
            id="shipping-method-error"
            className="text-sm text-red-700"
        >
            {errors.shipping_method}
        </span>
        )}
      </label>

      <label className="sm:col-span-2">
        Required delivery date

        <input
          type="date"
          required
          value={form.required_date}
          onChange={event => updateForm(
            'required_date',
            event.target.value
          )}
          className={inputClass}
        aria-invalid={Boolean(errors.required_date)}
        aria-describedby={
        errors.required_date
            ? 'required-date-error'
            : undefined
        }
        />

        {errors.required_date && (
        <span
            id="required-date-error"
            className="text-sm text-red-700"
        >
            {errors.required_date}
        </span>
        )}
      </label>

      <label className="sm:col-span-2">
        Gross margin (%)

        <input
          type="number"
          required
          step="1"
          min={rules
            ? Number(rules.minimum_margin) * 100
            : undefined}
          max={rules
            ? Number(rules.maximum_margin) * 100
            : undefined}
          value={Math.round(Number(form.margin) * 100)}
          onChange={event => updateForm(
            'margin',
            (Number(event.target.value) / 100).toFixed(2)
          )}
          className={inputClass}

        aria-invalid={Boolean(errors.margin)}
        aria-describedby={
        errors.margin
            ? 'margin-error'
            : undefined
        }
        />

        {errors.margin && (
        <span
            id="margin-error"
            className="text-sm text-red-700"
        >
            {errors.margin}
        </span>
        )}
      </label>

      <label className="sm:col-span-2">
        Additional requirements

        <textarea
          rows={3}
          maxLength={2000}
          value={form.additional_requirements}
          onChange={event => updateForm(
            'additional_requirements',
            event.target.value
          )}
          className={inputClass}
          aria-invalid={Boolean(errors.additional_requirements)}
        aria-describedby={
        errors.additional_requirements
            ? 'additional-requirements-error'
            : undefined
        }
        />

        {errors.additional_requirements && (
        <span
            id="additional-requirements-error"
            className="text-sm text-red-700"
        >
            {errors.additional_requirements}
        </span>
        )}
      </label>

    </section>
  )
}