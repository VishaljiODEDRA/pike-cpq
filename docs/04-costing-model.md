# 04 — Costing Model

**Project:** PikeCPQ — Smart Textile Configuration, Costing and Quotation System

**Author:** Vishalji Odedra  
**Date:** 15 December 2026

---

## 1. Costing approach

When developing the costing model, I considered what would actually be involved in producing a sample book, starting with the fabric required for each swatch and working through to the delivery of the finished order.

An order for 100 sample books containing a single cotton swatch will require different materials, handling and production time from an order containing several colours of velvet and linen.

I therefore developed the model around individual manufacturing activities so that the designer can understand how each part of the order contributes to the final quotation.

The model also distinguishes between fixed costs, such as machine setup, and variable costs that increase with the number of swatches or sample books produced.

All rates and production assumptions used in this document are illustrative.

![PikeCPQ costing calculation workflow](diagrams/06-costing-model.png)

*Figure 1 — Calculation process from customer configuration to the proposed selling price.*

## 2. Material consumption and wastage

Material consumption depends on the dimensions of each swatch, the number of colours selected and the quantity of sample books required.

The calculation is performed separately for each material because fabrics have different prices, wastage allowances and handling requirements.

| Material | Cost per m² | Wastage allowance | Handling multiplier |
|---|---:|---:|---:|
| Cotton | £8.00 | 8% | 1.00× |
| Linen | £12.00 | 10% | 1.10× |
| Velvet | £18.00 | 12% | 1.25× |
| Polyester | £6.00 | 7% | 1.00× |

### Worked example

Consider an order for 100 sample books, each containing one white cotton swatch measuring 100 × 150 mm.

| Calculation | Working | Result |
|---|---|---:|
| Area per swatch | (100 × 150) ÷ 1,000,000 | 0.015 m² |
| Total swatches | 100 × 1 | 100 |
| Net material area | 100 × 0.015 | 1.50 m² |
| Wastage allowance | 1.50 × 0.08 | 0.12 m² |
| Total material required | 1.50 + 0.12 | 1.62 m² |
| Material cost | 1.62 × £8.00 | **£12.96** |

The wastage allowance accounts for additional fabric required during production. Only the material incorporated into the finished sample books contributes to the estimated shipping weight.

## 3. Labour and machine costs

I calculated labour and machine costs separately because they represent different manufacturing resources and may operate concurrently.

The model considers the following production activities.

| Activity | Time allowance | Hourly rate |
|---|---|---:|
| Labour setup | 30 minutes per order | £16.00 |
| Cutting labour | 0.10 minutes per swatch | £16.00 |
| Assembly | 0.15 minutes per swatch | £15.00 |
| Quality control | 0.50 minutes per book | £18.00 |
| Machine setup | 30 minutes per order | £25.00 |
| Machine cutting | 0.08 minutes per swatch | £25.00 |
| Machine binding | 0.75 minutes per book | £20.00 |

The cost of each activity is calculated by converting the estimated minutes into hours and applying the relevant hourly rate.

```text
Activity cost = (Estimated minutes ÷ 60) × Hourly rate
```

For the standard cotton example, the resulting resource requirements are:

| Resource | Estimated time | Cost |
|---|---:|---:|
| Labour | 1 hour 45 minutes | £29.42 |
| Machinery | 1 hour 53 minutes | £40.83 |

These estimates represent resource usage. The actual elapsed manufacturing time would depend on how production activities are scheduled.

## 4. Job complexity

Some sample books require additional manufacturing effort because of the materials, dimensions or finishing requirements involved.

I introduced a configurable scoring model to represent these differences.

| Complexity factor | Score |
|---|---:|
| Multiple materials | +2 |
| More than 20 distinct swatches | +2 |
| Specialist material handling | +3 |
| Premium binding | +2 |
| Non-standard swatch dimensions | +2 |

The combined score determines the production time multiplier.

| Classification | Score | Multiplier |
|---|---|---:|
| Standard | 0–2 | 1.00× |
| Moderate | 3–5 | 1.15× |
| Complex | 6–8 | 1.35× |
| Bespoke | 9 and above | 1.60× |

For example, a sample book containing velvet and linen receives two points for multiple materials and three points for specialist handling.

The resulting score of five classifies the order as Moderate, applying a 1.15× multiplier to the relevant cutting, assembly and machine activities.

Material-specific handling multipliers are applied separately to cutting activities. Fixed setup time and quality control allowances remain unchanged by the complexity classification.

These assumptions would require comparison with actual production records to establish whether they accurately represent the additional work involved.

## 5. Binding, packaging and shipping

Binding and packaging costs are calculated according to the number of sample books ordered.

| Item | Cost per book |
|---|---:|
| Standard binding | £1.50 |
| Premium binding | £3.50 |
| Packaging | £0.75 |

Shipping is estimated using the combined weight of the finished swatches, binding materials and packaging.

| Delivery method | Base charge | Cost per kg |
|---|---:|---:|
| Standard | £8.00 | £0.80 |
| Express | £15.00 | £1.50 |

For the cotton example, the estimated finished order weight is 14.375 kg.

```text
Shipping cost = Base charge + (Weight × Rate per kg)

              = £8.00 + (14.375 × £0.80)

              = £19.50
```

## 6. Proposed quotation and gross profit margin

The production costs are combined with shipping to establish the total estimated order cost.

Continuing with the example of 100 cotton sample books:

| Cost component | Amount |
|---|---:|
| Materials | £12.96 |
| Labour | £29.42 |
| Machinery | £40.83 |
| Standard binding | £150.00 |
| Packaging | £75.00 |
| **Production cost** | **£308.21** |
| Shipping | £19.50 |
| **Total cost** | **£327.71** |

I used a gross profit margin calculation because it allows the designer to specify the proportion of the selling price that should remain as gross profit.

```text
Selling price = Total cost ÷ (1 − Target gross margin)
```

Applying a target gross margin of 30%:

```text
Selling price = £327.71 ÷ (1 − 0.30)

              = £327.71 ÷ 0.70

              = £468.16
```

| Quotation summary | Amount |
|---|---:|
| Total cost | £327.71 |
| Gross profit | £140.45 |
| Target gross margin | 30% |
| **Proposed quotation** | **£468.16** |
| Price per sample book | £4.68 |

The current configuration applies the gross margin to the combined production and shipping costs. Shipping can alternatively be passed on at cost through the external shipping configuration.

All prices are expressed in pounds sterling and exclude VAT.

## 7. Effect of order volume and material complexity

To examine how the costing model responds to different customer requirements, I compared three order configurations using standard swatch dimensions, standard binding, standard shipping and a 30% gross margin.

| Calculation | Cotton | Cotton | Velvet and linen |
|---|---:|---:|---:|
| Sample books | 100 | 200 | 100 |
| Swatches per book | 1 | 1 | 7 |
| Total swatches | 100 | 200 | 700 |
| Complexity | Standard | Standard | Moderate |
| Material cost | £12.96 | £25.92 | £180.36 |
| Labour cost | £29.42 | £50.83 | £78.64 |
| Machine cost | £40.83 | £69.17 | £73.07 |
| Binding | £150.00 | £300.00 | £150.00 |
| Packaging | £75.00 | £150.00 | £75.00 |
| Shipping | £19.50 | £31.00 | £22.44 |
| **Total cost** | **£327.71** | **£626.92** | **£579.51** |
| **Proposed quotation** | **£468.16** | **£895.60** | **£827.87** |
| **Price per book** | **£4.68** | **£4.48** | **£8.28** |

The third example contains four velvet colours and three linen colours.

An interesting observation is that doubling the cotton order reduces the estimated price per book from £4.68 to £4.48. This occurs because fixed setup costs and the base shipping charge are distributed across a larger quantity.

The velvet and linen example demonstrates how material selection, additional swatches and manufacturing complexity influence the cost of an order, even when the number of sample books remains unchanged.

## 8. Financial accuracy and limitations

The costing engine uses Python's `Decimal` type with `ROUND_HALF_UP` rounding for monetary values. Material line items and monetary cost components are rounded to two decimal places.

The total quotation is the authoritative selling price. The displayed price per book is rounded independently, which can result in a small difference when multiplied by the order quantity.

The model currently uses estimated manufacturing rates and simplified production assumptions. Factors such as fabric roll widths, cutting layouts, pattern alignment, equipment availability and actual production efficiency would require further investigation.

I would validate the model by comparing estimated costs against completed manufacturing orders and discussing significant differences with production staff and estimators.

Further details are provided in the [manufacturing assumptions](08-assumptions.md) and [testing report](05-testing-report.md).