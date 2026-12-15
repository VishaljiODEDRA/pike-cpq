# AI Prompt Log

**Project:** PikeCPQ — Smart Textile Configuration, Costing and Quotation System

**Candidate:** Vishalji Odedra  
**Development period:** 13–15 December 2026  
**AI tools:** ChatGPT and Codex

**Technical Assessment:** University of Suffolk × Pike Textiles Knowledge Transfer Partnership (KTP)

---

## 1. Introduction

This document summarises the AI assistance I received throughout the development of PikeCPQ.

I used AI tools to explore technical approaches, investigate implementation issues, generate automated tests, verify financial calculations and prepare technical documentation.

Related interactions have been grouped together. Longer prompts containing source code, error messages and supporting technical information have been summarised for readability.

## 2. Technical exploration and review

### Prompt 01 — Architecture and separation of responsibilities

**Prompt summary**

Review the proposed technology stack and explain how the quotation interface, manufacturing constraints, costing calculations and manufacturing data could be maintained independently. Consider how this approach could accommodate future business requirements.

**Application**

The guidance supported my review of the modular architecture, individual calculation engines and repository structure.

### Prompt 02 — Manufacturing assumptions

**Prompt summary**

Explore suitable illustrative assumptions for textile material consumption, wastage, production time, job complexity, shipping and gross profit margins. Identify potential limitations and areas requiring validation with manufacturing specialists.

**Application**

The discussion supported the development and evaluation of the illustrative manufacturing configuration.

### Prompt 03 — Implementation review

**Prompt summary**

Review the existing project against the assessment requirements and development plan. Identify incomplete functionality, potential defects and remaining priorities. Provide recommendations without modifying the project files directly.

**Application**

The review helped identify improvements relating to material catalogue capacity, quotation retrieval, financial precision, validation and testing.

## 3. Automated testing

### Prompt 04 — Backend test generation

**Prompt summary**

Generate automated Pytest tests for the existing Python backend, covering manufacturing validation, complexity classification, financial calculations, API responses and quotation persistence.

Include valid and invalid configurations, quantity boundaries, 60 and 61-swatch capacity scenarios, delivery restrictions, duplicate selections and manual review warnings.

Use isolated test fixtures and temporary SQLite databases to prevent changes to development records.

**Application**

AI-generated test code was incorporated. I further reviewed and modified according to  the project requirements.

### Prompt 05 — Financial accuracy and persistence testing

**Prompt summary**

Generate tests using independently calculated expected values for an order of 100 cotton sample books. Verify material consumption, labour, machinery, binding, packaging, shipping, gross profit and the final quotation.

Include tests for Decimal precision, monetary rounding, alternative shipping margin policies, historical quotation preservation and four-digit quotation references.

**Application**

The generated tests supported verification of the costing engine and quotation repository, including the preservation of original financial results following changes to manufacturing rates.

### Prompt 06 — Frontend component test generation

**Prompt summary**

Using the existing React and TypeScript implementation, generate component tests with Vitest and React Testing Library.

Mock the API service and test catalogue loading, material and colour selection, successful quotation calculations, invalid submissions, loading states, network recovery, quotation saving and retrieval.

Verify that changing an order clears the previous quotation result.

**Application**

AI-generated component tests were incorporated into `frontend/src/tests/QuoteConfigurator.test.tsx`. I further reviewd and modify as per the requirements.

### Prompt 07 — Test coverage and browser testing

**Prompt summary**

Review the backend and frontend coverage reports, identify untested execution paths and suggest additional test scenarios.

Explain how to execute the existing Playwright quotation workflow using Chromium, an isolated database and GitHub Actions as I have limitation on hardware.

**Application**

The guidance supported additional test coverage, browser-based testing and the interpretation of automated testing reports due harware limitation.

## 4. Troubleshooting and deployment

### Prompt 08 — Development environment and integration

**Prompt summary**

Investigate Node.js compatibility warnings, npm dependency issues, Vite proxy errors and communication failures between the React frontend and FastAPI backend.

Review TypeScript errors, quotation summary rendering, form validation, accessibility attributes and Python linting findings.

**Application**

The responses helped me investigate development environment issues, application integration and code quality improvements.

### Prompt 09 — Docker, GitHub Actions and Render

**Prompt summary**

Review the Docker configuration and explain how to verify the production application, database persistence and health endpoints.

Investigate container startup failures, HTTP errors and deployment configuration. Explain how automated testing and deployment could be coordinated through GitHub Actions and Render.

**Application**

The guidance supported container verification, automated quality checks, deployment troubleshooting and the review of hosted SQLite storage limitations.

### Prompt 10 — Application distribution and version control

**Prompt summary**

Explain how to package the application using PyInstaller, include the compiled frontend and manufacturing configuration, and maintain writable database storage across Windows and macOS.

Investigate Git synchronisation issues, unsuccessful pushes and large diagram files within pending commits.

**Application**

The guidance supported standalone application packaging, cross-platform distribution and repository management.

## 5. Financial verification and documentation

### Prompt 11 — Financial verification and sensitivity analysis

**Prompt summary**

Review the implemented costing model and verify the financial examples using the existing manufacturing configuration.

Investigate how changes in order volume, material selection and complexity thresholds influence the proposed selling price.

**Application**

AI-assisted calculations supported the verification of the following examples.

| Configuration | Proposed quotation |
|---|---:|
| 100 cotton sample books | £468.16 |
| 200 cotton sample books | £895.60 |
| 100 velvet and linen sample books | £827.87 |
| 20 distinct swatches | £1,199.86 |
| 21 distinct swatches | £1,294.10 |

The investigation also highlighted the effect of complexity thresholds on quotation prices and the importance of validating these assumptions against actual production data.

### Prompt 12 — Technical documentation

**Prompt summary**

Using the existing project files, implemented functionality and recorded testing results, generate clear and concise technical documentation.

Explain the design decisions, manufacturing calculations, testing approach, scalability considerations and prototype limitations. Distinguish implemented functionality from proposed future development.

**Application**

AI assistance contributed to drafting and refining the following documents.

- [Project README](../README.md)
- [Costing Model](04-costing-model.md)
- [Testing and Verification Report](05-testing-report.md)
- [Scalability and Future Development](06-scalability.md)
- [Installation and User Guide](07-user-guide.md)
- [Manufacturing Assumptions](08-assumptions.md)

## 6. Declaration

I have prepared this log to provide a transparent account of how AI assistance contributed to the project.

I acknowledge the assistance received from ChatGPT and Codex and take responsibility for the submitted implementation, technical decisions, documentation and interpretation of results.

**Vishalji Odedra**  
15 December 2026