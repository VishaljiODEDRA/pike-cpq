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

The following diagram illustrates the implemented architecture and the relationships between its main components.

```mermaid
flowchart TB

    Designer([Textile Designer])

    subgraph Frontend["Presentation Layer"]
        UI["React and TypeScript<br/>Quotation Workspace"]
        Client["API Client"]
        UI <--> Client
    end

    subgraph Backend["Application Layer"]
        API["FastAPI<br/>API Endpoints"]
        Validation["Pydantic<br/>Request Validation"]
        Service["Quotation Service"]

        API --> Validation
        Validation --> Service
    end

    subgraph Domain["Manufacturing and Costing Logic"]
        Rules["Configuration Engine"]
        Complexity["Complexity Engine"]
        Costing["Costing Engine"]
        Shipping["Shipping Service"]

        Costing --> Shipping
    end

    subgraph Access["Data Access Layer"]
        ConfigRepo["Configuration Repository"]
        QuoteRepo["Quotation Repository"]
    end

    subgraph Storage["Data Storage"]
        Config[("Versioned JSON<br/>Materials, Rules and Rates")]
        Database[("SQLite<br/>Saved Quotations")]
    end

    Designer <--> UI

    Client <-->|HTTP / JSON| API

    Service --> Rules
    Service --> Complexity
    Service --> Costing

    Service --> ConfigRepo
    API --> ConfigRepo
    API --> QuoteRepo

    ConfigRepo --> Config
    QuoteRepo <--> Database

    style Frontend fill:#E8F5E9,stroke:#356B5B
    style Backend fill:#E3F2FD,stroke:#376A95
    style Domain fill:#FFF3E0,stroke:#B7791F
    style Access fill:#F3E5F5,stroke:#80539D
    style Storage fill:#ECEFF1,stroke:#546E7A
```

*Figure 1 — PikeCPQ system architecture showing the separation of presentation, application logic, manufacturing calculations and data storage.*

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

When a designer selects **Calculate quotation**, the application follows a sequence of decisions.

1. The React interface submits the selected materials, colours and order details to FastAPI.
2. Pydantic checks that the submitted information has the expected structure and data types.
3. The quotation service retrieves the current manufacturing configuration.
4. The configuration engine checks whether the order satisfies the manufacturing constraints.
5. If the configuration is valid, the complexity engine determines the job classification and production time multiplier.
6. The costing engine calculates material consumption, labour, machine time, binding, packaging, shipping and the proposed selling price.
7. The results are returned to the designer alongside any relevant warnings or reasons for manual review.

If a manufacturing constraint prevents the order from being accepted, the calculation stops and the designer receives an explanation.

When the designer saves a quotation, the backend validates and recalculates the order using the current configuration before storing the results.

## 5. Separation of manufacturing rules and costing data

I considered this separation particularly important because manufacturing information is likely to change throughout the lifetime of the application.

The prototype separates the decisions made by the system from the values used to make those decisions.

| Responsibility | Implementation |
|---|---|
| Manufacturing validation | `configuration_engine.py` |
| Job complexity assessment | `complexity_engine.py` |
| Financial calculations | `costing_engine.py` |
| Shipping calculations | `shipping_service.py` |
| Material prices and wastage | `materials.json` |
| Manufacturing constraints | `business_rules.json` |
| Labour and machinery rates | `production_rates.json` |
| Shipping rates | `shipping_rates.json` |

For example, if the price of velvet increased from £18 to £20 per square metre, the material catalogue could be updated independently of the quotation interface and calculation formulas.

Similarly, if a new binding method allowed a sample book to accommodate 80 swatches instead of 60, the relevant capacity rule could be revised without changing the underlying validation formula. The material catalogue would also need sufficient combinations to demonstrate the increased capacity.

The interface retrieves the available materials and public manufacturing constraints through the API. The backend remains responsible for enforcing the rules and calculating the final financial values.

This separation also allows the individual engines to be tested using different manufacturing assumptions without starting the user interface.

## 6. Data storage and quotation history

An important consideration was how the application should handle a quotation after manufacturing prices have changed.

For example, a customer may return several weeks after receiving a quotation. Recalculating their original order using the latest material prices could produce a different result.

To address this, each saved quotation retains:

- The original customer and order configuration.
- The calculated costs and proposed selling price.
- The quotation status and creation date.
- The versions of the manufacturing configuration.
- A snapshot of the manufacturing rules and costing data used.

Financial values are calculated using Python's `Decimal` type and preserved as decimal strings during serialisation.

This allows the original quotation to be retrieved with its historical financial values.

## 7. Deployment architecture

During development, React and FastAPI run as separate development servers. For deployment, the compiled React application is served directly through FastAPI.

This allows the same application to be distributed through several environments.

| Environment | Implementation |
|---|---|
| Local development | Vite frontend and FastAPI backend |
| Containerised application | Docker and Docker Compose |
| Public demonstration | Docker web service hosted on Render |
| Standalone application | PyInstaller with bundled frontend and configuration files |

GitHub Actions automates backend testing, frontend testing, browser testing and Docker verification before requesting deployment to Render.

## 8. Architectural decisions and future development

I selected React and TypeScript to manage the interactive quotation workspace and Python to implement the manufacturing and financial calculations. FastAPI provides a clear interface between these components and allows the calculation process to be accessed independently.

SQLite and external JSON files were appropriate for the scope of the prototype because they provide a straightforward way to manage configuration and quotation history without requiring additional database infrastructure.

As the system evolves, these repositories could be adapted to support centralised manufacturing data, PostgreSQL, inventory management and integration with existing business systems.

The separation of the calculation engines also provides a potential starting point for introducing predictive models to improve labour, machine time and material wastage estimates.

These developments are explored further in the [Scalability and Future Development](06-scalability.md) document.