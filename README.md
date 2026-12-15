# PikeCPQ

### Smart Textile Configuration, Costing and Quotation System

[![PikeCPQ CI/CD](https://github.com/VishaljiODEDRA/pike-cpq/actions/workflows/ci-cd.yml/badge.svg)](https://github.com/VishaljiODEDRA/pike-cpq/actions/workflows/ci-cd.yml)

Developed by **Vishalji Odedra** as part of the technical assessment for the University of Suffolk and Pike Textiles Knowledge Transfer Partnership (KTP).

[Live application](https://pike-cpq-3shx.onrender.com) · [API documentation](https://pike-cpq-3shx.onrender.com/docs) · [GitHub Actions](https://github.com/VishaljiODEDRA/pike-cpq/actions)

---

## About the project

PikeCPQ is a web-based prototype that I developed to explore how a Configure-Price-Quote (CPQ) system could support designers in preparing quotations for textile sample books.

The project began with a customer enquiry for a collection of upholstery swatches. Preparing a quotation involves several considerations, including material selection, colour variety, manufacturing constraints, production time, wastage, shipping and profitability.

I wanted to bring these considerations together within a single workspace where a designer could configure an order, understand its manufacturing implications and review an itemised quotation.

An important part of my approach was keeping manufacturing rules, financial calculations and costing data independent of the user interface. This allows the underlying business assumptions to evolve without requiring the interface to be redesigned.

> All manufacturing rates, costs and business rules are illustrative assumptions and do not represent verified Pike Textiles operational data.

## Application preview

![PikeCPQ quotation workspace - top](docs/screenshots/quotation-workspace-01.png)

![PikeCPQ quotation workspace - bottom](docs/screenshots/quotation-workspace-02.png)

## Key features

- Multiple textile materials and individual colour selections.
- 64 available material and colour combinations.
- Configurable swatch dimensions, quantities and delivery requirements.
- Manufacturing validation and manual review warnings.
- Automatic job complexity assessment.
- Material consumption and wastage calculations.
- Labour, machinery, binding, packaging and shipping costs.
- Gross profit margin calculation and itemised quotations.
- Quotation saving and retrieval using four-digit references.
- Historical quotation snapshots and configuration versioning.

## Try the application

The easiest way to explore the prototype is through the [live demonstration](https://pike-cpq-3shx.onrender.com).

The following example can be used to check the quotation workflow.

| Input | Value |
|---|---|
| Customer | Example Interiors Ltd |
| Material | Cotton |
| Colour | White |
| Sample books | 100 |
| Swatch dimensions | 100 × 150 mm |
| Binding | Standard |
| Shipping | Standard |
| Required date | 30 days from today |
| Gross margin | 30% |

Using the supplied illustrative rates, the expected quotation is **£468.16 excluding VAT**, equivalent to a displayed price of £4.68 per book.

Try changing the materials, adding colours or selecting premium binding to see how these decisions affect job complexity and the proposed quotation.

## Technology stack

| Area | Technology |
|---|---|
| Frontend | React, TypeScript, Vite and Tailwind CSS |
| Backend | Python, FastAPI and Pydantic |
| Database | SQLite and SQLAlchemy |
| Configuration | Versioned JSON files |
| Financial calculations | Python Decimal |
| Testing | Pytest, Vitest, React Testing Library and Playwright |
| Deployment | Docker, GitHub Actions and Render |
| Standalone packaging | PyInstaller |

## Architecture

PikeCPQ follows a layered, modular architecture.

The React interface communicates with a FastAPI backend, which coordinates independent configuration, complexity and costing engines. Manufacturing constraints and costing rates are maintained in external JSON files.

The quotation repository stores the original configuration and calculated results, allowing saved quotations to retain their historical values when rates change.

Further details are available in the [architecture document](docs/02-architecture.md).

## Running locally

### Docker

Docker and Docker Compose must be installed and running.

```bash
git clone https://github.com/VishaljiODEDRA/pike-cpq.git

cd pike-cpq

docker compose up --build
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000).

Alternatively, use the supplied launch scripts.

| Platform | Launcher |
|---|---|
| macOS and Linux | `./scripts/start-mac-linux.sh` |
| Windows | `scripts/start-windows.bat` |

### Standalone application

Windows x64 and macOS Intel distributions have been prepared separately for the assessment submission.

Extract the complete application archive and launch the executable for your operating system.

The application opens in your default browser at [http://127.0.0.1:8765](http://127.0.0.1:8765).

Complete installation and development instructions are available in the [user guide](docs/07-user-guide.md).

## Testing and deployment

The application includes automated tests covering manufacturing constraints, financial calculations, quotation persistence, API behaviour and user interface interactions.

GitHub Actions runs backend and frontend quality checks, component tests, Playwright browser testing and Docker production verification before requesting deployment to Render.

The Windows executable is built and checked through a separate workflow.

- [CI/CD workflow](https://github.com/VishaljiODEDRA/pike-cpq/actions/workflows/ci-cd.yml)
- [Windows executable workflow](https://github.com/VishaljiODEDRA/pike-cpq/actions/workflows/build-windows.yml)
- [Testing and verification report](docs/05-testing-report.md)

## Documentation

The following documents explain the requirements, design decisions, implementation and evaluation of the prototype.

| Document | Contents |
|---|---|
| [01 — Requirements](docs/01-requirements.md) | Functional and non-functional requirements |
| [02 — Architecture](docs/02-architecture.md) | System architecture, component responsibilities and design decisions |
| [03 — UI design](docs/03-ui-design.md) | Original wireframe and implemented interface |
| [04 — Costing model](docs/04-costing-model.md) | Financial calculations and worked examples |
| [05 — Testing report](docs/05-testing-report.md) | Test cases, results and verification evidence |
| [06 — Scalability](docs/06-scalability.md) | Production architecture and future AI integration |
| [07 — User guide](docs/07-user-guide.md) | Installation and application instructions |
| [08 — Assumptions](docs/08-assumptions.md) | Manufacturing assumptions and prototype limitations |
| [AI disclosure](docs/AI_DISCLOSURE.md) | Use of AI-assisted development tools |
| [AI prompt log](docs/AI_PROMPT_LOG.md) | Development prompts and their application |

## Limitations

The public demonstration uses an ephemeral SQLite database. Saved quotations may be lost following service restarts, redeployments or periods of inactivity.

The application does not currently implement authentication. Please use fictional customer information when exploring the demonstration.

Manufacturing estimates would require validation against actual production data before operational use.

## Future development

One area I would particularly like to explore through the KTP is how historical manufacturing data could improve quotation accuracy.

Recording estimated and actual labour time, machine usage and material wastage would provide a foundation for evaluating predictive models. These could support designers with more informed production estimates while retaining established manufacturing constraints and human oversight.

Other potential developments include centralised costing data, inventory integration, production scheduling, approval workflows and customer-facing quotation documents.

These proposals are discussed in the [scalability document](docs/06-scalability.md).

## AI assistance

AI-assisted development tools were used during project planning, implementation, debugging, testing and documentation preparation.

Further information is provided in the accompanying AI disclosure and prompt log.

## Author

**Vishalji Odedra**

[GitHub](https://github.com/VishaljiODEDRA) · [Live application](https://pike-cpq-3shx.onrender.com)

December 2026