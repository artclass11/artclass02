# Research log — slot 02

**Status:** preliminary desk research; no customer interviews or willingness-to-pay
tests completed. The product and name are hypotheses, not a claim of globally
unique invention.

## Problem evidence

### Repair and electronic waste

The [Global E-waste Monitor 2024](https://ewastemonitor.info/the-global-e-waste-monitor-2024/)
reports 62 million tonnes of e-waste generated in 2022, with 22.3% documented as
properly collected and recycled. It lists limited repair options among factors
contributing to the widening gap. This supports a broad repair-and-reuse
challenge; it does not validate demand for a quote-form product.

### European repair-offer information

[Directive (EU) 2024/1799](https://eur-lex.europa.eu/eli/dir/2024/1799/oj/eng)
Article 4 and Annex I describe an optional European Repair Information Form.
Its listed fields include repairer identity/contact details, the good and
defect, suggested repair, price or calculation method and maximum price, time,
temporary replacement availability/cost, handover location, ancillary services
and their costs, validity, and optional additional information.

Article 4 requires the form to be free and provided on a durable medium before
the consumer is bound by the repair contract. Article 4(5) says the repairer
must keep the form's conditions for its validity period, which is at least 30
calendar days. The directive says repairers *may* provide the form. Member
States must apply the implementing measures from 31 July 2026; national rules
and implementation should be checked before use.

### Alternatives and competition

[RepairShopr's published features](https://www.repairshopr.com/features/)
include estimates, invoices, tickets, customer portals, custom intake forms, and
other shop-management functions. It is established adjacent competition and
overlaps the core quote workflow. RepairDesk also markets repair-shop software,
but its feature page could not be independently retrieved during this research.

Exploratory GitHub repository searches surfaced repair-shop management and
estimate projects, but search results are incomplete and do not establish the
commercial market's size or competition level.

## Opportunity assessment

The proposed differentiator is deliberately narrow: a self-hostable, stateless
form and printable offer for a repairer who does not want a full shop suite.
Public evidence does **not** establish that the segment is underserved, that
existing suites cannot already solve the task, or that repairers will pay for a
separate tool. Low competition is not claimed.

## Next validation

Interview at least five independent repairers in two EU markets. Ask them to
show their current offer workflow, observe a timed task with a prototype, learn
what current software already does, and test a concrete paid offer before
building account storage or integrations.

## IP, legal, and security limits

- No trademark, patent, or freedom-to-operate search has been performed.
- The UI and implementation are independently written; regulatory field labels
  are used to describe the official form, not to claim ownership of the
  directive or its text.
- Public repositories are viewable and can be copied; a proprietary license
  does not technically prevent copying.
- This tool is not legal advice and does not guarantee compliance.
