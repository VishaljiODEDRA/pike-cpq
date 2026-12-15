# 06 — Scalability and Future Development

**Project:** PikeCPQ — Smart Textile Configuration, Costing and Quotation System

**Author:** Vishalji Odedra  
**Date:** 15 December 2026

---

## 1. Designing for change

One of the challenges I considered when developing PikeCPQ was how the system would respond to changes in manufacturing requirements, material availability and production costs over time.

As the product range grows, maintaining accurate manufacturing information could become as important as the quotation process itself.

The current separation of the interface, manufacturing rules, costing calculations and configuration data provides a foundation for managing these changes independently.

The existing design is explained in the [System Architecture](02-architecture.md) document.

## 2. Managing manufacturing knowledge at scale

The prototype currently uses external JSON files to maintain manufacturing constraints, material prices, production rates and shipping costs.

In an operational environment, I would introduce a centralised database and an administration interface through which authorised employees could maintain this information.

For example, a purchasing team could update material prices, while production managers could maintain manufacturing constraints and processing times.

Each change would have an effective date, version history and approval record. Previously issued quotations would retain their original calculations, allowing employees to understand how a particular price was established.

The existing repository layer would support this transition while keeping the manufacturing and costing engines independent of the underlying storage technology.

## 3. Supporting business growth

As more employees, products and manufacturing processes are introduced, I would develop the following areas.

| Area | Proposed development |
|---|---|
| Data storage | Migrate from SQLite to PostgreSQL to support concurrent users and centralised quotation history. |
| Quotation management | Introduce scalable quotation references, revisions and commercial approval workflows. |
| Security | Introduce authentication, role-based permissions and an audit history of sensitive changes. |
| Performance | Monitor response times, cache frequently accessed configuration data and introduce additional application instances where required. |
| Business integration | Connect material availability, supplier pricing, inventory and production scheduling systems. |
| Reliability | Introduce automated backups, recovery procedures and application monitoring. |

I would prioritise these improvements according to observed business needs and measured performance.

## 4. Developing an intelligent decision-support system

![Proposed future system architecture](diagrams/07-future-system-architecture.png)

*Figure 1 — Proposed extension of PikeCPQ incorporating centralised manufacturing data, production feedback and predictive modelling.*

An area I would particularly like to explore through the KTP is how historical manufacturing data could improve the accuracy of future quotations.

The current prototype estimates production requirements using predefined manufacturing rates and complexity rules.

By recording actual production outcomes alongside the original estimates, it would become possible to investigate where and why differences occur.

| Estimated value | Actual production data |
|---|---|
| Material consumption | Material used |
| Wastage allowance | Recorded material waste |
| Labour hours | Recorded worker time |
| Machine hours | Recorded machine usage |
| Production cost | Actual manufacturing cost |

Once sufficient reliable data becomes available, I would investigate whether machine learning models could improve labour time, machine usage and wastage estimates.

I would evaluate these models against the existing calculation approach using historical orders that were excluded from training.

Manufacturing constraints and financial calculations would remain under explicit business rules, with employees retaining responsibility for reviewing unusual or commercially sensitive quotations.

## 5. Proposed next steps

My first priority would be to work with designers, estimators and production staff to understand how quotations are currently prepared and where estimates differ from actual manufacturing outcomes.

This would help validate the assumptions used in the prototype and identify where further development could provide the greatest practical value.

Ultimately, I would like PikeCPQ to support a continuous improvement process in which completed manufacturing orders inform future quotations and help employees make more informed decisions.