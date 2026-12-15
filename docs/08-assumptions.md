# 08 — Manufacturing Assumptions and Prototype Limitations

**Project:** PikeCPQ — Smart Textile Configuration, Costing and Quotation System

**Author:** Vishalji Odedra  
**Date:** 15 December 2026

---

## 1. Purpose of this document

When developing PikeCPQ, one of the challenges was deciding how to represent a manufacturing process without access to actual production records, supplier prices, equipment specifications or established commercial policies.

The assessment brief allowed estimated values to be used for materials, labour, machinery and job complexity. I used this flexibility to develop a working quotation model that demonstrates how these factors could influence manufacturing decisions.

For example, I assumed that velvet requires more careful handling than cotton, that larger orders distribute setup costs across more sample books and that certain customer requirements need to be reviewed by an experienced employee.

These assumptions provide a starting point for exploring the quotation process and would need to be discussed with the people responsible for carrying out the work.

> All manufacturing rates, constraints and commercial policies described in this document are illustrative. They do not represent verified Pike Textiles operational data.

## 2. Customer and product assumptions

The prototype is based on the customer enquiry described in the assessment brief, involving a collection of upholstery swatches for a three-piece suite.

I interpreted this as a request for sample books that allow a customer to compare different fabrics and colours before making a purchasing decision.

The following assumptions define the product being quoted.

| Assumption | Interpretation |
|---|---|
| Primary user | A textile designer or employee responsible for preparing quotations. |
| Product | An upholstery sample book containing individual textile swatches. |
| Order structure | Each quotation represents one sample book design produced in a specified quantity. |
| Book contents | Every book within the same order contains identical materials and colours. |
| Swatch shape | All swatches are rectangular. |
| Swatch dimensions | The selected width and height apply to every swatch in the order. |
| Colour selection | Each unique material and colour combination represents one distinct swatch. |
| Customer information | A customer name is sufficient to identify the enquiry within the prototype. |

For example, selecting navy cotton and navy velvet produces two distinct swatches because the fabrics have different manufacturing and costing characteristics.

The model does not currently accommodate different sample book designs within a single quotation, individual swatch dimensions or different quantities of each colour within the same book.

The cost of manufacturing or upholstering the furniture itself falls outside the scope of this application.

## 3. Material catalogue and availability

I selected cotton, linen, velvet and polyester to demonstrate how fabrics with different costs, weights and handling requirements could affect a quotation.

Each material has 16 individual colour options, providing 64 available material and colour combinations.

| Material | Cost per m² | Weight per m² | Wastage | Handling multiplier |
|---|---:|---:|---:|---:|
| Cotton | £8.00 | 0.25 kg | 8% | 1.00× |
| Linen | £12.00 | 0.30 kg | 10% | 1.10× |
| Velvet | £18.00 | 0.45 kg | 12% | 1.25× |
| Polyester | £6.00 | 0.22 kg | 7% | 1.00× |

Cotton acts as a reference material within the model. Linen and velvet have higher handling allowances to demonstrate how differences in fabric characteristics could influence production effort.

The current catalogue assumes that:

- All listed materials and colours are available in sufficient quantities.
- Different colours of the same material have the same purchase price.
- Material prices remain constant regardless of order volume.
- The material weight is consistent across the fabric.
- Colour previews provide a visual indication of the selected colour.

Actual supplier availability, colour-specific pricing, minimum purchasing quantities, dye batches and volume discounts would need to be considered in a commercial implementation.

Screen colours may also differ from physical fabric samples due to lighting, texture and display settings.

## 4. Manufacturing constraints

The assessment brief suggested that a sample book might have a maximum capacity. I extended this idea to include other manufacturing constraints that could influence whether an enquiry can be accepted.

| Manufacturing rule | Assumed value | Reasoning |
|---|---|---|
| Minimum order | 10 books | Represents a minimum production quantity that may justify setup activities. |
| Maximum order | 10,000 books | Establishes an upper processing limit for the prototype. |
| Minimum swatches | 1 per book | A sample book must contain at least one fabric sample. |
| Maximum swatches | 60 per book | Represents a physical limitation on book thickness and binding capacity. |
| Minimum dimension | 50 mm | Represents a minimum usable fabric sample size. |
| Maximum dimension | 300 mm | Establishes an illustrative cutting and handling limit. |
| Standard dimensions | 100 × 150 mm | Provides a reference size for normal production. |
| Large order review | More than 1,000 books | Allows production capacity to be considered before confirmation. |

The catalogue contains more combinations than a single book can accommodate. This allows the capacity rule to be demonstrated through genuine selections in the interface.

One limitation is that the maximum capacity remains fixed at 60 swatches regardless of fabric thickness, swatch dimensions or binding type.

In practice, a book containing 60 lightweight polyester swatches might have different binding requirements from a book containing 60 heavier fabric samples.

I would investigate this relationship with the production team before establishing a permanent capacity rule.

## 5. Material consumption and wastage

The model estimates fabric consumption using the rectangular area of each swatch, the number of selected colours and the number of sample books required.

An additional percentage is applied to each material to represent anticipated wastage.

For example, if an order requires 1.50 m² of finished cotton swatches, an 8% wastage allowance increases the estimated purchasing requirement to 1.62 m².

This approach assumes that wastage increases proportionally with the quantity of fabric required.

Several practical manufacturing considerations remain outside the current calculation.

- Fabric roll widths and available roll lengths.
- Cutting layouts and the arrangement of swatches.
- Pattern matching and fabric direction.
- Material defects and rejected samples.
- Minimum supplier purchasing quantities.
- Reuse of offcuts from previous orders.
- Differences between manual and automated cutting.

These factors could affect both the quantity of fabric purchased and the amount remaining after production.

Only the fabric incorporated into the finished sample books contributes to the estimated shipping weight.

## 6. Labour and machine time

I separated labour and machine usage because they represent different manufacturing resources and may incur different costs.

The following rates and activity times are used by the prototype.

| Activity | Estimated time | Hourly rate |
|---|---|---:|
| Labour setup | 30 minutes per order | £16.00 |
| Cutting labour | 0.10 minutes per swatch | £16.00 |
| Assembly | 0.15 minutes per swatch | £15.00 |
| Quality control | 0.50 minutes per book | £18.00 |
| Machine setup | 30 minutes per order | £25.00 |
| Machine cutting | 0.08 minutes per swatch | £25.00 |
| Machine binding | 0.75 minutes per book | £20.00 |

### 6.1 Setup and production activities

The model assumes that each order requires one labour setup period and one machine setup period, regardless of the number of books produced.

This allows the prototype to demonstrate how larger orders can distribute fixed setup costs across a greater number of finished products.

For example, the estimated selling price per book decreases from £4.68 to £4.48 when the standard cotton order increases from 100 to 200 books.

In practice, larger orders might require additional production batches, equipment adjustments or material changeovers.

### 6.2 Resource usage

Labour and machine hours represent the estimated amount of each resource required to complete an order.

A worker may prepare materials while a machine is operating, and multiple production activities may take place simultaneously.

Consequently, the combined labour and machine hours cannot be used directly to determine the delivery date.

### 6.3 Production limitations

The current model assumes consistent production rates throughout the order.

It does not explicitly account for:

- Operator experience and individual productivity.
- Staff availability, breaks or overtime.
- Machine breakdowns and maintenance.
- Production queues and shift patterns.
- Additional setup between different fabrics.
- Rework following unsuccessful quality inspections.
- Changes in production speed resulting from batch size.

The illustrative hourly rates would also need to be reviewed to establish which employment costs, maintenance expenses, energy costs and manufacturing overheads they should include.

## 7. Job complexity

Two orders containing the same number of sample books may require considerably different levels of manufacturing effort.

I introduced a scoring model to represent some of these differences and make the reasoning behind each complexity classification visible to the designer.

| Complexity factor | Score |
|---|---:|
| More than one material | +2 |
| More than 20 distinct swatches | +2 |
| Specialist material handling | +3 |
| Premium binding | +2 |
| Non-standard swatch dimensions | +2 |

The resulting classification determines the production time multiplier.

| Classification | Score | Multiplier |
|---|---:|---:|
| Standard | 0–2 | 1.00× |
| Moderate | 3–5 | 1.15× |
| Complex | 6–8 | 1.35× |
| Bespoke | 9 and above | 1.60× |

The multiplier affects cutting, assembly and relevant machine activities. Fixed setup periods and quality control allowances remain unchanged.

### 7.1 Material handling and overall complexity

The model distinguishes between the effort required to handle an individual fabric and the overall coordination involved in manufacturing an order.

For example, velvet has a handling multiplier of 1.25× and also contributes three points towards overall job complexity.

The material handling multiplier affects cutting activities, while the overall complexity multiplier influences a wider range of production activities.

I would investigate whether these effects are genuinely independent when reviewing actual production records. Otherwise, there is a risk of overestimating the additional work associated with specialist fabrics.

### 7.2 Sensitivity to complexity thresholds

An important consideration is how a relatively small change in customer requirements can affect the proposed quotation.

The following example uses 100 sample books with standard dimensions, standard binding, standard shipping and a 30% gross margin.

| Configuration | Order A | Order B |
|---|---:|---:|
| Cotton colours | 10 | 10 |
| Linen colours | 10 | 11 |
| Swatches per book | 20 | 21 |
| Total swatches | 2,000 | 2,100 |
| Complexity score | 2 | 4 |
| Complexity | Standard | Moderate |
| Production multiplier | 1.00× | 1.15× |
| Material cost | £327.60 | £347.40 |
| **Proposed quotation** | **£1,199.86** | **£1,294.10** |

Adding one linen colour increases the proposed quotation by £94.24.

Part of this increase comes from producing 100 additional swatches. The remainder reflects the change in complexity classification.

This illustrates why complexity thresholds should be validated carefully. Manufacturing effort may increase more gradually than the current scoring model suggests.

I would compare similar completed orders on either side of each threshold before recommending these values for commercial use.

## 8. Binding and packaging

The prototype provides two binding options and a standard packaging allowance.

| Component | Cost per book | Weight per book |
|---|---:|---:|
| Standard binding | £1.50 | 0.10 kg |
| Premium binding | £3.50 | 0.18 kg |
| Packaging | £0.75 | 0.04 kg |

Premium binding is assumed to require more expensive components and additional manufacturing effort.

The binding cost represents the physical components required for each book. Machine binding time is calculated separately.

Packaging is assumed to remain consistent across all orders.

A commercial implementation would need to investigate differences in book dimensions, protective packaging, customer branding, presentation requirements and bulk packing arrangements.

## 9. Shipping and delivery

### 9.1 Shipping charges

Shipping is based on a simplified domestic delivery model using the estimated weight of the completed order.

| Delivery method | Base charge | Additional cost per kg |
|---|---:|---:|
| Standard | £8.00 | £0.80 |
| Express | £15.00 | £1.50 |

The estimated shipping weight includes the finished fabric samples, binding components and packaging.

The current model assumes that the complete order is dispatched as one shipment to a single destination.

It does not account for postcode-specific charges, international delivery, dimensional weight, individual parcel limits, insurance, carrier restrictions or fuel surcharges.

Express shipping changes the estimated delivery cost. It does not automatically reduce manufacturing time or guarantee an earlier completion date.

### 9.2 Delivery lead times

The required delivery date is assessed using calendar days.

| Time available | Application response |
|---|---|
| Fewer than 3 days | Quotation rejected |
| 3–9 days | Manual review required |
| 10 days or more | Accepted under the standard lead-time rule |

Weekends, bank holidays, supplier lead times and existing manufacturing commitments are currently excluded from this calculation.

A requested delivery date may satisfy the prototype's validation rules while still being impractical within an actual production schedule.

The delivery date should therefore be treated as a customer requirement awaiting confirmation.

## 10. Commercial and financial assumptions

The assessment requires the system to propose a quotation that includes a suitable profit margin and shipping cost.

I selected a gross margin approach to allow the designer to specify the proportion of the selling price intended to remain as gross profit.

| Commercial consideration | Assumption |
|---|---|
| Currency | British pounds sterling (GBP) |
| Default gross margin | 30% |
| Minimum gross margin | 15% |
| Maximum gross margin | 50% |
| Shipping margin | Applied by default |
| Quotation validity | 30 days |
| VAT | Excluded |
| Monetary rounding | Two decimal places using `ROUND_HALF_UP` |

The default margin represents an illustrative commercial policy. An appropriate margin would depend on actual manufacturing costs, operational overheads, customer agreements and profitability objectives.

The current model assumes that material, labour, machinery, binding, packaging and shipping costs are sufficient to establish an estimated order cost.

The following items have no separate cost allowance within the prototype.

- Design and artwork preparation.
- Administrative and sales activities.
- Equipment depreciation and maintenance.
- Premises and general business overheads.
- Customer-specific discounts.
- Supplier price fluctuations.
- Exceptional production or delivery charges.

Some of these costs might eventually be incorporated into approved hourly rates or overhead allocations.

The calculated gross profit should therefore be interpreted within the scope of the current costing model. It does not establish the actual net profitability of an order.

The detailed financial calculations and worked examples are available in the [Costing Model](04-costing-model.md).

## 11. Additional requirements and human judgement

Customers may request features that cannot be priced reliably using predefined selections.

Examples might include individually labelled swatches, customised covers, specific fabric arrangements or specialist presentation requirements.

The prototype records these instructions and flags the quotation for manual review.

I chose to retain human involvement because automatically assigning a price to an unfamiliar manufacturing instruction could produce a misleading quotation.

The current system also requests manual review when:

- An order exceeds 1,000 sample books.
- The requested delivery date falls within the permitted short lead-time period.
- Additional customer requirements are entered.

A quotation requiring review can still be calculated and saved.

The designer remains responsible for investigating the warning, confirming any additional costs and establishing whether the proposed delivery date is achievable.

The prototype does not currently include a formal approval workflow or automatically notify another employee.

## 12. Quotation history and data management

Material prices, production rates and manufacturing constraints may change between the original customer enquiry and a subsequent discussion.

To preserve the original quotation, the application stores the customer configuration, calculated results and a snapshot of the manufacturing information used when saving.

The current configuration versions are:

| Configuration source | Version |
|---|---|
| `materials.json` | 1.1.0 |
| `business_rules.json` | 1.0.0 |
| `production_rates.json` | 1.0.0 |
| `shipping_rates.json` | 1.0.0 |

The following assumptions apply to quotation management.

- Each saved quotation receives a four-digit reference between 1000 and 9999.
- References are unique within the current database, providing a maximum of 9,000 available references.
- Saving a quotation recalculates the order using the current manufacturing configuration.
- Retrieving a quotation restores the original saved financial results.
- Revising and saving an existing configuration creates a new quotation record.
- The validity date is displayed for the designer to review.

If manufacturing rates change between calculating and saving a quotation, the final saved amount may differ from the original preview.

A commercial implementation should notify the designer of any such change and request confirmation before the revised price is accepted.

The current prototype also allows historical quotations to be retrieved after their validity date. The designer must determine whether a new quotation is required.

## 13. Technical and operational assumptions

The technology choices reflect the scope of a working assessment prototype.

| Area | Current assumption or limitation |
|---|---|
| Application architecture | A modular application can support the current quotation workflow within a single deployment. |
| User access | The demonstration is available without authentication or role-based permissions. |
| Database | SQLite is sufficient for demonstration and local quotation storage. |
| Configuration | Manufacturing information is maintained through external, versioned JSON files. |
| Concurrency | The prototype assumes relatively low simultaneous usage. |
| Online storage | The public demonstration uses temporary storage and may lose saved records following restarts or redeployments. |
| Local storage | Standalone and Docker installations maintain their own quotation databases. |
| Executable compatibility | Separate distributions have been prepared for Windows x64 and macOS Intel. |
| External integration | The application operates independently of live inventory, purchasing and production systems. |
| Machine learning | Manufacturing estimates are currently calculated using deterministic rules and configured rates. |

The four-digit quotation reference provides a convenient way to retrieve an order. It does not provide authentication or access protection.

For this reason, only fictional customer information should be entered into the public demonstration.

Before operational deployment, the application would require appropriate access controls, persistent storage, backup procedures, monitoring and further performance testing.

These considerations are discussed in the [Scalability and Future Development](06-scalability.md) document.

## 14. Validating the assumptions with Pike Textiles

If I were continuing this project through the KTP, my first priority would be to understand how quotations are currently prepared and how manufacturing estimates compare with completed orders.

I would begin by discussing the assumptions with the employees responsible for each stage of the process.

| Stakeholder | Questions to investigate |
|---|---|
| Designers | How are materials, colours and customer-specific requirements currently recorded? |
| Estimators | Which factors have the greatest influence on the proposed selling price? |
| Production operators | Which fabrics require additional handling, preparation or cutting time? |
| Production managers | What determines sample book capacity, batch sizes and achievable delivery dates? |
| Purchasing team | How do supplier prices, material availability and minimum purchase quantities affect costs? |
| Finance team | Which overheads, hourly rates and margin policies should be applied? |
| Dispatch team | How are finished products packaged, weighed and charged for delivery? |

### 14.1 Comparing estimates with completed orders

I would then select a representative range of historical orders, covering different materials, quantities and levels of complexity.

For each order, I would compare the estimated and recorded outcomes.

| Estimate | Information required for validation |
|---|---|
| Material consumption | Actual fabric issued and consumed |
| Wastage allowance | Recorded offcuts, rejected material and remaining fabric |
| Labour time | Recorded operator hours |
| Machine time | Equipment usage records |
| Production cost | Actual manufacturing expenditure |
| Shipping cost | Carrier invoices |
| Delivery estimate | Actual production and dispatch dates |

The investigation would focus on where the model consistently underestimates or overestimates manufacturing requirements and whether these differences are associated with particular materials, processes or order sizes.

Any revised rates or rules could then be tested against separate completed orders before being introduced into the quotation process.

## 15. Final considerations

The most important assumption behind PikeCPQ is that manufacturing knowledge can be captured in a form that supports consistent and explainable quotation decisions.

The prototype demonstrates how a designer can configure an order, understand the factors affecting its cost and identify situations requiring further consideration.

The automated tests establish whether the application applies the configured rules and calculations as intended. Establishing whether those rules accurately reflect manufacturing practice requires evidence from real production activities.

For me, this distinction is particularly important to the KTP. Understanding why an estimate differs from an actual manufacturing outcome could provide valuable insight into where the quotation process could be improved and where future predictive modelling might be beneficial.