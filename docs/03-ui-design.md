# 03 — User Interface Design

**Project:** PikeCPQ — Smart Textile Configuration, Costing and Quotation System

**Author:** Vishalji Odedra  
**Date:** 15 December 2026

---

## 1. Design approach

When designing the interface, I considered how a textile designer might work through a customer enquiry while preparing a quotation.

A designer may need to compare different fabrics, adjust the number of colours or change the order quantity several times before arriving at a suitable configuration. Having to navigate between multiple screens during this process could make it difficult to keep track of the original requirements and the resulting costs.

I therefore designed a single quotation workspace where the designer can enter customer requirements, configure the sample book and review the financial implications of their selections.

My main objective was to make the quotation process straightforward while keeping the information needed to understand the proposed price readily available.

## 2. Initial interface design

My initial design divided the workspace into two main areas. The left-hand side contained the customer and manufacturing requirements, while the right-hand side presented the quotation summary.

This arrangement allows the designer to refer to the order configuration while reviewing the calculated costs.

![Initial quotation workspace hand-drawn wireframe](screenshots/ui-wireframe.png)

*Figure 1 — Conceptual wireframe of the quotation workspace.*

The design followed the sequence in which I expected a designer to prepare a quotation.

1. Identify the customer.
2. Select materials and individual colours.
3. Specify the order and delivery requirements.
4. Calculate and review the quotation.
5. Save the quotation for future reference.

![Final quotation workspace wireframe made on figma](screenshots/ui-wireframe-figma.png)

*Figure 1 — Final wireframe of the quotation workspace made on figma.*

## 3. Implemented quotation workspace

The implemented interface retains the original two-column layout, with additional functionality introduced during development.

![Implemented PikeCPQ quotation workspace](screenshots/quotation-workspace-01.png)
![Implemented PikeCPQ quotation workspace](screenshots/quotation-workspace-02.png)

*Figure 2 — Implemented quotation workspace showing the order configuration and quotation summary.*

### Key interface decisions

| Interface element | Design consideration |
|---|---|
| Customer details | Provides a clear starting point and associates the quotation with a customer. |
| Material selection | Displays available colours when a material is selected, reducing unnecessary information on screen. |
| Colour previews | Combines visual samples with colour names so that selections remain identifiable. |
| Capacity indicator | Shows how many distinct swatches have been selected against the permitted capacity. |
| Order specification | Groups quantity, dimensions, binding, shipping and delivery requirements together. |
| Quotation summary | Presents production information, individual costs and the proposed selling price alongside the configuration. |
| Quotation retrieval | Allows the designer to return to an earlier enquiry using its saved reference. |

## 4. Design development

During implementation, I identified several opportunities to improve the original design.

One example was the sample book capacity constraint. Initially, the designer would only become aware of an invalid configuration after requesting a quotation. I introduced a capacity indicator that updates as colours are selected, allowing the designer to identify the issue earlier.

I also expanded the quotation summary to explain how the order had been assessed. In addition to displaying the proposed price, the interface presents material consumption, estimated labour and machine time, job complexity and the factors contributing to that classification.

Another consideration was what should happen when a designer changes an order after calculating a quotation. The application clears the previous result and requires a new calculation before saving. This reduces the possibility of an outdated price being associated with a revised configuration.

![Material selection and capacity indicator](screenshots/material-selection.png)

*Figure 3 — Material selection with individual colour previews and sample book capacity feedback.*

## 5. Validation and user feedback

I designed the interface to distinguish between information that requires correction and information that requires further consideration.

For example, exceeding the maximum sample book capacity prevents quotation generation, whereas a short but permitted delivery lead time produces a warning that the order requires manual review.

| Feedback | Interface behaviour |
|---|---|
| Invalid configuration | Displays an explanatory error and prevents the quotation from being saved. |
| Manual review | Displays a warning while allowing the designer to review the calculated quotation. |
| Calculation in progress | Temporarily disables relevant controls to prevent repeated submissions. |
| Catalogue loading failure | Provides a retry option. |
| Successful quotation saving | Displays the generated four-digit quotation reference. |
| Configuration changes | Clears the previous quotation until a new calculation is requested. |

![Manufacturing validation feedback](screenshots/validation-error.png)

*Figure 4 — Validation feedback when the proposed configuration exceeds manufacturing constraints.*

## 6. Visual consistency and accessibility

I used a restrained colour palette, clear typography and consistent spacing to keep the focus on the order information and quotation results.

Dark green identifies the application header and important financial information, while a lighter background separates the individual sections of the workspace.

| Design element | Implementation |
|---|---|
| Primary colour | Dark forest green `#182C2A` |
| Secondary colour | Muted green `#356B5B` |
| Background | Off-white `#F6F7F5` |
| Typography | Inter with system font alternatives |
| Errors | Red with explanatory text |
| Warnings | Amber with explanatory text |
| Successful actions | Green confirmation messages |

Accessibility considerations included meaningful input labels, visible keyboard focus indicators, text descriptions alongside colour previews and field-specific validation messages.

The layout also adapts to smaller screens by stacking the configuration and quotation summary vertically.

Further accessibility evaluation and usability testing with representative users would be necessary before operational deployment.

## 7. Further design improvements

If I were developing the interface further, I would invite designers and estimators to complete a series of representative quotation tasks and observe how they interact with the application.

I would be particularly interested in how easily they could configure a large number of colours, identify manufacturing constraints and compare the financial implications of different configurations.

Depending on their feedback, potential improvements could include:

- Searching and filtering larger material catalogues.
- Comparing alternative quotation configurations.
- Duplicating previous quotations for repeat enquiries.
- Providing a searchable quotation history.
- Generating customer-facing quotation documents.

The current interface provides a starting point for evaluating these requirements with the people who would use the system in practice.