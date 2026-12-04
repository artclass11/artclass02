# Project brief — RepairBrief

**Series slot:** ArtClass 99 / 02
**Product name:** Working name only; no trademark or domain clearance.

## Problem hypothesis

Independent repairers may need to prepare clear repair offers containing shop
contact information, the item and defect, proposed repair, price or capped
calculation, timing, replacement availability, handover details, optional
services, and offer validity. Existing broad shop systems can be more than a
repairer needs for this one task.

The underlying societal problem is real: the Global E-waste Monitor 2024 reports
62 million tonnes of e-waste generated in 2022 and identifies limited repair
options among the contributing challenges. This does not prove demand for
RepairBrief.

## Target and buyer

- **Initial user/buyer hypothesis:** owner-operated consumer-goods repair shops
  in EU markets.
- **Job:** prepare and share a clear repair offer without adopting a full
  shop-management system.
- **Market status:** unvalidated. Competition, willingness to pay, and
  acquisition cost have not been established.

## MVP

- Browser form and print-to-PDF offer.
- FastAPI validation and preview endpoint.
- MCP server for validated preview generation and form-field guidance.
- Stateless by design: no user accounts or offer storage.
- A minimum 30-day validity period; the app calls out that accepted conditions
  may bind the repairer for the offer's validity.

## Success measures to validate

1. At least five independent repairers complete a usability interview.
2. Observe whether a repairer can generate a usable offer in under five minutes.
3. Test repeat use and willingness to pay before building accounts, storage, or
   integrations.

## Boundaries

- This is a template utility, not legal advice or a compliance certification.
- Directive 2024/1799 says repairers may provide the European Repair
  Information Form; this app does not claim the form is mandatory for every
  repair.
- Review national implementation and applicable consumer law before deployment.
- The project has not undergone trademark, patent, or freedom-to-operate review.

## Commercial hypothesis

Possible future pricing: a free standalone generator and a paid branded/
workflow tier only if interviews validate demand. Commercial viability is not
yet demonstrated.

Licensing contact: https://www.instagram.com/amormagics/
