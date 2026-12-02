<p align="center">
  <img src="docs/assets/header.svg" alt="Business Management Systems: SGE, 2nd year of DAM, Odoo 17" width="100%">
</p>

<p align="center"><b>Coursework for Business Management Systems (SGE): ERP and CRM theory and Odoo 17 practicals.</b></p>

2nd year of DAM. The practicals build on each other: a first Odoo install, a configured tavern, a full supply chain for its brewery, and a first custom Odoo module.

```text
  PRACTICAL 1      PRACTICAL 2        V4 AND V5            PRACTICAL 3
 +-----------+    +------------+    +---------------+    +-------------+
 | install   | -> | Moe's      | -> | Springfield   |    | driving     |
 | Odoo 17   |    | Tavern     |    | brewery chain |    | school      |
 | on Ubuntu |    | modules    |    | (voluntary)   |    | module      |
 +-----------+    +------------+    +---------------+    +-------------+
```

---

## Contents

| Folder | Contents |
| --- | --- |
| `ut01-ut02-teoria-y-casos-practicos/` | Notes for UT1 and UT2 (introduction to management systems, business fundamentals, ERP and CRM), the summary for the first exam, task 1 on the ERP, CRM and other systems at Contesta, Mutua Madrileña (`tarea-1-sistemas-erp-crm-contesta.docx`, a pair submission) and the extended individual version with workflows and horizontal and vertical integration (`tarea-1-sistemas-contesta-version-individual.pdf`) |
| `ut02-practica-odoo/` | Assessed practical 1: installing Odoo 17 on Ubuntu Server 24 LTS, with screenshots and report |
| `ut02-practica-odoo-v2/` | Assessed practical 2: installing and configuring Odoo 17 modules for "Moe's Tavern" (Invoicing, Employees, Purchase, Sales, Point of Sale and backup), with 179 screenshots, the tavern logo and the report in .docx, .odt and .pdf |
| `ut02-practica-odoo-v4/` | Voluntary integrating practical: a full supply chain in Odoo 17 for the Springfield craft brewery, Moe's supplier |
| `ut02-practica-odoo-v5/` | Voluntary continuation of v4 with the fixes from its audit, themed on the 2026 Christmas campaign |
| `ut03-practica-odoo-v3/` | Assessed practical 3: development environment and first Odoo module, for the Complutum driving school (`codigo-autoescuela/`, SQL queries, import data, PDF reports and the report in .docx and .odt) |

<details>
<summary><b>Practical 2, extended version</b></summary>

The extended version (`…-v2-ampliada`, 281 pages and 488 screenshots) adds every optional item in the brief: email and printing, employee offboarding and least-privilege users, a point of sale on a phone, backups and migration with Docker (`docker/`), automatic backups with cron (`scripts/backup-odoo.sh`), Website, eCommerce, Events, CRM, Calendar, Email Marketing, Expenses, Project, Maintenance and password management.

</details>

<details>
<summary><b>Version 4: the Springfield brewery supply chain</b></summary>

Built in the `cerveceria` database:

- Multi-company setup (brewery and tavern).
- Automatic purchases driven by minimum-stock rules.
- Manufacturing with bills of materials, work centres and by-products.
- Inventory with lots, expiry dates, FEFO and traceability.
- Inter-company sales and deliveries, and a wine cellar that restocks the bar.
- Accounting with automatic inventory valuation under the Spanish chart of accounts (PGC).
- HR: contracts, holidays, absences, attendance and recruitment.

It includes 526 screenshots in `capturas/`, the automation tools in `herramientas-memoria/`, and two reports in .docx, .odt and .pdf: the full report (280 pages) and the summary (92 pages).

</details>

<details>
<summary><b>Version 5: the Christmas campaign</b></summary>

Built in a copy of the database (`cerveceria-v5`) with Odoo 17 Community only:

- Analytic accounting per beer.
- A real lot recall: quarantine, returns, credit notes and destruction.
- A point of sale at the tavern bar with tapped kegs and shrinkage control.
- An online shop with Demo payment, shipping and a made-to-order Christmas Keg.
- Automation rules, including one that turns a tavern purchase into a brewery sale.
- An intra-community sale to a distributor in Porto, Maintenance, quality control and reports.
- The November close: payroll, utilities and margin per beer.

It contains 159 screenshots with captions in `capturas.json`, the Playwright steps in `herramientas-memoria/`, and two reports in .docx, .odt and .pdf: the full report (79 pages) and the summary (51 pages).

</details>

---

## Stack

| Area | Tools |
| --- | --- |
| ERP | Odoo 17 (Community) |
| Platform | Ubuntu Server 24 LTS, Docker |
| Development | Python, PostgreSQL |

---

## Maintainer

| | Name | GitHub | Role |
| --- | --- | --- | --- |
| <img src="https://github.com/joseantoniopastorrivera-dev.png?size=120" width="60" height="60" alt="José Antonio Pastor Rivera"> | **José Antonio Pastor Rivera** | [@joseantoniopastorrivera-dev](https://github.com/joseantoniopastorrivera-dev) | Student |
