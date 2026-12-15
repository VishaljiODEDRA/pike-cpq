# 01 — Requirements Specification

**Project:** PikeCPQ — Smart Textile Configuration, Costing and Quotation System

**Author:** Vishalji Odedra  
**Date:** 15 December 2026

---

## 1. Introduction

When reviewing the assessment scenario, I considered how a designer at Pike Textiles might approach a customer enquiry for a collection of upholstery swatches.

Before preparing a quotation, the designer would need to establish which materials and colours are required, how many sample books need to be produced and whether the requested delivery date is achievable. Each of these decisions has implications for material consumption, production time and the overall cost of the order.

The purpose of PikeCPQ is to support this process by bringing the configuration, manufacturing checks and quotation calculations together within a single application.

I identified the following requirements from the assessment brief, alongside additional considerations that could become relevant within a working manufacturing environment.

## 2. Key stakeholders

Although the designer is the primary user of the prototype, several other stakeholders could benefit from the system.

| Stakeholder | Key requirements |
|---|---|
| Designer | Configure sample books, review manufacturing requirements and prepare quotations. |
| Customer | Receive a quotation that accurately reflects their requirements. |
| Production team | Identify manufacturing constraints, resource requirements and potential production difficulties. |
| Commercial team | Review production costs, profitability and exceptional quotations. |
| System administrator | Maintain material information, manufacturing rules and costing rates. |

## 3. Functional requirements

I have prioritised the requirements according to their importance within the quotation process.

**Must have** requirements are essential to completing a quotation. **Should have** requirements provide additional functionality that improves the usability and reliability of the application.

### 3.1 Customer and sample book configuration

| ID | Requirement | Priority |
|---|---|---|
| FR01 | Record the customer's name or organisation. | Must |
| FR02 | Select one or more materials from the available textile catalogue. | Must |
| FR03 | Select individual colours for each material, with colour names and visual previews. | Must |
| FR04 | Display the number of distinct swatches selected per sample book. | Must |
| FR05 | Specify the number of sample books and the dimensions of each swatch. | Must |
| FR06 | Select the preferred binding and shipping methods. | Must |
| FR07 | Specify the required delivery date and record additional customer requirements. | Must |

### 3.2 Manufacturing and costing

| ID | Requirement | Priority |
|---|---|---|
| FR08 | Validate the proposed configuration against manufacturing constraints. | Must |
| FR09 | Explain configuration errors and highlight orders requiring manual review. | Must |
| FR10 | Calculate total material consumption, including wastage allowances. | Must |
| FR11 | Assess job complexity and explain the contributing factors. | Must |
| FR12 | Estimate worker and machine time and calculate their associated costs. | Must |
| FR13 | Calculate material, binding, packaging and shipping costs. | Must |
| FR14 | Calculate the total order cost and apply an appropriate gross profit margin. | Must |

### 3.3 Quotation management

| ID | Requirement | Priority |
|---|---|---|
| FR15 | Present an itemised quotation, including the proposed selling price and price per sample book. | Must |
| FR16 | Display the quotation status, generation date and validity period. | Should |
| FR17 | Clear an existing calculation when the order configuration changes. | Must |
| FR18 | Save a valid quotation and generate a unique reference. | Should |
| FR19 | Retrieve a previous quotation using its reference. | Should |
| FR20 | Retain the original financial results and manufacturing configuration associated with each saved quotation. | Should |

## 4. Non-functional requirements

Alongside the functional requirements, I considered how the application should behave and how easily it could be maintained as business requirements change.

| ID | Requirement | Expected behaviour |
|---|---|---|
| NFR01 | Usability | A designer can complete the quotation process within a single workspace. |
| NFR02 | Accuracy | Financial calculations use consistent decimal arithmetic and rounding rules. |
| NFR03 | Maintainability | Manufacturing rules and costing rates can be updated independently of the user interface. |
| NFR04 | Reliability | Invalid configurations are prevented from producing or saving valid quotations. |
| NFR05 | Accessibility | Controls have clear labels, keyboard support and understandable validation messages. |
| NFR06 | Traceability | Historical quotations retain the information used to calculate their original prices. |
| NFR07 | Testability | Manufacturing rules, financial calculations and interface behaviour can be tested independently. |
| NFR08 | Scalability | The application can accommodate additional materials, manufacturing processes and data sources through further development. |

## 5. Business rules and constraints

To demonstrate how manufacturing restrictions could be incorporated into the application, I introduced a set of illustrative business rules.

| Rule | Prototype constraint |
|---|---|
| Order quantity | Between 10 and 10,000 sample books. |
| Sample book capacity | Between 1 and 60 distinct swatches per book. |
| Material selection | Each selected material must have at least one valid colour. Duplicate selections are prevented. |
| Swatch dimensions | Both width and height must be between 50 and 300 mm. |
| Delivery lead time | A minimum of three calendar days is required. Orders with fewer than ten days require review if otherwise valid. |
| Gross profit margin | Between 15% and 50%, with a default of 30%. |
| Manual review | Orders exceeding 1,000 books or containing additional requirements are flagged for review. |
| Quotation validity | 30 days from the date of generation. |

A distinct swatch represents a unique combination of material and colour. For example, navy cotton and navy velvet count as two separate swatches.

These constraints are illustrative and would require validation with Pike Textiles before operational use.

## 6. Example user stories and acceptance criteria

### US01 — Configuring a sample book

As a designer, I want to select different fabrics and colours so that I can accurately represent the customer's requirements.

**Acceptance criteria**

- Selecting a material displays its available colours.
- The designer can select multiple colours across different materials.
- The swatch count updates as selections change.
- A configuration containing 60 valid swatches is accepted, while 61 is rejected.

### US02 — Preparing a quotation

As a designer, I want to understand how an order has been priced so that I can review the quotation before discussing it with the customer.

**Acceptance criteria**

- The application calculates material consumption and production costs.
- Labour and machine time are displayed separately.
- The designer can review the job complexity and associated costs.
- The proposed quotation includes shipping and the selected gross margin.

### US03 — Retrieving an existing quotation

As a designer, I want to retrieve a previous quotation so that I can respond to a returning customer without having to recreate the original order.

**Acceptance criteria**

- Saving a quotation generates a unique reference.
- Entering the reference restores the original configuration and quotation.
- Subsequent changes to material prices do not alter the stored financial results.

## 7. Potential future requirements

During development, I identified several opportunities to extend the prototype beyond the initial assessment scenario.

| ID | Potential requirement |
|---|---|
| FUT01 | Introduce user authentication and role-based permissions. |
| FUT02 | Allow authorised employees to maintain materials, manufacturing constraints and costing rates. |
| FUT03 | Integrate material availability, supplier pricing and production scheduling. |
| FUT04 | Support quotation revisions, commercial approvals and customer-facing PDF documents. |
| FUT05 | Record actual manufacturing costs, labour time, machine usage and material wastage. |
| FUT06 | Use historical production data to improve future estimates through predictive modelling. |

These requirements would benefit from further investigation with the relevant business teams.

## 8. Requirements validation

The requirements presented in this document are based on the supplied assessment scenario and my understanding of the quotation process.

If I were developing this system further through the KTP, I would begin by observing how designers and estimators currently prepare quotations. I would also speak with production staff to understand which manufacturing constraints are fixed, where professional judgement is required and how actual production costs are recorded.

This would help establish whether the proposed workflow reflects day-to-day practice and identify where the system could provide the greatest practical benefit.