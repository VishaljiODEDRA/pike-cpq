import {
  act,
  fireEvent,
  render,
  screen,
} from '@testing-library/react'

import userEvent from '@testing-library/user-event'

import {
  beforeEach,
  expect,
  test,
  vi,
} from 'vitest'

import QuoteConfigurator from '../pages/QuoteConfigurator'

import * as api from '../services/api'

import type {
  PublicRules,
  QuoteRequest,
  QuoteResponse,
} from '../types/quote'

vi.mock('../services/api')

const catalogue = {
  version: '1.1.0',

  materials: [
    {
      id: 'cotton',
      name: 'Cotton',

      colours: [
        {
          id: 'white',
          name: 'White',
          hex: '#F5F5F0',
        },
        {
          id: 'navy',
          name: 'Navy',
          hex: '#233954',
        },
      ],
    },

    {
      id: 'linen',
      name: 'Linen',

      colours: [
        {
          id: 'cream',
          name: 'Cream',
          hex: '#E0D6C1',
        },
      ],
    },
  ],
}

const rules: PublicRules = {
  version: '1.0.0',

  minimum_books: 10,
  maximum_books: 10000,

  maximum_swatches_per_book: 60,

  minimum_swatch_dimension_mm: 50,
  maximum_swatch_dimension_mm: 300,

  minimum_margin: '0.15',
  maximum_margin: '0.50',
  default_margin: '0.30',

  minimum_lead_time_days: 3,
}

const order: QuoteRequest = {
  customer_name: 'Example Interiors',

  materials: [
    {
      material_id: 'cotton',
      colour_ids: ['white'],
    },
  ],

  number_of_books: 100,

  swatch_width_mm: 100,
  swatch_height_mm: 150,

  binding_type: 'standard',
  shipping_method: 'standard',

  required_date: '2027-01-15',

  margin: '0.30',

  additional_requirements: '',
}

const validQuote: QuoteResponse = {
  valid: true,

  status: 'proposed',

  issues: [],

  generated_on: '2026-12-15',
  valid_until: '2027-01-14',

  versions: {
    materials: '1.1.0',
    rules: '1.0.0',
    production: '1.0.0',
    shipping: '1.0.0',
  },

  quotation: {
    currency: 'GBP',

    distinct_swatches: 1,
    total_swatches: 100,

    material_area_m2: '1.62',

    material_breakdown: [
      {
        material_id: 'cotton',
        material_name: 'Cotton',
        swatch_quantity: 100,
        net_area_m2: '1.50',
        gross_area_m2: '1.62',
        cost: '12.96',
      },
    ],

    material_cost: '12.96',

    labour_hours: '1.75',
    labour_cost: '29.42',

    machine_hours: '1.8833',
    machine_cost: '40.83',

    binding_cost: '150.00',
    packaging_cost: '75.00',

    shipping_weight_kg: '14.375',
    shipping_cost: '19.50',

    production_cost: '308.21',
    total_cost: '327.71',

    target_margin: '0.30',
    effective_margin: '0.30000427',

    profit: '140.45',

    quote_total: '468.16',
    price_per_book: '4.68',

    vat_included: false,

    complexity: {
      score: 0,
      level: 'Standard',
      multiplier: '1.00',
      reasons: [],
    },
  },
}

beforeEach(() => {

  vi.resetAllMocks()

  vi.mocked(
    api.getMaterials
  ).mockResolvedValue(catalogue)

  vi.mocked(
    api.getRules
  ).mockResolvedValue(rules)

  vi.mocked(
    api.calculateQuote
  ).mockResolvedValue(validQuote)

  vi.mocked(
    api.saveQuote
  ).mockResolvedValue({
    id: '1000',
    result: validQuote,
  })

  vi.mocked(
    api.getQuote
  ).mockResolvedValue({
    id: '1000',
    status: 'proposed',
    request: order,
    result: validQuote,
  })

})

const button = (name: string) =>
  screen.getByRole('button', { name })

const checkbox = (name: string) =>
  screen.getByRole('checkbox', { name })

const lookup = () =>
  screen.getByLabelText('Retrieve saved quotation')

function pending<T>() {

  let resolve!: (value: T) => void

  const promise = new Promise<T>(done => {
    resolve = done
  })

  return {
    promise,
    resolve,
  }
}

async function openForm() {

  const user = userEvent.setup()

  render(<QuoteConfigurator />)

  await screen.findByRole('checkbox', {
    name: 'Cotton',
  })

  return user
}

async function fillForm() {

  const user = await openForm()

  await user.type(
    screen.getByLabelText('Customer name'),
    order.customer_name
  )

  fireEvent.change(
    screen.getByLabelText(/Required delivery date/i),
    {
      target: {
        value: order.required_date,
      },
    }
  )

  await user.click(
    checkbox('Cotton')
  )

  await user.click(
    checkbox('White')
  )

  return user
}

async function calculate() {

  const user = await fillForm()

  await user.click(
    button('Calculate quotation')
  )

  await screen.findByTestId('quote-total')

  return user
}

test(
  'loads materials and rules before enabling calculation',
  async () => {

    const loading = pending<typeof catalogue>()

    vi.mocked(
      api.getMaterials
    ).mockReturnValueOnce(loading.promise)

    render(<QuoteConfigurator />)

    expect(
      screen.getByText(
        /Loading materials and manufacturing rules/i
      )
    ).toBeVisible()

    expect(
      button('Calculate quotation')
    ).toBeDisabled()

    await act(async () => {
      loading.resolve(catalogue)
    })

    expect(
      checkbox('Cotton')
    ).toBeVisible()

    expect(
      checkbox('Linen')
    ).toBeVisible()

    expect(
      screen.getByText('0 / 60 swatches')
    ).toBeVisible()

    expect(
      button('Calculate quotation')
    ).toBeEnabled()

    expect(
      button('Save quotation')
    ).toBeDisabled()
  }
)

test(
  'shows and hides colours when a material is toggled',
  async () => {

    const user = await openForm()

    expect(
      screen.queryByRole('checkbox', {
        name: 'White',
      })
    ).toBeNull()

    await user.click(
      checkbox('Cotton')
    )

    expect(
      checkbox('White')
    ).toBeVisible()

    expect(
      checkbox('Navy')
    ).toBeVisible()

    await user.click(
      checkbox('Cotton')
    )

    expect(
      screen.queryByRole('checkbox', {
        name: 'White',
      })
    ).toBeNull()
  }
)

test(
  'counts selected colours and submits their IDs',
  async () => {

    const user = await fillForm()

    await user.click(
      checkbox('Navy')
    )

    expect(
      screen.getByText('2 / 60 swatches')
    ).toBeVisible()

    await user.click(
      checkbox('Navy')
    )

    expect(
      screen.getByText('1 / 60 swatches')
    ).toBeVisible()

    await user.click(
      button('Calculate quotation')
    )

    expect(
      api.calculateQuote
    ).toHaveBeenCalledWith(order)
  }
)

test(
  'blocks submission if no material is selected',
  async () => {

    const user = await fillForm()

    await user.click(
      checkbox('Cotton')
    )

    await user.click(
      button('Calculate quotation')
    )

    expect(
      screen.getByRole('alert')
    ).toHaveTextContent(
      'Select at least one material.'
    )

    expect(
      api.calculateQuote
    ).not.toHaveBeenCalled()
  }
)

test(
  'blocks submission if a material has no colour',
  async () => {

    const user = await fillForm()

    await user.click(
      checkbox('White')
    )

    await user.click(
      button('Calculate quotation')
    )

    expect(
      screen.getByRole('alert')
    ).toHaveTextContent(
      'Select a colour for each material.'
    )

    expect(
      api.calculateQuote
    ).not.toHaveBeenCalled()
  }
)

test(
  'uses the capacity limit supplied by the API',
  async () => {

    vi.mocked(
      api.getRules
    ).mockResolvedValueOnce({
      ...rules,
      maximum_swatches_per_book: 1,
    })

    const user = await fillForm()

    expect(
      screen.getByText(
        'Maximum sample book capacity reached.'
      )
    ).toBeVisible()

    await user.click(
      checkbox('Navy')
    )

    expect(
      screen.getByRole('alert')
    ).toHaveTextContent(
      'Capacity exceeded'
    )

    await user.click(
      checkbox('Navy')
    )

    expect(
      screen.queryByRole('alert')
    ).toBeNull()
  }
)

test(
  'TC23 displays the quotation and enables saving',
  async () => {

    await calculate()

    expect(
      screen.getByTestId('quote-total')
    ).toHaveTextContent('£468.16')

    expect(
      screen.getByText('100 total swatches')
    ).toBeVisible()

    expect(
      screen.getByText('£12.96')
    ).toBeVisible()

    expect(
      screen.getByText('£327.71')
    ).toBeVisible()

    expect(
      screen.getByText(
        'Materials version: 1.1.0'
      )
    ).toBeVisible()

    expect(
      button('Save quotation')
    ).toBeEnabled()
  }
)

test(
  'TC24 shows the rejected date and prevents saving',
  async () => {

    const message =
      'Insufficient time to complete the order.'

    vi.mocked(
      api.calculateQuote
    ).mockResolvedValueOnce({

      valid: false,

      status: 'invalid',

      quotation: null,

      issues: [
        {
          rule_id: 'BR09',
          field: 'required_date',
          message,
          severity: 'error',
        },
      ],
    })

    const user = await fillForm()

    const date = screen.getByLabelText(
      /Required delivery date/i
    )

    fireEvent.change(date, {
      target: {
        value: '2026-12-16',
      },
    })

    await user.click(
      button('Calculate quotation')
    )

    expect(
      await screen.findByRole('heading', {
        name: 'Quotation unavailable',
      })
    ).toBeVisible()

    expect(date).toHaveAttribute(
      'aria-invalid',
      'true'
    )

    expect(date).toHaveAccessibleDescription(
      message
    )

    expect(
      screen.queryByTestId('quote-total')
    ).toBeNull()

    expect(
      button('Save quotation')
    ).toBeDisabled()
  }
)

test(
  'disables controls while a calculation is pending',
  async () => {

    const calculation = pending<QuoteResponse>()

    vi.mocked(
      api.calculateQuote
    ).mockReturnValueOnce(calculation.promise)

    const user = await fillForm()

    await user.type(
      lookup(),
      '1000'
    )

    expect(
      button('Load quotation')
    ).toBeEnabled()

    await user.click(
      button('Calculate quotation')
    )

    expect(
      button('Processing...')
    ).toBeDisabled()

    expect(
      button('Save quotation')
    ).toBeDisabled()

    expect(
      button('Load quotation')
    ).toBeDisabled()

    expect(
      screen.getByLabelText('Customer name')
    ).toBeDisabled()

    await user.click(
      button('Processing...')
    )

    expect(
      api.calculateQuote
    ).toHaveBeenCalledTimes(1)

    await act(async () => {
      calculation.resolve(validQuote)
    })

    expect(
      button('Calculate quotation')
    ).toBeEnabled()

    expect(
      button('Save quotation')
    ).toBeEnabled()
  }
)

test(
  'TC25 retries a failed catalogue request',
  async () => {

    vi.mocked(
      api.getMaterials
    ).mockRejectedValueOnce(
      new Error('Offline')
    )

    const user = userEvent.setup()

    render(<QuoteConfigurator />)

    expect(
      await screen.findByRole('alert')
    ).toHaveTextContent(
      'Unable to load materials and manufacturing rules.'
    )

    expect(
      button('Calculate quotation')
    ).toBeDisabled()

    await user.click(
      button('Retry')
    )

    await screen.findByRole('checkbox', {
      name: 'Cotton',
    })

    expect(
      api.getMaterials
    ).toHaveBeenCalledTimes(2)

    expect(
      screen.queryByRole('alert')
    ).toBeNull()

    expect(
      button('Calculate quotation')
    ).toBeEnabled()
  }
)

test(
  'recovers from a failed calculation without losing the form',
  async () => {

    vi.mocked(
      api.calculateQuote
    ).mockRejectedValueOnce(
      new Error('Network offline')
    )

    const user = await fillForm()

    await user.click(
      button('Calculate quotation')
    )

    expect(
      await screen.findByRole('alert')
    ).toHaveTextContent(
      'Network offline'
    )

    expect(
      button('Save quotation')
    ).toBeDisabled()

    await user.click(
      button('Calculate quotation')
    )

    expect(
      await screen.findByTestId('quote-total')
    ).toHaveTextContent('£468.16')

    expect(
      api.calculateQuote
    ).toHaveBeenLastCalledWith(order)

    expect(
      screen.queryByRole('alert')
    ).toBeNull()
  }
)

test(
  'TC26 clears a previous total when quantity changes',
  async () => {

    const user = await calculate()

    await user.type(
      screen.getByLabelText(
        /Number of sample books/i
      ),
      '1'
    )

    expect(
      screen.queryByTestId('quote-total')
    ).toBeNull()

    expect(
      button('Save quotation')
    ).toBeDisabled()
  }
)

test(
  'TC27 saves once and displays the four-digit reference',
  async () => {

    const user = await calculate()

    await user.click(
      button('Save quotation')
    )

    expect(
      await screen.findByRole('status')
    ).toHaveTextContent(
      /Saved quotation:\s*1000/
    )

    expect(
      api.saveQuote
    ).toHaveBeenCalledWith(order)

    expect(
      lookup()
    ).toHaveValue('1000')

    expect(
      button('Save quotation')
    ).toBeDisabled()

    expect(
      api.saveQuote
    ).toHaveBeenCalledTimes(1)
  }
)

test(
  'TC28 retrieves a four-digit quote without recalculation',
  async () => {

    const user = await openForm()

    await user.type(
      lookup(),
      '100'
    )

    expect(
      button('Load quotation')
    ).toBeDisabled()

    await user.type(
      lookup(),
      '0'
    )

    await user.click(
      button('Load quotation')
    )

    expect(
      await screen.findByTestId('quote-total')
    ).toHaveTextContent('£468.16')

    expect(
      api.getQuote
    ).toHaveBeenCalledWith('1000')

    expect(
      screen.getByLabelText('Customer name')
    ).toHaveValue(order.customer_name)

    expect(
      checkbox('White')
    ).toBeChecked()

    expect(
      api.calculateQuote
    ).not.toHaveBeenCalled()

    expect(
      button('Save quotation')
    ).toBeDisabled()
  }
)