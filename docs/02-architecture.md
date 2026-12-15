# 02 — System Architecture

**Project:** PikeCPQ — Smart Textile Configuration, Costing and Quotation System

**Author:** Vishalji Odedra  
**Date:** 15 December 2026

---

## 1. Architectural approach

One of the first considerations I had when designing PikeCPQ was how the application would accommodate changes in manufacturing requirements.

Material prices may change, new fabrics may become available, production methods may evolve and the number of swatches that can be accommodated within a sample book may increase. I wanted these changes to be manageable without having to redesign the quotation interface or rewrite the entire application.

I therefore adopted a modular monolithic architecture, separating the user interface, manufacturing rules, costing calculations and data storage into distinct components within a single application.

This approach provides a relatively straightforward deployment model while allowing individual components to be developed, maintained and tested independently.

## 2. System architecture diagram

The following diagram illustrates how the designer interacts with PikeCPQ and how responsibilities are distributed across the application.

![PikeCPQ system architecture](diagrams/01-system-architecture.png)

*Figure 1 — Overall system architecture showing the separation of the user interface, application services, manufacturing logic and data storage.*

The quotation service coordinates the calculation process, while the individual engines and repositories remain responsible for their respective areas of functionality.

## 3. Component responsibilities

Each component has a defined responsibility within the quotation process.

| Component | Responsibility |
|---|---|
| React interface | Captures customer requirements and displays quotation results, errors and warnings. |
| API client | Manages communication between the interface and backend. |
| FastAPI | Provides endpoints for configuration, quotation calculation, saving and retrieval. |
| Pydantic | Validates the structure and data types of incoming requests. |
| Quotation service | Coordinates the manufacturing validation, complexity assessment and costing process. |
| Configuration engine | Determines whether an order satisfies the current manufacturing constraints. |
| Complexity engine | Assesses job complexity and identifies the factors contributing to it. |
| Costing engine | Calculates material consumption, production time, costs, profitability and selling prices. |
| Shipping service | Calculates delivery costs using the estimated finished order weight. |
| Configuration repository | Retrieves the manufacturing rules and costing data. |
| Quotation repository | Saves and retrieves quotation records through SQLAlchemy and SQLite. |

## 4. How a quotation is processed

When a designer requests a quotation, the application first establishes whether the information provided is complete and whether the proposed configuration satisfies the manufacturing constraints.

![Quotation calculation and validation flow](diagrams/02-quotation-flow.png)

*Figure 2 — Quotation processing workflow, including request validation, manufacturing checks, complexity assessment and cost calculation.*

I separated request validation from manufacturing validation because they address different concerns.

For example, an order for nine sample books is a valid numerical input. However, it falls below the current minimum manufacturing quantity of ten books.

If a configuration violates a manufacturing constraint, the calculation stops and the designer receives an explanation. Where an order requires further consideration, the application can still produce a quotation accompanied by a manual review warning.

## 5. Separation of manufacturing rules, costing logic and data

One of my main architectural considerations was how Pike Textiles could maintain its manufacturing information as material prices, production methods and commercial requirements change.

![Separation of manufacturing rules, costing logic and data](diagrams/03-separation-of-concerns.png)

*Figure 3 — Separation of the presentation layer, manufacturing decisions, calculation formulas and configurable data.*

The configuration and costing engines receive the information required to perform their calculations through the quotation service. The configuration repository is responsible for retrieving the current manufacturing rules and rates.

For example, if the price of velvet increased from £18 to £20 per square metre, the change could be made in `materials.json` without modifying the quotation interface or material consumption formula.

Similarly, a change in the permitted sample book capacity could be introduced through `business_rules.json`.

This separation makes it easier to maintain manufacturing information, test alternative assumptions and introduce future changes with a reduced risk of affecting unrelated functionality.

## 6. Data storage and quotation history

A customer may return several weeks after receiving a quotation. During that time, material prices, labour rates or manufacturing requirements may have changed.

I wanted the designer to be able to retrieve the original quotation and understand the information used to produce it.

![Quotation persistence and historical retrieval](diagrams/04-quotation-persistence.png)

*Figure 4 — Saving and retrieving quotations while preserving the original configuration and financial results.*

When a quotation is saved, the backend validates and recalculates the order using the current manufacturing configuration. The quotation repository then stores the customer requirements, calculated results and a snapshot of the applicable rules and costing data.

Financial calculations use Python's `Decimal` type, with decimal values preserved as strings during serialisation.

When the designer retrieves a saved quotation, the original financial results are returned without recalculating them against newer manufacturing rates.

## 7. Deployment architecture

I wanted the prototype to be accessible to someone reviewing the application online, as well as someone wishing to run it locally without setting up a complete development environment.

![PikeCPQ deployment architecture and CI/CD](diagrams/05-deployment-architecture.png)

*Figure 5 — Application deployment across development, containerised, hosted and standalone environments.*

During development, React and FastAPI run as separate servers. For production deployment, Docker builds the React interface and packages it with the Python backend so that FastAPI can serve the complete application.

The same application is also packaged using PyInstaller to support standalone execution on Windows and macOS Intel.

GitHub Actions automates code quality checks, backend testing, frontend testing, browser testing and Docker verification. Following successful checks on the main branch, the workflow can request deployment to Render.

The standalone and local Docker distributions retain quotation data locally. The public demonstration uses temporary storage, which is a limitation of the current hosting configuration.

## 8. Architectural decisions and future development

I selected React and TypeScript to manage the interactive quotation workspace and Python to implement the manufacturing and financial calculations. FastAPI provides a clear interface between these components and allows the calculation process to be accessed independently.

SQLite and external JSON files were appropriate for the scope of the prototype because they provide a straightforward way to manage configuration and quotation history without requiring additional database infrastructure.

As the system evolves, these repositories could be adapted to support centralised manufacturing data, PostgreSQL, inventory management and integration with existing business systems.

The separation of the calculation engines also provides a potential starting point for introducing predictive models to improve labour, machine time and material wastage estimates.

These developments are explored further in the [Scalability and Future Development](06-scalability.md) document.

---

<details>
<summary>Editable architecture diagrams</summary>

The original Draw.io files are included to support further
development and maintenance of the architecture documentation.

- [System architecture](diagrams/01-system-architecture.drawio)
- [Quotation processing workflow](diagrams/02-quotation-flow.drawio)
- [Separation of concerns](diagrams/03-separation-of-concerns.drawio)
- [Quotation persistence](diagrams/04-quotation-persistence.drawio)
- [Deployment architecture](diagrams/05-deployment-architecture.drawio)

</details>