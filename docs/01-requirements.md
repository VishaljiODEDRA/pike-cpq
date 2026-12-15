# 01 — Requirements Specification

## PikeCPQ — Smart Textile Configuration, Costing and Quotation System

| Document information | Details |
|---|---|
| Author | Vishalji Odedra |
| Project | PikeCPQ |
| Assessment | University of Suffolk and Pike Textiles KTP |
| Document version | 1.0 |
| Date | 15 December 2026 |
| Scope | Prototype and potential future requirements |

---

## 1. Introduction

When considering the customer enquiry described in the assessment, my first thought was how a designer would approach preparing a quotation in practice.

A customer may initially specify the fabrics and colours they would like to include in a sample book. However, preparing a reliable quotation requires several additional decisions. The designer needs to establish how many samples are required, whether the proposed configuration is practical to manufacture, how much material will be consumed and how much production time should be allowed.

The quantity of sample books also affects the overall manufacturing cost. Some activities, such as initial machine setup, may only be required once, while cutting, assembly, binding and quality control depend on the size and complexity of the order.

I identified an opportunity to bring these considerations together within a single quotation process, allowing the designer to configure the customer's requirements and understand the commercial implications of their decisions.

This document sets out the requirements I identified from the supplied assessment scenario, together with additional requirements that could become relevant if the prototype were developed into an operational manufacturing decision-support system.

The requirements are based on the assessment brief and my interpretation of the proposed workflow. They would require further discussion with Pike Textiles employees before being adopted as operational requirements.

---

## 2. Project objectives

The primary objective is to support a designer in preparing a consistent, explainable and commercially appropriate quotation for a textile sample book order.

The application should enable the designer to:

- Capture customer requirements within a single workspace.
- Configure multiple materials and individual colour selections.
- Identify manufacturing constraints before issuing a quotation.
- Estimate material consumption, labour and machine requirements.
- Understand how job complexity affects production costs.
- Calculate shipping costs and an appropriate gross profit margin.
- Review an itemised proposed quotation.
- Save and retrieve previous quotations.
- Identify exceptional orders that require human judgement.

A further technical objective is to ensure that manufacturing rules and costing data can be maintained independently of the user interface.

---

## 3. Stakeholders and user needs

The designer is the primary user identified in the assessment scenario.

I have also considered other stakeholders who could contribute to or benefit from the system if it were introduced within a manufacturing organisation.

| Stakeholder | Potential requirements |
|---|---|
| Textile designer | Configure sample books, select materials and colours, review costs and prepare quotations. |
| Customer | Receive a quotation that reflects the requested products, quantities and delivery requirements. |
| Production team | Ensure that proposed configurations are practical to manufacture and identify specialist handling requirements. |
| Estimator | Review material consumption, labour estimates, machine time and manufacturing costs. |
| Commercial manager | Review profitability, unusual orders and quotations requiring approval. |
| Procurement team | Maintain accurate information about material prices, suppliers and availability. |
| Finance team | Review cost assumptions, margins and historical quotation values. |
| System administrator | Maintain configuration data, permissions and system availability. |
| Management | Understand quotation trends, production performance and commercial opportunities. |

The current prototype focuses on the designer's quotation workflow. Separate accounts, permissions and dedicated interfaces for the other stakeholders remain potential future requirements.

---

## 4. Project scope

### 4.1 Included within the prototype

The prototype covers the process from receiving a customer enquiry to generating and saving a proposed quotation.

The designer can configure the order, review manufacturing validation messages, calculate the expected production cost and retrieve previously saved quotations.

The scope includes:

- Customer and order information.
- Material and colour selection.
- Sample book configuration.
- Manufacturing validation.
- Job complexity assessment.
- Material consumption and wastage.
- Labour and machine time estimation.
- Binding, packaging and shipping costs.
- Gross profit margin calculations.
- Quotation generation and retrieval.
- Versioned manufacturing and costing information.

### 4.2 Outside the current prototype

The following activities would require additional business information, operational integration or further development.

- Live material stock management.
- Supplier purchasing and procurement.
- Detailed production scheduling.
- Customer account management.
- Formal commercial approval workflows.
- Payment processing and invoicing.
- Integration with existing enterprise systems.
- International shipping and taxation.
- Machine learning-based production estimates.

These areas are considered as potential extensions to the system.

---

## 5. Requirements prioritisation

I have used a simplified MoSCoW prioritisation approach to distinguish essential quotation functionality from supporting features and potential future developments.

| Priority | Meaning |
|---|---|
| Must have | Essential to completing the core quotation workflow. |
| Should have | Important functionality that improves reliability, usability or maintainability. |
| Could have | A useful enhancement that could be introduced through further development. |
| Future consideration | A requirement that depends on further business analysis, operational data or system integration. |

The priorities represent my assessment of the prototype's needs. They have not been formally agreed with Pike Textiles.

---

## 6. Functional requirements

Functional requirements describe the behaviour expected from the application.

### 6.1 Customer and order configuration

| ID | Requirement | Priority |
|---|---|---|
| FR01 | The designer shall be able to enter the customer's name or organisation. | Must |
| FR02 | The application shall display a catalogue of available textile materials. | Must |
| FR03 | The designer shall be able to select multiple materials within a single sample book. | Must |
| FR04 | The designer shall be able to select individual named colours for each material. | Must |
| FR05 | The application shall display colour previews alongside colour names. | Should |
| FR06 | The application shall calculate the number of distinct swatches selected per sample book. | Must |
| FR07 | The designer shall be able to specify the number of sample books required. | Must |
| FR08 | The designer shall be able to specify swatch width and height in millimetres. | Must |
| FR09 | The designer shall be able to select a binding method. | Should |
| FR10 | The designer shall be able to specify the required delivery date. | Must |
| FR11 | The designer shall be able to select a shipping method. | Must |
| FR12 | The designer shall be able to record additional customer requirements. | Must |

### 6.2 Manufacturing validation

| ID | Requirement | Priority |
|---|---|---|
| FR13 | The application shall validate the order against the configured minimum and maximum quantities. | Must |
| FR14 | The application shall check that selected materials and colours exist in the catalogue. | Must |
| FR15 | The application shall prevent duplicate materials and duplicate colour selections within the same material. | Must |
| FR16 | The application shall enforce the permitted number of distinct swatches per sample book. | Must |
| FR17 | The application shall validate swatch dimensions against manufacturing constraints. | Must |
| FR18 | The application shall assess the requested delivery date against the available lead time. | Must |
| FR19 | The application shall display explanatory messages when a manufacturing constraint is violated. | Must |
| FR20 | The application shall distinguish between errors that prevent quotation generation and warnings requiring manual review. | Should |
| FR21 | The application shall prevent invalid quotations from being saved. | Must |

### 6.3 Production and costing

| ID | Requirement | Priority |
|---|---|---|
| FR22 | The application shall calculate the total number of swatches required for the order. | Must |
| FR23 | The application shall calculate material consumption for each selected material. | Must |
| FR24 | The application shall account for material-specific wastage allowances. | Must |
| FR25 | The application shall calculate the cost of each material using its configured rate. | Must |
| FR26 | The application shall automatically assess job complexity using the selected configuration. | Must |
| FR27 | The application shall explain the factors contributing to the complexity assessment. | Should |
| FR28 | The application shall estimate worker time, including relevant setup, cutting, assembly and quality control activities. | Must |
| FR29 | The application shall estimate machine time, including relevant setup, cutting and binding activities. | Must |
| FR30 | The application shall calculate labour and machinery costs using the applicable hourly rates. | Must |
| FR31 | The application shall calculate binding and packaging costs. | Should |
| FR32 | The application shall estimate finished order weight and calculate the corresponding shipping cost. | Must |
| FR33 | The application shall calculate the total cost of producing and delivering the order. | Must |

### 6.4 Quotation generation and management

| ID | Requirement | Priority |
|---|---|---|
| FR34 | The designer shall be able to select a gross profit margin within the permitted range. | Must |
| FR35 | The application shall calculate a proposed selling price using the total cost and selected gross margin policy. | Must |
| FR36 | The application shall present an itemised breakdown of the quotation. | Must |
| FR37 | The application shall display the total selling price, gross profit and price per sample book. | Must |
| FR38 | The application shall display the quotation status, generation date and validity date. | Should |
| FR39 | The application shall clear a previous quotation when the designer changes the configuration. | Must |
| FR40 | The designer shall be able to save a valid quotation and receive a unique reference. | Should |
| FR41 | The designer shall be able to retrieve a saved quotation using its reference. | Should |
| FR42 | The application shall retain the original request, financial results and configuration versions associated with a saved quotation. | Should |
| FR43 | The application shall retrieve historical quotation values without automatically recalculating them using newer rates. | Should |
| FR44 | The backend shall recalculate and validate the submitted configuration before saving a quotation. | Must |

### 6.5 Application behaviour and recovery

| ID | Requirement | Priority |
|---|---|---|
| FR45 | The application shall retrieve the material catalogue and manufacturing constraints when the quotation workspace is opened. | Must |
| FR46 | The application shall indicate when information is being loaded or processed. | Should |
| FR47 | The application shall prevent repeated submission while a quotation request is being processed. | Should |
| FR48 | The application shall provide a retry option if the material catalogue cannot be loaded. | Should |
| FR49 | The application shall preserve entered order information following a recoverable calculation failure. | Should |
| FR50 | The application shall inform the designer when a requested quotation reference cannot be found. | Should |

---

## 7. Non-functional requirements

Non-functional requirements describe the qualities that the application should demonstrate.

I have included acceptance measures to make these requirements easier to evaluate during development and testing.

| ID | Requirement | Acceptance measure | Priority |
|---|---|---|---|
| NFR01 | Usability | A designer can configure, calculate and review a quotation within a single workspace. | Must |
| NFR02 | Financial accuracy | Monetary calculations use decimal arithmetic and a consistent rounding policy. | Must |
| NFR03 | Consistency | Identical inputs, configuration data and calculation dates produce the same financial results. | Must |
| NFR04 | Maintainability | Material prices and manufacturing rates can be changed without modifying React components. | Must |
| NFR05 | Separation of concerns | Manufacturing validation, complexity assessment and costing can be tested independently of the interface. | Must |
| NFR06 | Reliability | Invalid configurations cannot generate a valid selling price or be persisted as valid quotations. | Must |
| NFR07 | Traceability | A saved quotation retains its original configuration, costing results and applicable versions. | Should |
| NFR08 | Accessibility | Controls have meaningful labels, colour selections include text descriptions and validation messages are understandable without relying on colour alone. | Should |
| NFR09 | Responsiveness | The quotation workspace remains usable across desktop and smaller browser widths. | Should |
| NFR10 | Error recovery | Recoverable network or application errors provide feedback and allow the designer to continue. | Should |
| NFR11 | Testability | Business rules, financial calculations and interface interactions can be verified using automated tests. | Must |
| NFR12 | Portability | The prototype can be accessed through a web browser and distributed for local execution. | Should |
| NFR13 | Data integrity | The backend calculates authoritative quotation values and rejects unauthorised pricing fields supplied by a client. | Must |
| NFR14 | Scalability | Configuration and persistence mechanisms can evolve without requiring a complete rewrite of the calculation engines. | Should |
| NFR15 | Performance | A standard quotation should normally be calculated within two seconds under representative local operating conditions. | Should |
| NFR16 | Availability | Application health can be checked independently through a dedicated API endpoint. | Should |

The performance target is a proposed acceptance criterion. Formal performance benchmarking, accessibility auditing and load testing remain areas for further verification.

---

## 8. Business rules and manufacturing constraints

Manufacturing rules determine whether a proposed sample book configuration can be accepted, requires further review or must be revised.

For the prototype, I established a set of illustrative rules that could be adjusted after discussions with production and commercial staff.

The following rule identifiers correspond to the validation rules used by the application.

| ID | Business rule | Application response |
|---|---|---|
| BR01 | An order must contain at least 10 sample books. | Reject |
| BR02 | An order must not exceed 10,000 sample books. | Reject |
| BR03 | The same material cannot be selected more than once within a configuration. | Reject |
| BR04 | Every selected material must exist in the current catalogue. | Reject |
| BR05 | A colour cannot be selected more than once for the same material. | Reject |
| BR06 | Every selected colour must be available for its associated material. | Reject |
| BR07 | Each sample book must contain between 1 and 60 distinct swatches. | Reject |
| BR08 | Swatch width and height must each be between 50 and 300 mm. | Reject |
| BR09 | The required delivery date must allow at least three calendar days. | Reject |
| BR10 | A delivery lead time between three and nine calendar days requires further review. | Warning |
| BR11 | The selected gross profit margin must be between 15% and 50%. | Reject |
| BR12 | An order exceeding 1,000 sample books requires a production capacity review. | Warning |
| BR13 | Additional customer requirements must be reviewed before quotation approval. | Warning |

### 8.1 Distinct swatch interpretation

A distinct swatch represents a unique combination of material and colour.

For example, navy cotton and navy velvet represent two separate swatches because the manufacturing and material requirements differ.

Selecting four velvet colours and three linen colours produces seven distinct swatches per sample book.

An order containing 100 such books therefore requires 700 individual swatches.

### 8.2 Quotation outcomes

The prototype supports three quotation outcomes.

| Status | Meaning |
|---|---|
| `invalid` | One or more manufacturing constraints have been violated. The configuration must be corrected before a quotation can be generated. |
| `proposed` | The configuration satisfies the current manufacturing rules and a proposed quotation can be produced. |
| `review_required` | A quotation can be calculated, but one or more aspects of the order require human review. |

A review warning does not automatically prevent a quotation from being saved.

The current prototype identifies the need for review. A formal approval process remains a potential future requirement.

---

## 9. User stories and acceptance criteria

The following user stories demonstrate how the requirements relate to practical activities within the quotation process.

### US01 — Configure a sample book

**As a designer, I want to select individual materials and colours so that I can represent the customer's requested sample book accurately.**

Related requirements: FR02–FR06.

Acceptance criteria:

- The designer can view the available materials.
- Selecting a material reveals its available colours.
- Multiple colours can be selected for each material.
- The selected swatch count updates when a colour is selected or removed.
- A selected material must contain at least one colour before calculation.

### US02 — Identify an invalid configuration

**As a designer, I want to know when a proposed configuration exceeds manufacturing capacity so that I can revise it before preparing a quotation.**

Related requirements: FR13–FR21 and BR07.

Acceptance criteria:

- A configuration containing 60 valid distinct swatches is accepted when all other requirements are satisfied.
- A configuration containing 61 distinct swatches is rejected.
- The application explains the capacity issue.
- An invalid configuration cannot be saved as a quotation.

### US03 — Calculate and understand a quotation

**As a designer, I want to understand how the proposed selling price has been calculated so that I can explain the quotation and review the effect of changing the order.**

Related requirements: FR22–FR37.

Acceptance criteria:

- The application calculates material consumption and wastage.
- Labour and machine time estimates are available separately.
- The quotation includes binding, packaging and shipping costs.
- The selected gross margin is applied according to the configured policy.
- The proposed selling price and individual cost components are displayed.

### US04 — Review a complex order

**As a designer, I want to understand why an order has been classified as more complex so that I can identify potential manufacturing considerations.**

Related requirements: FR26, FR27 and FR28–FR30.

Acceptance criteria:

- The complexity assessment considers the selected materials, swatch count, handling requirements, dimensions and binding method.
- The application displays the complexity classification and score.
- The contributing factors are explained.
- The relevant production time multiplier is applied to the calculation.

### US05 — Retain a historical quotation

**As a designer, I want to retrieve an earlier quotation so that I can respond to a customer enquiry without losing the original pricing information.**

Related requirements: FR40–FR44.

Acceptance criteria:

- A valid quotation can be saved.
- A unique four-digit reference is generated.
- Entering the reference restores the original quotation.
- Changes to manufacturing rates do not alter previously saved financial results.
- An unknown quotation reference produces an understandable error message.

### US06 — Handle exceptional requirements

**As a designer, I want unusual customer requirements to be highlighted so that additional manufacturing work is considered before a price is approved.**

Related requirements: FR12, FR18, FR20, BR10, BR12 and BR13.

Acceptance criteria:

- A short but permitted lead time generates a review warning.
- Large orders are highlighted for production capacity review.
- Additional requirements remain associated with the quotation.
- The application distinguishes a review warning from a configuration error.

### US07 — Revise an existing configuration

**As a designer, I want the quotation to reflect my latest changes so that I do not accidentally communicate an outdated price.**

Related requirements: FR39 and FR44.

Acceptance criteria:

- Changing an order input clears the previous calculated result.
- Saving remains unavailable until a new valid calculation has been completed.
- The backend validates and recalculates the configuration before saving.

---

## 10. Potential future requirements

The assessment scenario represents a simplified part of a wider manufacturing decision-support system.

I identified several additional requirements that could become relevant following discussions with designers, estimators, production staff and commercial managers.

These requirements are outside the current prototype implementation.

| ID | Potential requirement | Priority |
|---|---|---|
| FUT01 | Authenticate users and provide access according to their responsibilities. | Future |
| FUT02 | Maintain customer accounts and historical enquiries. | Future |
| FUT03 | Allow authorised users to maintain material catalogues, costs and manufacturing rules. | Future |
| FUT04 | Support quotation revisions and approval history. | Future |
| FUT05 | Require commercial approval for exceptional orders or margins. | Future |
| FUT06 | Generate customer-facing PDF quotations. | Could |
| FUT07 | Check available material stock before confirming an order. | Future |
| FUT08 | Integrate supplier pricing and purchasing information. | Future |
| FUT09 | Estimate realistic delivery dates using factory capacity and existing production commitments. | Future |
| FUT10 | Optimise cutting layouts to reduce material waste. | Future |
| FUT11 | Support customer-specific commercial agreements and volume pricing. | Future |
| FUT12 | Record actual manufacturing time, material usage and production costs. | Future |
| FUT13 | Compare estimated and actual production costs to identify discrepancies. | Future |
| FUT14 | Use historical manufacturing data to improve production estimates through predictive modelling. | Future |
| FUT15 | Integrate with existing manufacturing and enterprise management systems. | Future |
| FUT16 | Provide centralised data storage, backup procedures and audit records. | Future |
| FUT17 | Support additional currencies, taxation rules and delivery regions. | Future |
| FUT18 | Provide management reporting on quotation activity, profitability and production performance. | Future |

I would consider the collection of actual manufacturing outcomes particularly valuable.

Comparing estimated and actual production costs would help establish whether the existing costing assumptions are sufficiently accurate and identify where further investigation or predictive modelling could provide value.

---

## 11. Assumptions and dependencies

The following assumptions apply to the current requirements.

- The designer has access to the customer's order information.
- Each sample book within an order contains the same material and colour configuration.
- All swatches within an order share the same specified dimensions.
- Each selected material and colour combination represents one swatch per book.
- Manufacturing rates and constraints are illustrative and configurable.
- Prices are calculated in pounds sterling and exclude VAT.
- Delivery lead times are measured in calendar days.
- Shipping is based on an illustrative domestic delivery model.
- Additional customer requirements are reviewed manually.
- The prototype uses fictional customer information.
- Historical quotation retrieval depends on the availability of the associated database.

The application currently uses a local SQLite database. The public demonstration uses temporary storage, which limits the availability of historical quotations following a service restart or redeployment.

Further manufacturing assumptions and their implications are discussed in [Manufacturing Assumptions](08-assumptions.md).

---

## 12. Requirements traceability

To support verification, the functional requirements have been grouped according to their corresponding implementation and testing responsibilities.

| Requirement group | Implementation area | Verification approach |
|---|---|---|
| FR01–FR12 | Customer details, material selection and order configuration | React component and browser tests |
| FR13–FR21 | Configuration engine and validation messages | Configuration tests, API tests and interface tests |
| FR22–FR25 | Material consumption and costing engine | Independent numerical calculations and Pytest |
| FR26–FR27 | Complexity engine | Complexity scoring and boundary tests |
| FR28–FR33 | Labour, machinery, production and shipping calculations | Financial calculation tests |
| FR34–FR38 | Margin calculation and quotation summary | Costing tests and component tests |
| FR39 | Quotation state management | Interface state-change tests |
| FR40–FR44 | Quotation service and persistence repository | API, persistence and retrieval tests |
| FR45–FR50 | Application loading, validation and error recovery | React component tests and manual verification |
| NFR01–NFR16 | Application-wide quality requirements | Automated testing, code review, manual evaluation and further verification |
| BR01–BR13 | Manufacturing configuration and validation | Business-rule and boundary-condition tests |

This table identifies how the requirements can be verified. Detailed test outcomes, coverage information and supporting evidence are recorded separately in the testing report.

---

## 13. Requirements validation and further investigation

The next stage of requirements development would involve validating the proposed workflow with the people responsible for preparing quotations and manufacturing textile sample books.

In particular, I would seek to understand:

- How designers currently prepare quotations and where they experience difficulties.
- Which manufacturing constraints are mandatory and which allow commercial discretion.
- How material wastage is measured across different fabrics and cutting methods.
- Which production activities contribute most significantly to labour and machine costs.
- How specialist materials influence production time.
- How delivery commitments are assessed against existing factory capacity.
- Who is responsible for approving exceptional quotations.
- What historical manufacturing and quotation data is currently available.

The answers would help refine the requirements, establish realistic manufacturing assumptions and determine which parts of the prototype should be developed further.

I would use this feedback to review the priorities and acceptance criteria before recommending wider operational implementation.