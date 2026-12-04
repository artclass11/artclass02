# Security policy

Report vulnerabilities through
[GitHub's private vulnerability reporting](https://github.com/artclass11/artclass02/security/advisories/new).
Do not disclose exploit details or personal offer data in public issues.

## Data handling

- The application has no database, accounts, cookies, or analytics.
- Offer details are sent to the configured API for validation and returned; the
  application does not persist them.
- Do not deploy the API publicly without adding authentication, TLS termination,
  rate limits, and an operational privacy review.
- Validation errors omit submitted field values.

## Development and deployment

- Never put credentials or customer data in source control or test fixtures.
- Keep workflow permissions minimal and review dependency updates.
- CI runs tests; it is not a penetration test or a production security audit.
- Configure backups, monitoring, and an incident plan before any hosted launch.

Public source cannot be made impossible to copy. The proprietary license states
the owner's rights but is not a technical copy-prevention mechanism.
