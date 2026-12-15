# 05 — Testing and Verification

**Project:** PikeCPQ — Smart Textile Configuration, Costing and Quotation System

**Author:** Vishalji Odedra  
**Date:** 15 December 2026

---

## 1. Testing approach

When testing PikeCPQ, my main concern was whether a designer could rely on the quotation produced by the application.

An interface may appear to work correctly while an underlying calculation incorrectly applies a manufacturing rate, wastage allowance or profit margin. Equally, an accurate costing engine would have limited practical value if the designer could submit an invalid configuration or accidentally save an outdated quotation.

I therefore tested the application at several levels, starting with individual manufacturing rules and financial calculations before examining how the interface, backend and database work together.

The testing process included automated unit tests, API integration tests, React component tests, browser-based end-to-end testing and deployment verification.

## 2. Test environment

| Component | Testing environment |
|---|---|
| Local development | macOS Monterey 12.7.6 |
| Continuous integration | GitHub Actions, Ubuntu 24.04 |
| Backend | Python 3.12 in CI |
| Frontend | Node.js 22 |
| Database | Isolated SQLite test databases |
| Backend testing | Pytest and FastAPI TestClient |
| Frontend testing | Vitest and React Testing Library |
| Browser testing | Playwright with Chromium |
| Deployment | Docker and Render |
| Windows packaging | GitHub Actions Windows runner |

The automation results presented in this document were recorded on 15 December 2026.

## 3. Summary of results

The automated test suite completed successfully across the backend, frontend and browser testing environments.

| Test category | Passed | Failed |
|---|---:|---:|
| Backend tests | 154 | 0 |
| Frontend component tests | 14 | 0 |
| End-to-end browser tests | 1 | 0 |
| **Total** | **169** | **0** |

The backend test execution also produced one dependency deprecation warning relating to the HTTP client used by Starlette's testing framework. This did not affect the recorded test results and should be reviewed during future dependency maintenance.

[View the recorded GitHub Actions execution](https://github.com/VishaljiODEDRA/pike-cpq/actions/runs/49629745685)

## 4. Backend testing

The backend tests focus on manufacturing constraints, job complexity, financial accuracy, API behaviour and quotation persistence.

I paid particular attention to boundary conditions because these are areas where small implementation errors can lead to incorrect manufacturing decisions.

For example, the sample book capacity was tested using both 60 and 61 valid material and colour combinations. This establishes whether the application handles the permitted limit correctly.

### Backend coverage

| Component | Statement coverage |
|---|---:|
| Configuration engine | 100% |
| Complexity engine | 100% |
| Costing engine | 100% |
| Quotation service | 100% |
| Shipping service | 100% |
| Configuration repository | 100% |
| Quotation repository | 100% |
| API endpoints | 100% |
| Data serialisation | 100% |
| Database configuration | 72% |
| Application initialisation | 90% |
| **Overall backend coverage** | **97%** |

The coverage report recorded 339 executable statements, of which 328 were exercised during testing.

The remaining uncovered statements primarily relate to operating system-specific storage locations and application resource paths used during standalone execution.

![Backend testing and coverage results](screenshots/backend-testing.png)

*Figure 1 — Backend coverage report generated using Pytest and Coverage.py.*

[View backend HTML coverage report](test-reports/backend-coverage/htmlcov/index.html)

## 5. Financial calculation verification

I used an independently calculated example to check whether the costing engine produced the expected financial results.

The example represents an order for 100 sample books containing one white cotton swatch per book, with dimensions of 100 × 150 mm, standard binding, standard shipping and a target gross margin of 30%.

| Calculation | Expected | Actual | Result |
|---|---:|---:|---|
| Total swatches | 100 | 100 | Pass |
| Material consumption | 1.62 m² | 1.62 m² | Pass |
| Material cost | £12.96 | £12.96 | Pass |
| Labour cost | £29.42 | £29.42 | Pass |
| Machine cost | £40.83 | £40.83 | Pass |
| Binding | £150.00 | £150.00 | Pass |
| Packaging | £75.00 | £75.00 | Pass |
| Shipping | £19.50 | £19.50 | Pass |
| Total cost | £327.71 | £327.71 | Pass |
| Gross profit | £140.45 | £140.45 | Pass |
| Proposed quotation | £468.16 | £468.16 | Pass |
| Price per book | £4.68 | £4.68 | Pass |

Additional tests covered multiple materials, premium binding, express shipping, margin boundaries, monetary rounding and the alternative shipping margin policy.

The financial calculations and supporting assumptions are explained in the [costing model](04-costing-model.md).

## 6. User interface testing

I used Vitest and React Testing Library to test the quotation configurator from the designer's perspective.

The component tests simulate interactions such as selecting materials, choosing colours, entering customer information, calculating quotations and retrieving previously saved orders.

The API service was mocked during component testing so that successful responses, validation failures and network errors could be reproduced consistently.

### Frontend coverage

| Coverage measure | Result |
|---|---:|
| Statements | 76.00% |
| Branches | 68.42% |
| Functions | 74.24% |
| Lines | 76.33% |
| Quotation configurator line coverage | 91.39% |

All 14 component tests passed.

The main quotation configurator achieved 91.39% line coverage. Overall frontend coverage was lower because the component tests mock the API service and do not directly exercise every application component.

![Frontend component testing and coverage](screenshots/frontend-testing.png)

*Figure 2 — Frontend coverage report generated using Vitest.*

[View frontend HTML coverage report](test-reports/frontend-coverage/index.html)

[View detailed LCOV HTML report](test-reports/frontend-coverage/lcov-report/index.html)

![Quotation configurator coverage](screenshots/quotation-configurator-coverage.png)

*Figure 2a — Detailed test coverage of the quotation configurator, achieving 91.39% line coverage.*

## 7. End-to-end browser testing

I used Playwright to verify that the quotation interface could communicate successfully with the backend through a real browser.

The test runs on an Ubuntu GitHub Actions runner using Chromium and an isolated SQLite database.

The automated browser test completes the following sequence.

1. Open the quotation workspace.
2. Enter customer details.
3. Select cotton and the white colour option.
4. Specify 100 sample books.
5. Enter a future delivery date.
6. Calculate the quotation.
7. Confirm that a quotation total and 100 total swatches are displayed.
8. Save the quotation.
9. Confirm that the application displays a saved quotation reference.

The browser test completed successfully in 3.3 seconds.

![Playwright end-to-end testing results](screenshots/playwright-testing.png)

*Figure 3 — Successful integrated quotation workflow using Chromium.*

[View Playwright HTML report](test-reports/playwright-report/index.html)

## 8. Requirements-based verification

The following table summarises selected test scenarios against the requirements defined in the [requirements specification](01-requirements.md).

| Test ID | Requirement | Test scenario | Expected and observed outcome | Result |
|---|---|---|---|---|
| TC01 | FR01–FR07 | Valid quotation configuration | Quotation generated | Pass |
| TC02 | FR05 | Zero sample books | Request rejected | Pass |
| TC03 | FR08 | Nine sample books | Minimum quantity enforced | Pass |
| TC04 | FR08 | Ten sample books | Minimum quantity accepted | Pass |
| TC05 | FR04, FR08 | 60 distinct swatches | Configuration accepted | Pass |
| TC06 | FR04, FR08 | 61 distinct swatches | Configuration rejected | Pass |
| TC07 | FR03 | Duplicate colour | Configuration rejected | Pass |
| TC08 | FR02 | Unknown material | Configuration rejected | Pass |
| TC09 | FR03 | Unavailable colour | Configuration rejected | Pass |
| TC10 | FR05 | Invalid dimensions | Configuration rejected | Pass |
| TC11 | FR07 | Past delivery date | Configuration rejected | Pass |
| TC12 | FR09 | Short permitted lead time | Manual review warning | Pass |
| TC13 | FR10 | Multiple materials | Correct material breakdown | Pass |
| TC14 | FR11 | Velvet and linen configuration | Moderate complexity, 1.15× multiplier | Pass |
| TC15 | FR10 | Cotton material cost | £12.96 | Pass |
| TC16 | FR12 | Labour calculation | £29.42 | Pass |
| TC17 | FR12 | Machine calculation | £40.83 | Pass |
| TC18 | FR14 | 30% gross margin | £468.16 quotation | Pass |
| TC19 | FR14 | Shipping margin disabled | £459.80 quotation | Pass |
| TC20 | FR10 | Material rate changes | New quotation uses revised rates | Pass |
| TC21 | FR20 | Historical quotation | Original financial results retained | Pass |
| TC22 | FR08 | Invalid API payload | HTTP 422 response | Pass |
| TC23 | FR15 | Valid interface submission | Quotation displayed | Pass |
| TC24 | FR09 | Invalid interface submission | Error displayed and saving disabled | Pass |
| TC25 | NFR01, NFR04 | Catalogue network failure | Retry restores catalogue | Pass |
| TC26 | FR17 | Change quantity after calculation | Previous quotation cleared | Pass |
| TC27 | FR18 | Save quotation | Four-digit reference displayed | Pass |
| TC28 | FR19 | Retrieve quotation | Original configuration and price restored | Pass |

These scenarios provide a summary of the principal behaviours covered by the automated tests.

The 28 scenarios are included within the wider testing evidence and are not counted as additional tests.

## 9. Continuous integration and deployment verification

GitHub Actions provides a consistent environment for checking changes before deployment.

The workflow verifies code quality, executes the automated tests, builds the production frontend and checks the Docker application before requesting deployment to Render.

| Verification | Result |
|---|---|
| Backend Ruff linting | Passed |
| Frontend ESLint | Passed |
| TypeScript and Vite production build | Passed |
| Docker image build | Passed |
| Backend health endpoint | Passed |
| Production frontend availability | Passed |
| Material catalogue endpoint | Passed |
| Manufacturing rules endpoint | Passed |
| API documentation availability | Passed |
| Render deployment request | Successful |

![Successful GitHub Actions workflow](screenshots/github-actions.png)

*Figure 4 — Automated quality checks and deployment workflow.*

[View CI/CD execution](https://github.com/VishaljiODEDRA/pike-cpq/actions/runs/49629745685)

### Standalone application verification

A separate GitHub Actions workflow builds the Windows executable and checks that the packaged application starts successfully.

The workflow also verifies the presence of the compiled frontend, manufacturing configuration files, health endpoint, material catalogue and business rules.

[View Windows executable verification](https://github.com/VishaljiODEDRA/pike-cpq/actions/runs/49566149668)

The Windows build and automated startup checks completed successfully. A macOS Intel distribution was also generated.

Further testing on clean end-user computers remains necessary to establish compatibility across representative environments.

## 10. Issues identified during testing

Testing also helped identify practical issues during development and deployment.

| Issue | Resolution |
|---|---|
| Node.js dependency compatibility | Configured a compatible Node.js 22 development environment. |
| Limited material catalogue | Expanded the catalogue to 64 combinations to support genuine capacity boundary testing. |
| Financial serialisation | Preserved decimal values as strings when saving and returning quotation results. |
| Outdated quotation results | Cleared the previous calculation when the configuration changed. |
| Browser compatibility on the development computer | Executed Playwright through an Ubuntu GitHub Actions runner. |
| Docker health verification during startup | Introduced retry handling and improved container diagnostics. |
| Windows packaging compatibility | Applied platform-specific dependency handling and writable database paths. |

## 11. Evaluation and further testing

The recorded results demonstrate that the principal quotation workflow operates successfully under the tested conditions.

The independent financial examples were particularly useful because they provided a way to check the underlying calculations separately from the interface.

The most important next step would be to compare the estimated costs and production times against completed manufacturing orders. This would help establish how closely the illustrative assumptions reflect actual manufacturing performance.

Further testing should also include:

- Usability evaluation with textile designers and estimators.
- Accessibility testing using assistive technologies.
- Additional end-to-end browser scenarios.
- Direct testing of frontend API service functions.
- Concurrent quotation requests and database performance.
- Security and access control testing before commercial deployment.
- Clean-machine verification of standalone distributions.

These activities would provide a stronger foundation for assessing the application's suitability within an operational manufacturing environment.