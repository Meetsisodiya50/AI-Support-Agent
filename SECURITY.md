# Security policy

## Scope and reporting

This is a mock educational project, not a production support or payments system. Do not deploy it against real customer data. Report suspected vulnerabilities privately to the repository maintainer using GitHub private vulnerability reporting if enabled; otherwise request a private contact channel without disclosing exploit details in a public issue. There is no promised response SLA.

## Deployment limitations

- Customer and session identifiers originate in the request; they are not authenticated identities. Authenticate at the service boundary and enforce ownership in backend tools before enabling real data access.
- Refund Lambda is a simulated fixture. Real refunds need authorization, amount validation, explicit user confirmation and idempotency.
- The course Gateway may use an unauthenticated sandbox endpoint. Production requires authenticated MCP transport, least-privilege IAM, tool allowlists and egress restrictions.
- Browser and retrieved data are untrusted. Prompt instructions are not an enforceable isolation boundary.
- Memory requires consent, retention/deletion policy, tenant isolation and access controls.
- Full conversation traces default off. Enable SUPPORT_DEBUG_TRACES only in an isolated sandbox and keep outputs private. Tool consent bypass is no longer set by the app; if an educational environment requires it, explicitly configure it only in the sandbox and verify tool behavior.
- Never commit credentials, real resource configuration or raw historical evidence. SDK exception logs may still include deployment details. Review logs before sharing.

The revised runtime has not been cloud-tested. The original mock fixtures are unchanged; their raw event logging and simulated refund behavior are not production-safe.
