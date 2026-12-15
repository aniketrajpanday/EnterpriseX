# Security notes

- API validates request payloads with Zod and applies role checks to sensitive routes.
- The demo auth endpoint issues a signed JWT for a selected demo role. It is intentionally not production identity: there are no user passwords, MFA, refresh-token rotation, tenant claims, account lifecycle, or identity-provider integration.
- Missing bearer token currently receives a demo administrator identity for ease of local evaluation. **Do not expose this build to the public internet.**
- Replace the default JWT secret, disable demo auth and implicit admin, enforce TLS, add rate limits, CSRF strategy where applicable, tenant scoping, secret management and security headers before deployment.
- Use synthetic data only. Do not commit credentials or personal/financial records.
- AI features are not connected in this MVP. Any future assistant must use permission-scoped tools, retrieved evidence, prompt-injection defenses, human confirmation for consequential actions, and audited calls.
