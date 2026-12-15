# 07 — Installation and User Guide

**Project:** PikeCPQ — Smart Textile Configuration, Costing and Quotation System

**Author:** Vishalji Odedra  
**Date:** 15 December 2026

---

## 1. Introduction

PikeCPQ is a web-based application designed to help textile designers prepare quotations for upholstery sample books.

Imagine a customer requesting 100 sample books containing a selection of fabrics in different colours. Before providing a quotation, the designer needs to establish how much material is required, how long production might take, whether the order satisfies manufacturing constraints and what selling price would provide a suitable profit margin.

PikeCPQ brings these considerations together within a single quotation workspace.

This guide explains how to access the application, configure an order, understand the calculated costs and retrieve previously saved quotations.

> **Important:** All material prices, manufacturing rates and business rules are illustrative assumptions. Please use fictional customer information when exploring the prototype.

## 2. Getting started

PikeCPQ can be accessed in three ways, depending on how you would like to explore the application.

| Method | Suitable for | Requirements |
|---|---|---|
| Online demonstration | Quickly exploring the application | Internet connection and web browser |
| Standalone application | Running the application locally | Supplied executable and compatible operating system |
| Docker | Running the application from source | Docker and Docker Compose |

For a first-time user, I recommend starting with the online demonstration and following the worked example in Section 4.

### 2.1 Online demonstration

Open the following links in your preferred web browser.

- [Launch PikeCPQ](https://pike-cpq-3shx.onrender.com)
- [API documentation](https://pike-cpq-3shx.onrender.com/docs)
- [Application health check](https://pike-cpq-3shx.onrender.com/api/health)

The public demonstration requires no installation or user registration.

The application may take a little longer to respond after a period of inactivity. Allow the service to start before refreshing the page.

The online demonstration uses temporary database storage. Saved quotations may be lost following a service restart or redeployment.

### 2.2 Standalone application

Standalone distributions have been prepared for Windows x64 and macOS Intel. These are supplied separately with the assessment submission.

| Operating system | Distribution |
|---|---|
| Windows x64 | `PikeCPQ-Windows-x64.zip` |
| macOS Intel | `PikeCPQ-macOS-Intel.zip` |

The standalone application includes the compiled interface, Python backend and manufacturing configuration files.

A separate installation of Python, Node.js or Docker is unnecessary.

#### Windows

1. Locate `PikeCPQ-Windows-x64.zip`.
2. Right-click the archive and select **Extract All**.
3. Open the extracted `PikeCPQ` folder.
4. Double-click `PikeCPQ.exe`.
5. Wait for the application to start.
6. Your default web browser should open automatically.

#### macOS Intel

1. Locate `PikeCPQ-macOS-Intel.zip`.
2. Double-click the archive to extract its contents.
3. Open the extracted `PikeCPQ` folder.
4. Open the `PikeCPQ` executable.

Alternatively, open Terminal in the extracted application folder and run:

```bash
./PikeCPQ
```

The supplied macOS distribution targets Intel-based computers. Compatibility with other hardware and operating system versions requires further verification.

#### Accessing the local application

If the browser does not open automatically, visit:

[http://127.0.0.1:8765](http://127.0.0.1:8765)

Keep the application terminal window open while using PikeCPQ.

To stop the application, return to the terminal window and press `Ctrl+C`.

> Keep the complete extracted application folder together, including the `_internal` directory. The executable depends on the resources stored within this directory.

### 2.3 Running with Docker

This option is suitable for users who would like to run the application from the supplied source code.

Ensure Docker and Docker Compose are installed and Docker is running.

If using GitHub, download or clone the repository.

```bash
git clone https://github.com/VishaljiODEDRA/pike-cpq.git

cd pike-cpq
```

If using the supplied source-code archive, extract it and open a terminal in the project root directory.

Start the application.

```bash
docker compose up --build
```

The initial build may take several minutes while the required dependencies are downloaded and installed.

Once the application has started, open:

[http://127.0.0.1:8000](http://127.0.0.1:8000)

Alternatively, use the supplied launch scripts.

| Operating system | Launch script |
|---|---|
| macOS and Linux | `./scripts/start-mac-linux.sh` |
| Windows | `scripts\start-windows.bat` |

To stop the application, press `Ctrl+C` and run:

```bash
docker compose down
```

The Docker configuration uses a named volume to retain saved quotations between container restarts.

Avoid using `docker compose down -v` if you wish to retain existing quotation records.

## 3. Understanding the quotation workspace

When PikeCPQ opens, you will see the **New quotation** workspace.

The interface is organised around the information a designer would normally collect when preparing a customer quotation.

![PikeCPQ quotation workspace](screenshots/quotation-workspace-01.png)

*Figure 1 — Customer details, material selection, sample book capacity and quotation summary.*

![PikeCPQ order specification](screenshots/quotation-workspace-02.png)

*Figure 2 — Order specifications, manufacturing estimates, proposed quotation and review warnings.*

| Section | Purpose |
|---|---|
| Retrieve saved quotation | Open a previously saved quotation using its reference. |
| Customer details | Identify the customer requesting the quotation. |
| Materials and colours | Select the fabrics and individual colours required in each sample book. |
| Order specification | Enter quantities, dimensions, delivery requirements and commercial preferences. |
| Quotation summary | Review material consumption, complexity, production costs and selling price. |
| Save quotation | Store the completed quotation for future reference. |

On larger screens, the quotation summary appears alongside the configuration form. On smaller screens, scroll below the form to view the summary.

## 4. Preparing your first quotation

The following example demonstrates a straightforward customer enquiry.

A customer has requested 100 upholstery sample books, each containing one white cotton swatch measuring 100 × 150 mm.

### Step 1 — Enter the customer details

In the **Customer details** section, enter:

```text
Example Interiors Ltd
```

The customer name helps identify the quotation when it is retrieved later.

### Step 2 — Select materials and colours

Under **Materials and colours**, select **Cotton**.

The application will display the available cotton colours. Select **White**.

![Material and colour selection](screenshots/material-selection.png)

*Figure 3 — Selecting individual materials and colours within the quotation workspace.*

The current catalogue contains four materials.

| Material | Available colours |
|---|---:|
| Cotton | 16 |
| Linen | 16 |
| Velvet | 16 |
| Polyester | 16 |
| **Total available combinations** | **64** |

Each selected material and colour combination represents one distinct swatch.

For example, navy cotton and navy velvet count as two separate swatches, even though they share the same colour name.

The sample book capacity indicator updates as colours are selected or removed.

For this example, it should display:

**1 / 60 swatches**

### Step 3 — Complete the order specification

Enter the following information.

| Field | Value |
|---|---|
| Number of sample books | 100 |
| Swatch width | 100 mm |
| Swatch height | 150 mm |
| Binding | Standard |
| Shipping | Standard |
| Required delivery date | 30 days from today |
| Gross margin | 30% |
| Additional requirements | Leave blank |

The swatch dimensions apply to every selected swatch in the order.

Enter the gross margin as `30` to represent 30%.

### Step 4 — Calculate the quotation

Select **Calculate quotation**.

PikeCPQ checks the order against the manufacturing rules before calculating material consumption, production time, job complexity and the proposed selling price.

If the configuration is valid, the quotation summary will update automatically.

### Step 5 — Review the result

Using the supplied illustrative manufacturing rates, the example should produce the following results.

| Quotation information | Expected result |
|---|---:|
| Distinct swatches per book | 1 |
| Total swatches | 100 |
| Material required | 1.620 m² |
| Job complexity | Standard |
| Labour time | 1.75 hours |
| Machine time | 1.88 hours |
| Material cost | £12.96 |
| Labour cost | £29.42 |
| Machine cost | £40.83 |
| Binding | £150.00 |
| Packaging | £75.00 |
| Shipping | £19.50 |
| **Total estimated cost** | **£327.71** |
| Gross profit | £140.45 |
| Gross margin | 30% |
| **Proposed quotation** | **£468.16** |
| Price per book | £4.68 |

All prices are expressed in pounds sterling and exclude VAT.

The total quotation is the authoritative selling price. The displayed price per book is rounded to two decimal places.

## 5. Understanding the quotation summary

The quotation summary is intended to help the designer understand how the proposed price has been reached.

### 5.1 Material consumption

The application displays the total quantity of fabric required in square metres, including the configured wastage allowance.

Where multiple fabrics are selected, the material consumption is also shown individually.

This allows the designer to see how much of each textile would be required to manufacture the order.

### 5.2 Job complexity

PikeCPQ automatically assesses the manufacturing complexity of each order.

The assessment considers factors such as:

- The number of different materials.
- The number of distinct swatches.
- Specialist fabric handling.
- Premium binding.
- Non-standard swatch dimensions.

Each quotation receives one of four complexity classifications.

| Classification | Production time multiplier |
|---|---:|
| Standard | 1.00× |
| Moderate | 1.15× |
| Complex | 1.35× |
| Bespoke | 1.60× |

The application displays the complexity score, applicable multiplier and contributing factors.

For example, combining velvet with another material increases complexity because velvet requires specialist handling under the current manufacturing assumptions.

### 5.3 Production time and costs

The cost breakdown separates materials, labour, machinery, binding, packaging and shipping.

Labour and machine hours represent estimated resource usage. Some manufacturing activities may take place simultaneously, so adding these figures together would not necessarily establish the elapsed production time.

### 5.4 Gross margin and selling price

The target gross margin represents the proportion of the proposed selling price intended to remain as gross profit.

The application displays both the requested margin and the effective margin achieved after rounding.

The current costing policy applies the margin to production and shipping costs.

A detailed explanation of these calculations is available in the [Costing Model](04-costing-model.md).

### 5.5 Quotation validity

The summary also displays the quotation generation date, validity date and the versions of the manufacturing rules and costing data used.

Under the current configuration, quotations remain valid for 30 days from generation.

When reviewing an older quotation, check its validity date before discussing the price with a customer.

## 6. Manufacturing rules and validation

PikeCPQ checks the configuration against a set of illustrative manufacturing constraints.

| Requirement | Permitted value |
|---|---|
| Sample book quantity | 10–10,000 |
| Distinct swatches per book | 1–60 |
| Swatch width | 50–300 mm |
| Swatch height | 50–300 mm |
| Minimum delivery lead time | 3 calendar days |
| Gross margin | 15–50% |
| Additional requirements | Up to 2,000 characters |

Each selected material must contain at least one selected colour.

### 6.1 Correcting an invalid quotation

When a configuration falls outside the permitted manufacturing constraints, the application highlights the relevant information and explains what needs attention.

![Quotation validation example](screenshots/validation-error.png)

*Figure 4 — Validation feedback identifying an invalid quotation configuration.*

For example, if 61 distinct swatches are selected, remove at least one colour selection to return within the permitted capacity.

Once the issue has been corrected, select **Calculate quotation** again.

An invalid quotation cannot be saved.

### 6.2 Understanding review warnings

Some customer requests may be technically possible but require further investigation before a commitment can be made.

The application displays a review warning in the following circumstances.

| Situation | Reason for review |
|---|---|
| Delivery requested within 3–9 calendar days | Production availability should be confirmed. |
| Order exceeds 1,000 sample books | Manufacturing capacity should be reviewed. |
| Additional requirements are entered | Bespoke instructions may affect production or cost. |

For example, a customer might request individually labelled swatches or a particular arrangement of fabrics.

Enter these instructions in **Additional requirements**. The application retains the information and flags the quotation for manual review.

Any additional manufacturing costs associated with these instructions would need to be assessed separately.

### 6.3 Quotation status

| Status | Meaning |
|---|---|
| `proposed` | The configuration satisfies the current manufacturing rules without review warnings. |
| `review_required` | A quotation has been calculated, but further consideration is required. |
| `invalid` | The configuration must be corrected before a quotation can be produced. |

A quotation requiring review can be saved for further discussion. Saving it does not constitute manufacturing approval.

## 7. Saving and retrieving quotations

### 7.1 Saving a quotation

Once you have calculated and reviewed a valid quotation:

1. Select **Save quotation**.
2. Wait for the confirmation message.
3. Record the four-digit quotation reference displayed on screen.

An example reference is shown below.

```text
Saved quotation

1000
```

Your actual reference will depend on the records already stored in the database.

The application recalculates the quotation when saving to ensure that the current manufacturing rules and rates are applied.

Review the final saved amount before communicating the proposed price.

### 7.2 Retrieving a quotation

![Successfully saved quotation](screenshots/saved-quotation.png)

*Figure 5 — Confirmation of a successfully saved quotation and its four-digit reference.*

To retrieve an existing quotation:

1. Locate **Retrieve saved quotation** at the top of the workspace.
2. Enter the four-digit quotation reference.
3. Select **Load quotation**.
4. Review the restored configuration and financial results.

The application restores the original quotation information, including its material selections, order specifications, manufacturing estimates and calculated price.

Previously saved financial results remain associated with the manufacturing information used when the quotation was created.

Loading a quotation replaces the information currently displayed in the workspace. Save any quotation you wish to retain before loading another.

### 7.3 Changing an existing quotation

![Retrieved quotation](screenshots/retrieved-quotation.png)

*Figure 6 — Restoring a previously saved quotation using its original reference.*

A customer may return with a revised quantity, alternative fabric or different delivery requirement.

Load the original quotation and change the relevant information.

As soon as a configuration field changes, the previous quotation summary is cleared. This helps prevent an outdated price from being associated with a revised order.

Select **Calculate quotation** again to obtain the revised price.

Saving the revised configuration creates a new quotation reference and preserves the original record.

### 7.4 Starting a new quotation

To begin a completely new quotation, save any information you wish to retain and refresh the application page.

The workspace will return to its initial configuration.

## 8. Exploring alternative customer requirements

The following examples demonstrate how different customer decisions influence the proposed quotation.

### Example A — Increasing the order quantity

Return to the original cotton quotation and increase the number of sample books from 100 to 200.

Keep all other selections unchanged and calculate the quotation again.

| Result | 100 books | 200 books |
|---|---:|---:|
| Total swatches | 100 | 200 |
| Proposed quotation | £468.16 | £895.60 |
| Price per book | £4.68 | £4.48 |

The estimated price per book decreases because fixed setup costs and the base shipping charge are distributed across a larger order.

### Example B — Combining different fabrics

A customer would like each sample book to contain a selection of velvet and linen swatches.

Configure the following order.

| Field | Selection |
|---|---|
| Velvet | Navy, Emerald, Charcoal and Beige |
| Linen | Cream, Grey and Olive |
| Sample books | 100 |
| Swatch dimensions | 100 × 150 mm |
| Binding | Standard |
| Shipping | Standard |
| Required delivery date | 30 days from today |
| Gross margin | 30% |
| Additional requirements | Leave blank |

Ensure Cotton and Polyester are deselected.

The expected results are:

| Result | Value |
|---|---:|
| Distinct swatches per book | 7 |
| Total swatches | 700 |
| Material required | 11.670 m² |
| Complexity score | 5 |
| Complexity classification | Moderate |
| Production time multiplier | 1.15× |
| Material cost | £180.36 |
| **Proposed quotation** | **£827.87** |

This example demonstrates how fabric variety, specialist handling and additional swatches influence manufacturing costs.

### Example C — An order requiring manual review

The quotation shown in Figures 1 and 2 uses the following configuration.

| Field | Selection |
|---|---|
| Cotton | Sage Green and Mustard |
| Velvet | Ruby and Antique Gold |
| Sample books | 100 |
| Swatch dimensions | 100 × 150 mm |
| Binding | Premium |
| Shipping | Standard |
| Required delivery date | 6 days from today |
| Gross margin | 17% |
| Additional requirements | Leave blank |

The application produces a proposed quotation of **£800.76**, with a complexity classification of **Complex**.

A short lead-time warning is displayed because the requested delivery date requires further investigation.

This gives the designer an opportunity to discuss production availability before confirming the proposed delivery date.

## 9. Where quotations are stored

The location of saved quotations depends on how the application is being used.

| Environment | Storage location |
|---|---|
| Online demonstration | Temporary hosted SQLite database |
| Windows standalone | `%LOCALAPPDATA%\PikeCPQ\pike.db` |
| macOS standalone | `~/Library/Application Support/PikeCPQ/pike.db` |
| Docker | Named volume `pike-data` |
| Local development | `backend/data/pike.db` by default |

Each environment maintains its own database.

A quotation saved in the online demonstration will therefore be unavailable in a separate local installation unless the underlying data has been transferred.

The prototype currently has no user authentication. Four-digit quotation references should be treated as convenient lookup identifiers and do not provide access protection.

## 10. Troubleshooting

| Problem | Suggested action |
|---|---|
| The online application takes time to open | Allow the hosted service to start and refresh the page if necessary. |
| Materials fail to load | Check your connection and select **Retry**. |
| No colour options are visible | Select the checkbox beside the required material. |
| A quotation does not appear | Check the highlighted fields and ensure every selected fabric has at least one colour. |
| Sample book capacity is exceeded | Remove colour selections until the total is 60 or fewer. |
| Delivery date is rejected | Select a delivery date at least three calendar days ahead. |
| Save quotation is disabled | Calculate a valid quotation and check whether it has already been saved. |
| The quotation disappears after editing | Recalculate the quotation to reflect the revised configuration. |
| A saved quotation cannot be found | Confirm the four-digit reference and check that you are using the original installation. |
| The standalone application closes unexpectedly | Confirm that the complete archive was extracted and inspect the terminal error message. |
| The browser does not open automatically | Open `http://127.0.0.1:8765` manually while the standalone application is running. |
| Docker fails to start | Check that Docker is running and port 8000 is available. |
| The local application reports an occupied port | Stop the existing application instance before starting another. |

## 11. Running the development environment

This section is intended for developers and technical reviewers who wish to inspect or extend the source code.

### Prerequisites

- Python 3.12
- Node.js 22
- npm
- Git
- A modern web browser

The following commands use a macOS or Linux terminal.

### 11.1 Start the backend

From the project root directory:

```bash
cd backend

python3 -m venv .venv

source .venv/bin/activate

python -m pip install -r requirements-dev.txt

python -m uvicorn app.main:app --reload --port 8000
```

On Windows, activate the virtual environment using PowerShell.

```powershell
.\.venv\Scripts\Activate.ps1
```

The following local endpoints can be used to check that the backend is running.

- [API documentation](http://127.0.0.1:8000/docs)
- [Health check](http://127.0.0.1:8000/api/health)
- [Material catalogue](http://127.0.0.1:8000/api/materials)
- [Manufacturing rules](http://127.0.0.1:8000/api/rules)

A successful health check returns:

```json
{
  "status": "healthy"
}
```

### 11.2 Start the frontend

Open a second terminal in the project root directory.

```bash
cd frontend

npm ci

npm run dev
```

Open [http://localhost:5173](http://localhost:5173), or use the address displayed by Vite.

Both the frontend and backend must remain running during development.

The frontend forwards API requests to the backend on port 8000. Stop any existing Docker instance using this port before starting the development backend.

### 11.3 Running automated tests

To run backend tests from the backend directory with the virtual environment activated:

```bash
python -m pytest --cov=app --cov-report=term-missing
```

To run frontend component tests from the frontend directory:

```bash
npm test
```

To generate frontend coverage:

```bash
npm run test:coverage
```

The project also includes Playwright browser tests and automated GitHub Actions workflows.

Further information about test scenarios, coverage and recorded results is available in the [Testing and Verification Report](05-testing-report.md).

## 12. Prototype limitations

PikeCPQ was developed to demonstrate how a textile quotation process could be supported through a configurable web application.

The current prototype does not verify live material availability, reserve manufacturing capacity, confirm delivery commitments or issue customer-facing quotation documents.

Additional instructions and unusual production requirements remain subject to human review.

Before using the application in a commercial environment, the manufacturing rules, production rates and financial assumptions would need to be validated with the relevant business teams.

Further details are available in the following documents.

- [Costing Model](04-costing-model.md)
- [Scalability and Future Development](06-scalability.md)
- [Manufacturing Assumptions](08-assumptions.md)